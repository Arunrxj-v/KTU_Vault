# Secure Mobile Application Development (CCT292) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers Android 2D graphics, advanced UI design and audio/video multimedia, then shifts to mobile embedded architecture: CPU scheduling (FCFS, SJF, multiprocessor, priority), memory technology and messaging mechanisms. It closes with the 2015 Stagefright vulnerability.

## 2D graphics in Android
- **Canvas and Paint:** Canvas provides drawing operations (lines, circles, paths, bitmaps); Paint defines colour, stroke, text size and style.
- **Custom View:** subclass View and override onDraw(Canvas) for bespoke graphics; invalidate() schedules a redraw.
- Drawables (VectorDrawable, BitmapDrawable, shape XML) and animations (View animation, property animation, drawable animation) complete the toolkit.
- Performance: avoid allocating in onDraw, pre-compute paths, use hardware acceleration and keep drawing off the UI thread where possible.

## Advanced UI design
- Layouts (ConstraintLayout, LinearLayout, RelativeLayout, RecyclerView containers) adapt to multiple screen sizes.
- Material Design guidance: hierarchy, meaningful motion, consistent theming, accessibility (content descriptions, contrast, touch target sizes).
- Fragments and navigation components structure multi-screen apps; ViewModel/LiveData separate UI state from logic.

## Multimedia: audio and video
- **MediaPlayer** for audio/video playback and **SoundPool** for short effects; **MediaRecorder** captures audio/video; **ExoPlayer/Media3** is the modern streaming API.
- Lifecycle management is essential: release players/recorders in onPause/onDestroy to avoid leaks.
- Formats and streaming (HLS/DASH), permissions (RECORD_AUDIO, CAMERA), and secure handling of media files matter for quality and privacy.

## Mobile embedded system architecture
- Composition: SoC (CPU cores, GPU, DSP, radios, sensors), memory hierarchy, power management and device drivers.
- Mobile OS schedulers balance responsiveness, fairness and energy; Android builds on the Linux scheduler with cgroups and priorities.

## Scheduling algorithms
- **FCFS:** first come first served; simple, non-preemptive, convoy effect (short jobs wait behind long ones).
- **SJF:** shortest job first; optimal average waiting time, but needs burst-time knowledge and risks starvation; preemptive variant is SRTF.
- **Priority scheduling:** highest priority runs first; starvation solved by aging; can be preemptive or not.
- **Multiprocessor scheduling:** assign ready tasks to several CPUs; challenges are load balancing, affinity, and migration overhead.
- Metrics: turnaround time = completion - arrival; waiting time = turnaround - burst.

**Exam tip:** For scheduling questions, draw a Gantt chart first, then compute waiting and turnaround times per process - the chart earns most of the marks.

## Memory technology and communication
- Mobile memory: volatile (DRAM/SRAM caches) and non-volatile (NAND flash, eMMC/UFS) storage; flash has erase-before-write constraints, wear levelling and slower random writes.
- Messaging and communication mechanisms: Android Intents (explicit/implicit), Binder IPC, broadcast messages, Handlers/Looper for thread messaging, and network transports (Wi-Fi, cellular, Bluetooth).

## Case study: Stagefright (2015)
- A heap overflow in Android's Stagefright media library allowed remote code execution via a crafted multimedia message; "Stagefright 2.0" followed with media metadata parsing bugs.
- Contributing factors: large native media parser surface, automatic message processing, and privileged media services.
- Mitigations: sandboxing and media service isolation, patch distribution, code hardening (ASLR, CFI), and user caution with unknown attachments.

## Quick self-check
1. Which scheduler minimizes average waiting time? SJF (non-preemptive), with SRTF for the preemptive case.
2. What caused Stagefright? Memory-safety bugs in media parsing reachable from untrusted messages/files.
3. What is the convoy effect? Short jobs delayed behind a long job in FCFS.
