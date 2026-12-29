import assert from "node:assert/strict";
import { performance } from "node:perf_hooks";

const base = process.env.KTU_TEST_FRONTEND ?? "http://127.0.0.1:3038";
const canonical = process.env.KTU_TEST_CANONICAL ?? "https://preview.example.org";
const api = process.env.KTU_TEST_API ?? "http://127.0.0.1:8300";

async function response(path, status = 200, options = {}) {
  const res = await fetch(new URL(path, base), options);
  assert.equal(res.status, status, path);
  return res;
}

const html = await (await response("/")).text();
assert.match(html, /Your semester\. Your study companion\./);
assert.ok(/1 subjects?/.test(html.replaceAll("<!-- -->", "")), "homepage renders database coverage");
assert.match(html, /name="viewport"/);
const index = await (await response("/sitemap.xml")).text();
assert.match(index, /<sitemapindex/);
const part = index.match(/\/sitemaps\/subject-\d+\.xml/)[0];
const shard = await response(part);
const xml = await shard.text();
assert.match(xml, /<urlset/);
const paths = Array.from(xml.matchAll(/<loc>([^<]+)<\/loc>/g), ([, url]) => new URL(url).pathname);
assert.equal(paths.length, new Set(paths).size);
assert.ok(!paths.some((path) => /^\/(dashboard|admin|login|search)(\/|$)/.test(path)));
assert.ok(paths.every((path) => path.startsWith("/ktu/")));
const subject = paths.find((path) => path.split("/").length === 4);
const paper = paths.find((path) => path.includes("/papers/"));
const question = paths.find((path) => path.includes("/questions/"));
assert.ok(subject && paper && question);
const subjectHtml = await (await response(subject)).text();
assert.ok(subjectHtml.includes(`rel="canonical" href="${canonical}${subject}"`));
assert.match(subjectHtml, /BreadcrumbList/);
const paperHtml = await (await response(paper)).text();
assert.match(paperHtml, /Define a protocol/);
assert.match(paperHtml, /<h2[^>]*>Part A/);
const questionHtml = await (await response(question)).text();
assert.match(questionHtml, /rules for message exchange/);
const filtered = await (await response(`${paper}?marks=3`)).text();
assert.match(filtered, /name="robots" content="noindex, follow"/);
await response("/ktu/does-not-exist", 404);
const redirected = await response(subject.replace("computer-networks", "former-name"), 308, { redirect: "manual" });
assert.equal(redirected.headers.get("location"), subject);
const search = await (await response("/search?q=cse+may+2025")).text();
assert.match(search, /Computer Networks/);
assert.match(search, /noindex, follow/);
await response(part, 304, { headers: { "If-None-Match": shard.headers.get("etag") } });
const login = await response("/login");
assert.match(login.headers.get("cache-control"), /no-store/);
const admin = await fetch(`${api}/api/admin/seo`);
assert.equal(admin.status, 401);
assert.match(admin.headers.get("cache-control"), /no-store/);

const samples = [];
for (let i = 0; i < 10; i++) {
  await Promise.all([subject, paper].map(async (path) => {
    const start = performance.now();
    await (await response(path)).arrayBuffer();
    samples.push(performance.now() - start);
  }));
}
samples.sort((a, b) => a - b);
console.log(JSON.stringify({
  requests: samples.length, concurrency: 2, errors: 0,
  median_ms: Math.round(samples[Math.floor(samples.length * 0.5)]),
  p95_ms: Math.round(samples[Math.ceil(samples.length * 0.95) - 1]),
}));
