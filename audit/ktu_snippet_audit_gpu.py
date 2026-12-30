#!/usr/bin/env python3
"""GPU-first read-only KTU Mate audit. Python 3.10+, Pillow, PyMuPDF, EasyOCR and CUDA PyTorch.
Writes only to --workdir and --output. Each completed subject/asset is cached.
OCR and structural signals require review against the original PDF.
"""
import threading
import argparse, collections, concurrent.futures as cf, datetime, hashlib, io, json, os, pathlib, re, subprocess, sys, time, urllib.request, urllib.parse
from difflib import SequenceMatcher

def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def dump(path,obj):
    path=pathlib.Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    temp=path.with_name(path.name+'.tmp'); temp.write_text(json.dumps(obj,ensure_ascii=False,indent=2)); temp.replace(path)
def load(path): return json.loads(pathlib.Path(path).read_text())
def label(q): return str(q.get('question_number') or '')+str(q.get('subquestion') or '')
def words(s): return re.findall(r'[a-z0-9]+',str(s).lower())
def metadata_flags(q):
    text=(q.get('question_text') or '').strip(); flags=[]
    snippets=[f for f in q.get('figures',[]) if f.get('kind')=='snippet']
    if not snippets: flags.append(('MISSING_SNIPPET_REFERENCE','high','No snippet figure in question metadata.'))
    if not text or not words(text): flags.append(('EMPTY_OCR_TEXT','high','Question OCR is empty or non-alphanumeric.'))
    elif len(words(text))<=3 and len(text)<24: flags.append(('SHORT_OR_FRAGMENTED_OCR','high','Extremely short text: '+text))
    if re.search(r'\b(?:reg(?:istration)?\.?\s*no\.?|course\s+code\s*:|course\s+name\s*:|max\.?\s*marks\s*:|page\s+\d+\s+of\s+\d+)\b',text,re.I): flags.append(('HEADER_FOOTER_IN_OCR','high','Exam header/footer marker in question OCR.'))
    if re.search(r'(?im)^\s*\d{1,2}[.)]?\s+(?:define|explain|describe|what|list|derive|calculate|discuss|write|draw)\b',text) and len(re.findall(r'(?im)^\s*\d{1,2}[.)]?\s+(?:define|explain|describe|what|list|derive|calculate|discuss|write|draw)\b',text))>1: flags.append(('MULTIPLE_NUMBERED_QUESTIONS_IN_OCR','high','More than one numbered command in OCR.'))
    if q.get('marks') is None: flags.append(('MARKS_MISSING','medium','No marks in metadata.'))
    if q.get('review_flags'): flags.append(('SOURCE_REVIEW_FLAG','review',', '.join(q['review_flags'])))
    return flags
def structural(rows):
    groups=collections.defaultdict(list); out=[]
    for q in rows: groups[q['paper_id']].append(q)
    for pid,qs in groups.items():
        by=collections.defaultdict(list)
        for q in qs: by[(q.get('section'),label(q))].append(q)
        for (section,lab),dups in by.items():
            if lab and len(dups)>1: out.append({'paper_id':pid,'issue_type':'DUPLICATE_QUESTION_LABEL','severity':'high','status':'metadata_confirmed','question_ids':[q['id'] for q in dups],'label':lab,'section':section})
        # Gaps among numeric main questions are candidates because paper formats vary.
        for section in {q.get('section') for q in qs}:
            nums=sorted({int(q['question_number']) for q in qs if q.get('section')==section and str(q.get('question_number','')).isdigit()})
            missing=sorted(set(range(nums[0],nums[-1]+1))-set(nums)) if nums and nums[-1]-nums[0]<=80 else []
            if missing: out.append({'paper_id':pid,'issue_type':'QUESTION_NUMBER_GAP','severity':'high','status':'suspected','section':section,'missing_numbers':missing})
        normalized=[(q,' '.join(words(q.get('question_text') or ''))) for q in qs]
        for q,txt in normalized:
            if len(txt.split())<12:continue
            for other,other_txt in normalized:
                if other['id']==q['id'] or len(other_txt.split())<7 or len(other_txt)>=len(txt)-12:continue
                if (' '+other_txt+' ') in (' '+txt+' '):
                    out.append({'paper_id':pid,'issue_type':'OTHER_QUESTION_TEXT_EMBEDDED_IN_OCR','severity':'high','status':'suspected','question_ids':[q['id'],other['id']],'question_labels':[label(q),label(other)],'evidence':'Longer OCR text includes the full normalized text of another extracted question in the same paper.'})
        bypath=collections.defaultdict(list)
        for q in qs:
            for f in q.get('figures',[]):
                if f.get('kind')=='snippet' and f.get('file_path'): bypath[f['file_path'].split('?')[0]].append(q['id'])
        for path,ids in bypath.items():
            if len(set(ids))>1: out.append({'paper_id':pid,'issue_type':'SHARED_SNIPPET_PATH','severity':'high','status':'metadata_confirmed','question_ids':sorted(set(ids)),'snippet_path':path})
    return out

class GpuOCR:
    """One CUDA model instance. CPU workers feed it through a lock."""
    def __init__(self, model_dir, batch_size, canvas_size):
        import torch
        import easyocr
        import numpy as np
        from PIL import Image, ImageDraw, ImageFont
        if not torch.cuda.is_available():
            raise RuntimeError("CUDA unavailable. Install a Pascal-compatible CUDA PyTorch build; CPU fallback is disabled.")
        self.torch, self.np = torch, np
        self.lock=threading.Lock()
        self.batch=batch_size
        self.canvas=canvas_size
        self.stats=collections.Counter()
        torch.set_num_threads(2)
        torch.backends.cudnn.benchmark=False
        props=torch.cuda.get_device_properties(0)
        self.info={"engine":"EasyOCR","engine_version":str(getattr(easyocr,"__version__","unknown")),
                   "torch_version":str(torch.__version__),"cuda_version":torch.version.cuda,
                   "device":props.name,"compute_capability":list(torch.cuda.get_device_capability(0)),
                   "vram_mib":round(props.total_memory/1024**2),"cuda_arch_list":torch.cuda.get_arch_list(),
                   "recognition_batch_size":batch_size,"canvas_size":canvas_size,"cpu_fallback":False}
        # Exercise both a CUDA tensor and a convolution before the audit.
        with torch.inference_mode():
            a=torch.randn(1,1,64,64,device="cuda")
            w=torch.randn(1,1,3,3,device="cuda")
            torch.nn.functional.conv2d(a,w)
            torch.cuda.synchronize()
        del a,w
        self.reader=easyocr.Reader(["en"],gpu="cuda:0",model_storage_directory=str(model_dir),verbose=False)
        if not str(self.reader.device).startswith("cuda"):
            raise RuntimeError("EasyOCR initialized on non-CUDA device. Aborting.")
        # Real OCR smoke test, including recognition; model download may occur on first use.
        im=Image.new("RGB",(640,160),"white")
        try:font=ImageFont.truetype("DejaVuSans.ttf",36)
        except OSError:font=ImageFont.load_default(size=30)
        ImageDraw.Draw(im).text((15,25),"1. Explain load factor.",font=font,fill="black")
        probe=self.read(im,"smoke_test")
        if not probe["blocks"]:
            raise RuntimeError("GPU OCR smoke test produced no text; inspect model setup before proceeding.")
        print("GPU OCR preflight:",json.dumps(self.info),"sample:",probe["text"],flush=True)

    @staticmethod
    def lines(blocks):
        # Build approximate reading lines so standalone question numbers stay paired
        # with their adjacent text, even if detector emits separate boxes.
        groups=[]
        for b in sorted(blocks,key=lambda x:(x["center_y"],x["left"])):
            h=max(1,b["height"]); nearest=None
            for g in groups:
                if abs(g["y"]-b["center_y"])<=0.5*max(h,g["height"]):
                    nearest=g
                    break
            if nearest is None:
                groups.append({"y":b["center_y"],"height":h,"blocks":[b]})
            else:
                nearest["blocks"].append(b)
                nearest["y"]=sum(x["center_y"] for x in nearest["blocks"])/len(nearest["blocks"])
                nearest["height"]=max(nearest["height"],h)
        return "\n".join(" ".join(x["text"] for x in sorted(g["blocks"],key=lambda b:b["left"])) for g in sorted(groups,key=lambda x:x["y"]))

    def read(self,image,kind):
        arr=self.np.asarray(image.convert("RGB"))
        start=time.monotonic()
        with self.lock:
            entered=time.monotonic()
            pairs=[(self.batch,self.canvas),(max(1,self.batch//2),min(1536,self.canvas)),(1,min(1024,self.canvas))]
            for i,(batch,canvas) in enumerate(dict.fromkeys(pairs)):
                try:
                    with self.torch.inference_mode():
                        raw=self.reader.readtext(arr,detail=1,paragraph=False,batch_size=batch,
                                                 workers=0,canvas_size=canvas,decoder="greedy")
                        self.torch.cuda.synchronize()
                    break
                except RuntimeError as exc:
                    if "out of memory" not in str(exc).lower() or i==len(dict.fromkeys(pairs))-1:
                        raise
                    self.stats["oom_retries"]+=1
                    self.torch.cuda.empty_cache()
            elapsed=time.monotonic()-entered
            self.stats[kind+"_cuda_calls"]+=1
            self.stats["cuda_ocr_wall_seconds"]+=elapsed
            self.stats["queue_wait_seconds"]+=entered-start
        blocks=[]
        for box,txt,conf in raw:
            pts=[[float(n) for n in pt] for pt in box]
            xs=[pt[0] for pt in pts];ys=[pt[1] for pt in pts]
            blocks.append({"box":pts,"text":str(txt),"confidence":float(conf),"left":min(xs),
                           "center_y":(min(ys)+max(ys))/2,"height":max(ys)-min(ys)})
        return {"text":self.lines(blocks),"blocks":blocks,"device":"cuda:0",
                "mean_confidence":sum(b["confidence"] for b in blocks)/len(blocks) if blocks else None}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--base-url',default='https://arunhplap.tail9a7e23.ts.net:10000')
    ap.add_argument('--workdir',default='snippet-audit-cache')
    ap.add_argument('--output',default='snippet_gpu_report.json')
    ap.add_argument('--gpu-batch-size',type=int,default=4,help='Text regions per recognition batch; 4 is conservative for 4 GB VRAM.')
    ap.add_argument('--gpu-canvas-size',type=int,default=1920,help='Maximum OCR detector image side length.')
    ap.add_argument('--preflight-only',action='store_true',help='Check CUDA and run GPU OCR smoke test without fetching catalog.')
    ap.add_argument('--workers',type=int,default=3)
    ap.add_argument('--figures-root',help='Optional local directory corresponding to /figures; avoids transferring snippet images.')
    ap.add_argument('--pdf-root',help='Optional directory with original PDFs named paper-<id>.pdf or <id>.pdf.')
    ap.add_argument('--metadata-only',action='store_true')
    ap.add_argument('--subject-id',type=int,help='Test on one subject; report labeled partial.')
    ap.add_argument('--paper-id',type=int,help='Test on one paper; requires --subject-id.')
    ap.add_argument('--refresh',action='store_true',help='Refresh API and image caches for a new snapshot.')
    args=ap.parse_args()
    if args.paper_id and not args.subject_id: ap.error('--paper-id needs --subject-id')
    if not 1<=args.workers<=8: ap.error('workers must be 1..8')
    if not 1<=args.gpu_batch_size<=16:ap.error('--gpu-batch-size must be 1..16')
    if not 768<=args.gpu_canvas_size<=2560:ap.error('--gpu-canvas-size must be 768..2560')
    if args.preflight_only and args.metadata_only:ap.error('--preflight-only requires GPU OCR')
    root=pathlib.Path(args.workdir); root.mkdir(parents=True,exist_ok=True)
    gpu=None
    if not args.metadata_only:
        from PIL import Image
        import fitz
        gpu=GpuOCR(root/'easyocr-models',args.gpu_batch_size,args.gpu_canvas_size)
        dump(root/'gpu-preflight.json',gpu.info)
    if args.preflight_only:return
    # Separate GPU OCR results from prior Tesseract caches and different OCR settings.
    engine_tag=hashlib.sha256(json.dumps(gpu.info,sort_keys=True).encode()).hexdigest()[:12] if gpu else 'metadata-only'
    base=args.base_url.rstrip('/')
    def fetch(path):
        url=urllib.parse.urljoin(base+'/',path)
        if urllib.parse.urlsplit(url).netloc != urllib.parse.urlsplit(base).netloc: raise ValueError('Unexpected external host')
        for i in range(3):
            try:
                with urllib.request.urlopen(url,timeout=45) as r:return r.read()
            except Exception:
                if i==2: raise
                time.sleep(2**i)
    def api(path,key):
        p=root/'api'/key
        if p.exists() and not args.refresh:return load(p)
        data=json.loads(fetch(path));dump(p,data);return data
    def asset(f):
        path=urllib.parse.urlsplit(f['file_path']).path
        if args.figures_root and path.startswith('/figures/'):
            p=pathlib.Path(args.figures_root)/path.removeprefix('/figures/')
            if p.is_file():return p.read_bytes()
        return fetch(f['file_path'])
    def get_pdf(pid):
        if args.pdf_root:
            for n in (f'paper-{pid}.pdf',f'{pid}.pdf'):
                p=pathlib.Path(args.pdf_root)/n
                if p.is_file():return p.read_bytes()
        return fetch(f'/api/papers/{pid}/pdf')
    def subject_questions(s):
        sid=s['id']; rows=[]; offset=0
        while True:
            pap=f'&paper_id={args.paper_id}' if args.paper_id else ''
            data=api(f'/api/subjects/{sid}/questions?limit=100&offset={offset}&include_answers=false{pap}',f'q-{sid}-{args.paper_id or "all"}-{offset}.json')
            rows+=data['items']; offset+=len(data['items'])
            if offset>=data['total']:break
            if not data['items']:raise RuntimeError('premature empty page')
        if len({q['id'] for q in rows})!=data['total'] or len(rows)!=data['total']: raise RuntimeError('pagination total mismatch')
        return rows
    def ocr(f,q):
        from PIL import Image,ImageOps
        path=root/('ocr-gpu-'+engine_tag)/f'{q["id"]}-{f["id"]}-{hashlib.sha256(f["file_path"].encode()).hexdigest()[:12]}.json'
        if path.exists() and not args.refresh:
            data=load(path);data['cache_hit']=True;return data
        d=asset(f); h=hashlib.sha256(d).hexdigest()
        im=Image.open(io.BytesIO(d)).convert('L'); w,ht=im.size
        gray=ImageOps.autocontrast(im)
        hist=gray.histogram(); ink=sum(hist[:190])/max(1,w*ht)
        # Bounding box of dark pixels; broad scan stains can affect this metric.
        bb=gray.point(lambda x:255 if x<190 else 0).getbbox()
        result=gpu.read(ImageOps.expand(gray,border=15,fill=255),"snippet")
        data={'width':w,'height':ht,'sha256':h,'ink_fraction':ink,'ink_bounds':bb,
              'ocr':result['text'],'ocr_blocks':result['blocks'],'ocr_device':result['device'],
              'ocr_mean_confidence':result['mean_confidence'],'path':f['file_path'],'cache_hit':False}
        dump(path,data);return data
    def inspect(q):
        out=[]; evidence=[]
        for code,severity,msg in metadata_flags(q):out.append({'issue_type':code,'severity':severity,'status':'metadata_confirmed' if code in ('MISSING_SNIPPET_REFERENCE','EMPTY_OCR_TEXT','MARKS_MISSING') else 'suspected','evidence':msg})
        if args.metadata_only:return out,evidence,None
        errors=[]
        for f in q.get('figures',[]):
            if f.get('kind')!='snippet':continue
            try:
                d=ocr(f,q); evidence.append(d); t=d['ocr']; w=d['width']; h=d['height']; bb=d['ink_bounds']
                def add(code,msg,severity='high'):out.append({'issue_type':code,'severity':severity,'status':'suspected','evidence':msg,'figure_id':f['id'],'snippet_path':f['file_path']})
                if d['ink_fraction']<.001 or not bb:add('BLANK_OR_NEAR_BLANK_IMAGE',f'Ink fraction {d["ink_fraction"]:.5f}')
                if re.search(r'(?i)\b(?:reg\.?\s*no|course\s+(?:code|name)|max\.?\s*marks|duration\s*:|technological\s+university)\b',t):add('EXAM_HEADER_IN_IMAGE',t[:700])
                if re.search(r'(?i)\bpage\s+\d+\s+of\s+\d+\b',t):add('PAGE_FOOTER_IN_IMAGE',t[-400:])
                nums=re.findall(r'(?m)^\s*[.:;·•*]*\s*(\d{1,2})[.)]?\s+(?=[A-Za-z(])',t)
                if len(set(nums))>1:add('POSSIBLE_MULTIPLE_QUESTIONS_IN_IMAGE',f'Numbered lines: {nums}')
                if nums and str(q.get('question_number')) not in nums:add('POSSIBLE_QUESTION_NUMBER_MISMATCH',f'Displayed {label(q)}, OCR leading numbers {nums}')
                text=q.get('question_text') or ''; a=set(words(text)); bset=set(words(t))
                if len(a)>=6 and len(a&bset)/len(a)<.35:add('IMAGE_OCR_TEXT_MISMATCH',f'Only {len(a&bset)}/{len(a)} distinct question-text tokens in image OCR')
                if len(words(t))<=3 and len(words(text))>3:add('POSSIBLY_TRUNCATED_SNIPPET',f'Image OCR: {t[:300]}')
                if h>500 and len(words(t))<55 and d['ink_fraction']<.035:add('EXCESS_BLANK_MARGIN','Tall image with few recognized words and low ink density','medium')
                elif bb and h>250 and (bb[3]-bb[1])/h<.28:add('EXCESS_BLANK_MARGIN','Dark-pixel bounding box occupies less than 28% of height','medium')
                if bb and (bb[1]<=1 or bb[3]>=h-1):add('INK_TOUCHES_CROP_EDGE','Ink reaches top or bottom boundary','medium')
            except Exception as e:
                errors.append({'figure_id':f.get('id'),'error':str(e)})
                out.append({'issue_type':'IMAGE_READ_OR_OCR_FAILED','severity':'high','status':'unverified','evidence':str(e),'figure_id':f.get('id'),'snippet_path':f.get('file_path')})
        return out,evidence,errors or None
    def source_check(pid,qs):
        import fitz
        path=root/('pdf-review-gpu-'+engine_tag)/f'{pid}.json'
        if path.exists() and not args.refresh:return load(path)
        with fitz.open(stream=get_pdf(pid),filetype='pdf') as doc:
            pages=[]
            for i,p in enumerate(doc):
                text=p.get_text(sort=True)
                # OCR image-only/very sparse PDF text.
                if len(words(text))<25:
                    pix=p.get_pixmap(matrix=fitz.Matrix(2,2))
                    from PIL import Image
                    text=gpu.read(Image.open(io.BytesIO(pix.tobytes("png"))),"source_pdf_page")["text"]
                pages.append(text)
        text='\n'.join(pages)
        expected=sorted({int(x) for x in re.findall(r'(?m)^\s*(\d{1,2})[.)]?\s+(?=(?:[a-z][.)]\s*)?[A-Z][a-z])',text) if 1<=int(x)<=50})
        extracted={int(q['question_number']) for q in qs if str(q.get('question_number','')).isdigit()}
        data={'page_count':len(pages),'possible_missing_main_numbers':sorted(set(expected)-extracted),'source_text_tokens':len(words(text)),'status':'heuristic_source_comparison'}
        dump(path,data);return data
    errors=[]; subjects={}; schemes=api('/api/catalog/schemes','schemes.json')
    branch_count=0
    with cf.ThreadPoolExecutor(max_workers=args.workers) as pool:
        for s in schemes:
            branches=api('/api/catalog/branches?scheme_id='+str(s['id']),f'branches{s["id"]}.json')
            branch_count+=len(branches)
            futures={pool.submit(api,f'/api/catalog/subjects?scheme_id={s["id"]}&branch_id={b["id"]}',f'catalog-{s["id"]}-{b["id"]}.json'):b for b in branches}
            for f in cf.as_completed(futures):
                b=futures[f]
                try:
                    for r in f.result():
                        if args.subject_id and r['id']!=args.subject_id:continue
                        sub=subjects.setdefault(r['id'],{**r,'mappings':[]})
                        sub['mappings'].append({'scheme':s['code'],'branch_code':b['code'],'semester':r['semester']})
                except Exception as e:errors.append({'stage':'catalog','scheme':s['code'],'branch':b['code'],'error':str(e)})
        eligible=[s for s in subjects.values() if s.get('paper_count',0) or s.get('question_count',0)]
        if args.subject_id and not eligible:raise RuntimeError('Subject not available or has no papers')
        futures={pool.submit(subject_questions,s):s for s in eligible}
        questions=[]; paper_issues=[]; issues=[]; by_paper=collections.defaultdict(list); counts=collections.Counter(); asset_hashes=collections.defaultdict(list)
        inspected_subjects=set()
        for f in cf.as_completed(futures):
            s=futures[f]
            try:rows=f.result();inspected_subjects.add(s['id'])
            except Exception as e:errors.append({'stage':'question_metadata','subject_id':s['id'],'error':str(e)});continue
            counts['questions_enumerated']+=len(rows); paper_issues.extend({'subject_id':s['id'],**r} for r in structural(rows))
            for q in rows:questions.append((s,q));by_paper[(s['id'],q['paper_id'])].append(q)
        print(f'Enumerated {len(questions)} questions in {len(by_paper)} papers',flush=True)
        # Use bounded batches so large datasets don't allocate tens of thousands of futures at once.
        for start in range(0,len(questions),args.workers*8):
            fs={pool.submit(inspect,q):(s,q) for s,q in questions[start:start+args.workers*8]}
            for f in cf.as_completed(fs):
                s,q=fs[f]; a,ev,err=f.result();counts['metadata_checked']+=1
                counts['images_checked']+=len(ev)
                counts['images_from_gpu_cache']+=sum(bool(d.get('cache_hit')) for d in ev)
                counts['images_ocr_on_gpu_this_run']+=sum(not d.get('cache_hit') for d in ev)
                counts['image_errors']+=len(err or [])
                if ev:counts['questions_with_image_checked']+=1
                for d in ev:
                    asset_hashes[(q['paper_id'],d['sha256'])].append(q['id'])
                    image_words=words(d['ocr']); normalized=' '.join(image_words)
                    for other in by_paper[(s['id'],q['paper_id'])]:
                        if other['id']==q['id']:continue
                        ow=words(other.get('question_text') or '')
                        if len(ow)<6:continue
                        needle=' '.join(ow)
                        if needle in normalized and needle not in ' '.join(words(q.get('question_text') or '')):
                            a.append({'issue_type':'ANOTHER_QUESTION_TEXT_IN_SNIPPET','severity':'high','status':'suspected','evidence':f'Image OCR contains text of question {label(other)} (ID {other["id"]}).','other_question_id':other['id'],'snippet_path':d['path']})
                for r in a:
                    issues.append({'scheme_branch_semester':s['mappings'],'subject_id':s['id'],'subject_code':s['code'],'paper_id':q['paper_id'],'question_id':q['id'],'question_label':label(q),'page_url':f'{base}/subjects/{s["id"]}/papers/{q["paper_id"]}',**r})
            if start%(args.workers*800)==0:
                print('Checked',counts['metadata_checked'],'/',len(questions),flush=True)
                dump(str(args.output)+'.checkpoint.json',{'generated_at':now(),'status':'in_progress','coverage':dict(counts),'question_issues':issues,'paper_issues':paper_issues,'errors':errors})
        for (pid,h),ids in asset_hashes.items():
            if len(set(ids))>1:paper_issues.append({'paper_id':pid,'issue_type':'IDENTICAL_SNIPPET_BYTES','severity':'high','status':'metadata_confirmed','question_ids':sorted(set(ids)),'sha256':h})
        if not args.metadata_only:
            for (sid,pid),qs in by_paper.items():
                try:
                    d=source_check(pid,qs);counts['source_pdfs_checked']+=1
                    if d['possible_missing_main_numbers']:paper_issues.append({'subject_id':sid,'paper_id':pid,'issue_type':'POSSIBLE_SOURCE_QUESTION_MISSING','severity':'high','status':'suspected','evidence':d})
                except Exception as e:errors.append({'stage':'source_pdf','subject_id':sid,'paper_id':pid,'error':str(e)})
        report={'generated_at':now(),'audit_scope':'single paper/subject' if args.subject_id else 'all catalog schemes/branches/subjects','metadata_only':args.metadata_only,'gpu_backend':gpu.info if gpu else None,'gpu_processing_stats':dict(gpu.stats) if gpu else {},'complete_inventory':not bool(args.subject_id or any(e.get('stage') in ('catalog','question_metadata') for e in errors)),'all_available_assets_processed':not args.metadata_only and not errors and counts['image_errors']==0,'limitations':['Automated OCR/structural signals are candidates requiring source comparison; a clean result does not prove correct cropping.','Missing snippet references are reported separately; no inference that an absent image was examined.'],'coverage':{'schemes':[s['code'] for s in schemes],'scheme_branch_combinations':branch_count,'subjects_enumerated':len(subjects),'subjects_with_papers':len(eligible),'subjects_inspected':len(inspected_subjects),'papers_with_questions':len(by_paper),'catalog_questions':sum(s.get('question_count',0) for s in subjects.values()),**counts},'question_issues':issues,'paper_issues':paper_issues,'errors':errors}
        dump(args.output,report)
        print('Report:',args.output,flush=True)
        if gpu:print('GPU processing stats:',dict(gpu.stats),flush=True)

if __name__=='__main__': main()
