# CLAUDE.md — building-a-second-brain

## Project Overview

Single-page HTML course transcript site for **打造第二大腦，資訊超載時代的高效能知識管理術** (Building a Second Brain)
by Tiago Forte. Deployed via GitHub Pages.

- **Live site:** https://cyng93.github.io/building-a-second-brain/
- **Course:** 28 lessons across 6 chapters
- **Source:** PressPlay (private): https://www.pressplay.cc/project/C3CB7002B10186A76E47ED34F5F8437C
              YouTube backup (public): https://studio.youtube.com/playlist/PLKInOIgV1wdJsB1GDcWyFr01T4HGq3d8Y/videos

## Directory Layout

```
building-a-second-brain/
├── .nojekyll                          # Bypass Jekyll processing for GitHub Pages
├── .gitignore                         # Ignores src/inputs/ and src/subtitle_frames_for_ocr/
├── CLAUDE.md                          # This file
├── index.html                         # Symlink → 打造第二大腦，資訊超載時代的高效能知識管理術_transcript.html
├── 打造第二大腦，資訊超載時代的高效能知識管理術_transcript.html     # Main HTML (single-file, self-contained)
└── src/
    ├── inputs/                        # (gitignored) Course MP4 files from PressPlay
    ├── tools/
    │   ├── extract_all.sh             # STEP 1: ffmpeg frame extraction + grid composites
    │   ├── make_grids.sh              # Helper: create 10-frame grid composites
    │   ├── parse_srt.py               # STEP 3: SRT → JSON
    │   └── generate_pages.py          # STEP 4: JSON → HTML
    ├── subtitle_frames_for_ocr/       # (gitignored) ~??K intermediate frame images
    ├── subtitles/
    │   └── *_en-us_visual.srt         # 28 files — curated OCR output (primary source)
    └── transcripts.json               # ??K — structured JSON of all 28 lesson transcripts
```

## Build Pipeline

```
Prerequisites:
  - Course MP4 video files (28 files, from PressPlay)
  - brew install ffmpeg tesseract
  - brew install yt-dlp (optional, for downloading YouTube auto-generated subtitles)

┌─────────────────────────────────────────────────────────────┐
│ STEP 0 (optional, one-time, independent)                   │
│                                                            │
│   yt-dlp --write-auto-sub --sub-lang ja ...               │
│     └─► src/subtitles/*_jp_youtube_autogen.srt (reference) │
│                                                            │
│   Only needed if you want Japanese auto-generated subs     │
│   from YouTube as reference. Not part of the main pipeline.│
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ STEP 1: Extract subtitle frames                            │
│                                                            │
│   src/tools/extract_all.sh                                 │
│     Input:  src/inputs/*.mp4 (28 course videos)            │
│     Output: src/subtitle_frames_for_ocr/                   │
│             ├── {id}_{nnnn}.jpg  (per-second frames)       │
│             └── {id}_grid_{nn}.jpg (10-frame composites)   │
│                                                            │
│   Calls: src/tools/make_grids.sh (for grid composites)     │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 2: OCR → SRT (manual, via Claude/Cydia)              │
│                                                            │
│   Feed grid images to Claude for OCR + deduplication       │
│     Input:  src/subtitle_frames_for_ocr/{id}_grid_*.jpg    │
│     Output: src/subtitles/*_en-US_visual.srt               │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 3: SRT → JSON                                         │
│                                                            │
│   python3 src/tools/parse_srt.py                           │
│     Input:  src/subtitles/*_en-US_visual.srt (28 files)    │
│     Output: src/transcripts.json                           │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 4: JSON → HTML                                        │
│                                                            │
│   python3 src/tools/generate_pages.py                      │
│     Input:  src/transcripts.json                           │
│     Output: 打造第二大腦，資訊超載時代的高效能知識管理術_transcript.html (repo root)    │
│             (index.html symlinks to this)                  │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 5: Deploy                                             │
│                                                            │
│   git push → GitHub Pages auto-deploys from building-a-second-brain branch    │
│     Live at: https://cyng93.github.io/brain-training/building-a-second-brain/      │
└─────────────────────────────────────────────────────────────┘
```

## HTML Features

1. Full 28-lesson transcript with YouTube click-to-load embedding
2. Real-time search across all transcripts with highlight
3. Dark mode toggle
4. Font size controls (A-/A+) with presets (XS/S/M/L/XL)
5. Eye-care mode (auto-dark + larger text, with proper state revert)
6. Expand all / Collapse all transcript sections
7. Scrollable transcript while video plays (auto-expand + 60vh scroll)
8. Floating TOC sidebar with chapter grouping + IntersectionObserver active tracking

## Subtitle File Naming Convention

- `{id}_{title}_en-us_visual.srt` — OCR-extracted en-us subtitles (primary, curated)

Where `{id}` is the lesson number (e.g., `1-1`, `7-3`) and `{title}` is the
canonical lesson title from the course curriculum.

## GitHub Pages

- Deployed from `main` branch
- `.nojekyll` file present to bypass Jekyll processing
- `index.html` is a symlink to `打造第二大腦，資訊超載時代的高效能知識管理術_transcript.html`
