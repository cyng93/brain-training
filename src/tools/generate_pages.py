#!/usr/bin/env python3
"""Generate HTML and Markdown one-pager from transcripts.json.

Course: 打造第二大腦，資訊超載時代的高效能知識管理術 (Building a Second Brain)
Author: Tiago Forte
"""

import json
from datetime import date
from pathlib import Path

BASE_DIR = Path(__file__).parent
DEPLOY_DIR = BASE_DIR / ".." / ".."  # building-a-second-brain worktree root
DATA = json.loads((BASE_DIR / ".." / "transcripts.json").read_text(encoding="utf-8"))

# Hand-crafted summaries for each video
SUMMARIES = {
    "1-1": "Introduces the concept of Building a Second Brain as a solution to information overload and memory limitations, explaining how we struggle to retain valuable insights from the vast amounts of content we consume daily.",
    "1-2": "Defines what a note is in the context of a second brain—a discrete unit of information interpreted through your unique perspective and stored digitally outside your head, containing anything from book passages to images to voice memos.",
    "1-3": "Explains the four essential capabilities of a second brain: making ideas concrete, revealing new associations between ideas, incubating ideas over time, and sharpening your unique perspectives, illustrated by examples like Watson and Crick's DNA discovery.",
    "1-4": "Discusses how to choose the right note-taking app as the centerpiece of your second brain, emphasizing that the app's features for saving diverse media types matter more than which specific app you choose.",
    "1-5": "Addresses whether to maintain separate second brains for work and personal life, recommending that every knowledge worker have their own second brain with the option to designate separate areas for work-specific content within the same system.",
    "1-6": "Introduces the CODE method (Capture, Organize, Distill, Express) as the four-step framework for utilizing your second brain, reflecting how successful creatives throughout history have accomplished great things.",
    "2-1": "Teaches the mindset of a curator for building a knowledge bank, encouraging selective capture of only information that resonates with you rather than trying to save everything, inspired by the historical practice of commonplace books.",
    "2-2": "Introduces the '12 Favorite Problems' exercise inspired by physicist Richard Feynman, where you keep a list of questions you're passionate about to guide what information you capture and make decision-making easier.",
    "2-3": "Presents four criteria for deciding what to capture: whether it inspires you, is useful, is personal, or is surprising, emphasizing saving select passages rather than entire chapters to avoid information overload.",
    "2-4": "Explains how to set up a capture workflow using various apps, plugins, and tools that make exporting content from different sources (ebooks, articles, videos) into your note-taking app easier or automatic.",
    "3-1": "Introduces the challenge of organizing accumulated notes and previews an action-based approach to organization that differs from traditional academic categorization systems.",
    "3-2": "Explains the PARA system for organizing information into four categories: Projects (short-term efforts you're working on now), Areas (long-term responsibilities), Resources (topics for future use), and Archives (inactive items).",
    "3-3": "Provides a detailed walkthrough of Tiago Forte's personal PARA setup in Evernote, demonstrating how Projects, Areas, Resources, and Archives folders are structured and used in practice with real examples.",
    "3-4": "Advises separating capture and organize into distinct steps, recommending a simple rule: when in doubt about where to file a note, default to saving it in a project folder related to your current goals rather than agonizing over the perfect category.",
    "3-5": "Emphasizes that completing creative projects is like oxygen for your second brain, providing momentum and accomplishment that keeps the system nourished and primed for action, regardless of how small the wins are.",
    "4-1": "Identifies discoverability as the most critical factor determining whether notes become useful in the future, explaining that without it, the more notes you gather, the harder they become to review and access.",
    "4-2": "Introduces Progressive Summarization, a technique of layering multiple rounds of highlighting on top of one another to enhance note discoverability, starting with saving resonant excerpts and progressively bolding key passages.",
    "4-3": "Demonstrates Progressive Summarization through four examples (Wikipedia article, podcast transcript, book passage, and webinar notes), showing how to progressively highlight and summarize content to extract the most relevant insights.",
    "4-4": "Warns against three common mistakes with Progressive Summarization: over-highlighting (defeating the purpose), highlighting without a purpose (summarize on demand, not in advance), and making highlighting too complex or time-consuming.",
    "5-1": "Establishes that attention is your most scarce and precious resource, and building a second brain is about creating a system that radically reduces the amount of attention needed to find and use information, allowing you to focus on creative work.",
    "5-2": "Introduces the concept of Intermediate Packets—small, reusable building blocks of work in progress (like modules, sketches, or demos) that can be saved in your second brain and reused across multiple projects, dramatically reducing creative effort.",
    "5-3": "Teaches four retrieval methods for finding notes: search (when you know what you're looking for), browsing (exploring folders), tags (cross-cutting themes), and related notes (serendipitous connections), each useful in different contexts.",
    "6-1": "Explains that all creative work follows a pattern of alternating between divergence (brainstorming and exploring possibilities) and convergence (narrowing down and completing), both essential for successful creative output.",
    "6-2": "Presents three strategies for completing creative projects through convergence: the Archipelago of Ideas (assembling promising points), the Hemingway Bridge (stopping mid-sentence to ease restart), and Dial Down the Scope (progressively reducing project scale to ship).",
    "6-3": "Provides a Project Kickoff Checklist with steps including capturing current thinking, reviewing folders and past projects, searching for related terms, moving relevant notes, and creating an outline to give new projects a structured start.",
    "6-4": "Offers a Project Completion Checklist with five steps to capture reusable knowledge assets before archiving: marking completion, reviewing notes for lessons learned, moving useful material to other projects, crossing off tasks, and archiving the project.",
    "6-5": "Details a Weekly Review practice (done every 3-10 days) for maintaining your second brain, including clearing inboxes, processing notes, reviewing calendars and tasks, updating project lists, and reviewing someday/maybe items to prevent overwhelm.",
    "6-6": "Concludes the course by framing Building a Second Brain as a journey of personal transformation from a scarcity mindset (hoarding information) to an abundance mindset (generously sharing knowledge), shifting your identity from passive consumer to active orchestrator of your life.",
}

# YouTube video IDs (playlist: PLKInOIgV1wdJsB1GDcWyFr01T4HGq3d8Y)
PLAYLIST_ID = "PLKInOIgV1wdJsB1GDcWyFr01T4HGq3d8Y"
VIDEO_YT_IDS = {
    "1-1": "v6C_4piiRTY",
    "1-2": "tdELM4-AjMY",
    "1-3": "IOBIMHvuUFw",
    "1-4": "6bMnSV7icog",
    "1-5": "s4vwICo-Y80",
    "1-6": "WL6-5HcfmFE",
    "2-1": "rXHn04SrjrI",
    "2-2": "hCcKJF8bw5A",
    "2-3": "7_Z8d2rEjY4",
    "2-4": "YEWbQDBR1KI",
    "3-1": "O-GN0wv6ejU",
    "3-2": "Oh6Ng88j2wE",
    "3-3": "1JFtQnS4urc",
    "3-4": "UVeBqI7X77Y",
    "3-5": "AQqDANz1UlA",
    "4-1": "15c-LR1GbZ8",
    "4-2": "rh-G-UeWQIo",
    "4-3": "1CKG5W1sLQs",
    "4-4": "JIcr-p4aVa8",
    "5-1": "8DUFD6rV7_U",
    "5-2": "cBJVe0mZAlc",
    "5-3": "IWa7T7EDRXI",
    "6-1": "WrpL2d8Mjok",
    "6-2": "TjTJbzsvnsc",
    "6-3": "509mtnAPSxQ",
    "6-4": "IjQr-4YP7S0",
    "6-5": "aLP9TWVw2Zg",
    "6-6": "UnY1KGIFs9Y",
}


def yt_url(video_id: str) -> str:
    """Build YouTube URL with playlist context."""
    yt_id = VIDEO_YT_IDS.get(video_id, "")
    if not yt_id:
        return ""
    return f"https://www.youtube.com/watch?v={yt_id}&list={PLAYLIST_ID}"


def generate_markdown() -> str:
    lines = []
    lines.append(f"# {DATA['course_title']}")
    lines.append("")
    lines.append(f"**講師：** {DATA['author']}")
    lines.append(f"**影片數：** {DATA['total_videos']}")
    lines.append(f"**生成日期：** {date.today().isoformat()}")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 目錄")
    lines.append("")

    for v in DATA["videos"]:
        anchor = v["id"].replace("-", "")
        lines.append(f"- [{v['full_title']}](#{anchor}-{v['title'].replace(' ', '-').replace('｜', '').replace('「', '').replace('」', '')})")

    lines.append("")
    lines.append("---")
    lines.append("")

    for v in DATA["videos"]:
        vid = v["id"]
        lines.append(f"## {v['full_title']}")
        lines.append("")
        if vid in SUMMARIES:
            lines.append(f"> {SUMMARIES[vid]}")
            lines.append("")
        yt_id = VIDEO_YT_IDS.get(vid, "")
        if yt_id:
            yt_watch = f"https://www.youtube.com/watch?v={yt_id}&list={PLAYLIST_ID}"
            yt_thumb = f"https://img.youtube.com/vi/{yt_id}/hqdefault.jpg"
            lines.append(f"[![▶ 觀看影片]({yt_thumb})]({yt_watch})")
            lines.append("")
        lines.append(f"**字幕數：** {v['entry_count']}")
        lines.append("")
        # Insert transcript with each subtitle line separated by newline
        for tl in v["lines"]:
            lines.append(tl)
            lines.append("")
        lines.append("---")
        lines.append("")

    return "\n".join(lines)


def generate_html() -> str:
    videos_html = []
    toc_html = []
    sidebar_toc_html = []
    current_chapter = None

    for v in DATA["videos"]:
        vid = v["id"]
        anchor = f"video-{vid}"
        toc_html.append(f'<li><a href="#{anchor}">{v["full_title"]}</a></li>')

        # Build sidebar TOC with chapter grouping
        chapter = vid.split("-")[0]
        if chapter != current_chapter:
            if current_chapter is not None:
                sidebar_toc_html.append('</ul>')
            sidebar_toc_html.append(f'<div class="sidebar-chapter">第 {chapter} 章</div>')
            sidebar_toc_html.append('<ul>')
            current_chapter = chapter
        sidebar_toc_html.append(
            f'<li><a href="#{anchor}" data-target="{anchor}">{v["full_title"]}</a></li>'
        )

        summary = SUMMARIES.get(vid, "")
        transcript_paras = "\n".join(f"<p>{line}</p>" for line in v["lines"])
        yt_id = VIDEO_YT_IDS.get(vid, "")
        yt_embed = ""
        if yt_id:
            yt_embed = f"""<div class="yt-thumb" onclick="loadVideo(this, '{yt_id}')" data-yt="{yt_id}">
        <img src="https://img.youtube.com/vi/{yt_id}/hqdefault.jpg" alt="{v['full_title']}" loading="lazy">
        <span class="yt-play">▶</span>
      </div>"""

        videos_html.append(f"""
    <section class="video-section" id="{anchor}">
      <h2>{v["full_title"]}</h2>
      <p class="summary">{summary}</p>
      <p class="meta">字幕數：{v["entry_count"]}</p>
      {yt_embed}
      <details>
        <summary>展開完整逐字稿</summary>
        <div class="transcript">{transcript_paras}</div>
      </details>
    </section>""")

    if current_chapter is not None:
        sidebar_toc_html.append('</ul>')

    return f"""<!DOCTYPE html>
<html lang="zh-TW">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{DATA["course_title"]} — 完整逐字稿</title>
<style>
:root {{
  --bg: #fafafa;
  --fg: #1a1a1a;
  --bg-card: #ffffff;
  --border: #e0e0e0;
  --accent: #2563eb;
  --accent-light: #dbeafe;
  --summary-bg: #f0f7ff;
  --summary-border: #93c5fd;
  --meta: #6b7280;
  --search-highlight: #fef08a;
  --font-size: 1rem;
  --line-height: 1.8;
  --letter-spacing: 0;
}}
[data-theme="dark"] {{
  --bg: #111827;
  --fg: #f3f4f6;
  --bg-card: #1f2937;
  --border: #374151;
  --accent: #60a5fa;
  --accent-light: #1e3a5f;
  --summary-bg: #1e293b;
  --summary-border: #3b82f6;
  --meta: #9ca3af;
  --search-highlight: #854d0e;
}}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans TC", "Microsoft JhengHei", sans-serif;
  background: var(--bg);
  color: var(--fg);
  font-size: var(--font-size);
  line-height: var(--line-height);
  letter-spacing: var(--letter-spacing);
  transition: background 0.3s, color 0.3s, font-size 0.2s, line-height 0.2s;
}}
.container {{
  max-width: 860px;
  margin: 0 auto;
  padding: 2rem 1.5rem;
}}
header {{
  text-align: center;
  margin-bottom: 2.5rem;
  padding-bottom: 1.5rem;
  border-bottom: 2px solid var(--border);
}}
header h1 {{
  font-size: 2rem;
  margin-bottom: 0.5rem;
}}
header .meta-info {{
  color: var(--meta);
  font-size: inherit;
}}
.toolbar {{
  display: flex;
  gap: 0.75rem;
  align-items: center;
  margin-bottom: 2rem;
  flex-wrap: wrap;
}}
.toolbar input {{
  flex: 1;
  min-width: 200px;
  padding: 0.6rem 1rem;
  border: 1px solid var(--border);
  border-radius: 8px;
  font-size: 1rem;
  background: var(--bg-card);
  color: var(--fg);
  outline: none;
}}
.toolbar input:focus {{
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--accent-light);
}}
.toolbar button {{
  padding: 0.6rem 1rem;
  border: 1px solid var(--border);
  border-radius: 8px;
  background: var(--bg-card);
  color: var(--fg);
  cursor: pointer;
  font-size: 0.95rem;
  white-space: nowrap;
}}
.toolbar button:hover {{
  border-color: var(--accent);
}}
nav.toc {{
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 1.25rem 1.5rem;
  margin-bottom: 2rem;
}}
nav.toc h3 {{
  margin-bottom: 0.75rem;
  font-size: 1.1rem;
}}
nav.toc ol {{
  padding-left: 1.5rem;
}}
nav.toc li {{
  margin-bottom: 0.3rem;
}}
nav.toc a {{
  color: var(--accent);
  text-decoration: none;
}}
nav.toc a:hover {{
  text-decoration: underline;
}}
.video-section {{
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 1.5rem;
  margin-bottom: 1.5rem;
}}
.video-section h2 {{
  font-size: 1.35rem;
  margin-bottom: 0.75rem;
  color: var(--accent);
}}
.summary {{
  background: var(--summary-bg);
  border-left: 4px solid var(--summary-border);
  padding: 0.75rem 1rem;
  border-radius: 0 8px 8px 0;
  margin-bottom: 0.75rem;
  font-size: inherit;
}}
.meta {{
  color: var(--meta);
  font-size: inherit;
  margin-bottom: 0.5rem;
}}
.yt-thumb {{
  display: block;
  position: relative;
  max-width: 640px;
  margin: 0.75rem 0;
  border-radius: 10px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0,0,0,0.15);
  cursor: pointer;
  transition: transform 0.2s, box-shadow 0.2s;
}}
.yt-thumb:hover {{
  transform: scale(1.02);
  box-shadow: 0 4px 16px rgba(0,0,0,0.25);
}}
.yt-thumb img {{
  display: block;
  width: 100%;
  height: auto;
}}
.yt-play {{
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 68px;
  height: 48px;
  background: rgba(255, 0, 0, 0.85);
  border-radius: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.4rem;
  color: #fff;
  pointer-events: none;
  transition: background 0.2s;
}}
.yt-thumb:hover .yt-play {{
  background: rgba(255, 0, 0, 1);
}}
.video-container {{
  position: relative;
  max-width: 640px;
  margin: 0.75rem 0;
  padding-bottom: min(360px, 56.25%);
  border-radius: 10px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0,0,0,0.15);
}}
.video-container iframe {{
  position: absolute;
  top: 0; left: 0;
  width: 100%; height: 100%;
  border: 0;
}}
details {{
  margin-top: 0.5rem;
}}
details summary {{
  cursor: pointer;
  color: var(--accent);
  font-weight: 500;
  padding: 0.4rem 0;
  user-select: none;
}}
details summary:hover {{
  text-decoration: underline;
}}
.transcript {{
  margin-top: 0.75rem;
  padding: 1rem;
  background: var(--bg);
  border-radius: 8px;
  font-size: inherit;
  line-height: inherit;
}}
.transcript.scrollable {{
  max-height: 60vh;
  overflow-y: auto;
  scroll-behavior: smooth;
}}
.hidden {{
  display: none !important;
}}
mark {{
  background: var(--search-highlight);
  color: inherit;
  padding: 0 2px;
  border-radius: 2px;
}}
footer {{
  text-align: center;
  padding: 2rem 0 1rem;
  color: var(--meta);
  font-size: 0.85rem;
  border-top: 1px solid var(--border);
  margin-top: 2rem;
}}
.expand-controls {{
  display: flex;
  gap: 0.5rem;
  margin-bottom: 1.5rem;
}}
.expand-controls button {{
  padding: 0.4rem 0.8rem;
  border: 1px solid var(--border);
  border-radius: 6px;
  background: var(--bg-card);
  color: var(--fg);
  cursor: pointer;
  font-size: 0.85rem;
}}
.expand-controls button:hover {{
  border-color: var(--accent);
}}
.font-controls {{
  display: flex;
  gap: 0.4rem;
  align-items: center;
  flex-wrap: wrap;
}}
.font-controls button {{
  padding: 0.6rem 0.8rem;
  border: 1px solid var(--border);
  border-radius: 8px;
  background: var(--bg-card);
  color: var(--fg);
  cursor: pointer;
  font-size: 0.95rem;
  white-space: nowrap;
}}
.font-controls button:hover {{
  border-color: var(--accent);
}}
.font-controls button.active {{
  background: var(--accent);
  color: #fff;
  border-color: var(--accent);
}}
.font-controls .size-label {{
  font-size: 0.85rem;
  color: var(--meta);
  min-width: 2.5rem;
  text-align: center;
}}
@media (max-width: 600px) {{
  .container {{ padding: 1rem; }}
  header h1 {{ font-size: 1.5rem; }}
  .toolbar {{ flex-direction: column; }}
  .toolbar input {{ min-width: 100%; }}
  .font-controls {{ justify-content: center; }}
}}

/* Floating TOC Sidebar */
#floating-toc {{
  position: fixed;
  top: 0;
  left: 0;
  width: 260px;
  height: 100vh;
  background: var(--bg-card);
  border-right: 1px solid var(--border);
  overflow-y: auto;
  padding: 1.25rem 1rem;
  z-index: 1000;
  transition: transform 0.3s ease, background 0.3s;
  scrollbar-width: thin;
  scrollbar-color: var(--border) transparent;
}}
#floating-toc::-webkit-scrollbar {{
  width: 4px;
}}
#floating-toc::-webkit-scrollbar-track {{
  background: transparent;
}}
#floating-toc::-webkit-scrollbar-thumb {{
  background: var(--border);
  border-radius: 2px;
}}
#floating-toc .sidebar-header {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 1rem;
  padding-bottom: 0.75rem;
  border-bottom: 1px solid var(--border);
}}
#floating-toc .sidebar-header h3 {{
  font-size: 1rem;
  margin: 0;
}}
#floating-toc .sidebar-close {{
  background: none;
  border: none;
  color: var(--meta);
  cursor: pointer;
  font-size: 1.2rem;
  padding: 0.2rem;
  line-height: 1;
}}
#floating-toc .sidebar-close:hover {{
  color: var(--fg);
}}
.sidebar-chapter {{
  font-size: 0.75rem;
  font-weight: 600;
  color: var(--meta);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-top: 0.75rem;
  margin-bottom: 0.25rem;
  padding-left: 0.5rem;
}}
#floating-toc ul {{
  list-style: none;
  padding: 0;
  margin: 0 0 0.25rem 0;
}}
#floating-toc li a {{
  display: block;
  padding: 0.35rem 0.5rem;
  border-radius: 6px;
  color: var(--fg);
  text-decoration: none;
  font-size: 0.82rem;
  line-height: 1.4;
  transition: background 0.15s, color 0.15s;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}}
#floating-toc li a:hover {{
  background: var(--accent-light);
  color: var(--accent);
}}
#floating-toc li a.active {{
  background: var(--accent-light);
  color: var(--accent);
  font-weight: 600;
}}

/* Toggle button */
#toc-toggle {{
  position: fixed;
  top: 1rem;
  left: 1rem;
  z-index: 1001;
  width: 40px;
  height: 40px;
  border-radius: 8px;
  border: 1px solid var(--border);
  background: var(--bg-card);
  color: var(--fg);
  cursor: pointer;
  font-size: 1.1rem;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  transition: background 0.3s, transform 0.3s;
}}
#toc-toggle:hover {{
  border-color: var(--accent);
}}

/* Body shift when sidebar is open */
body.sidebar-open {{
  margin-left: 260px;
  transition: margin-left 0.3s ease;
}}
body {{
  transition: margin-left 0.3s ease;
}}

/* Hide sidebar when closed */
#floating-toc.closed {{
  transform: translateX(-100%);
}}
body.sidebar-open #toc-toggle {{
  left: 268px;
}}

/* Responsive: hide sidebar on narrow screens */
@media (max-width: 1200px) {{
  #floating-toc {{
    transform: translateX(-100%);
    box-shadow: 2px 0 16px rgba(0,0,0,0.15);
  }}
  #floating-toc.mobile-open {{
    transform: translateX(0);
  }}
  body.sidebar-open {{
    margin-left: 0;
  }}
  body.sidebar-open #toc-toggle {{
    left: 1rem;
  }}
  #toc-toggle {{
    display: flex;
  }}
}}
@media (min-width: 1201px) {{
  /* On wide screens, sidebar is open by default */
  #floating-toc {{
    transform: translateX(0);
  }}
  #floating-toc.closed {{
    transform: translateX(-100%);
  }}
}}
</style>
</head>
<body>
<button id="toc-toggle" onclick="toggleSidebar()" title="目錄">☰</button>
<aside id="floating-toc">
  <div class="sidebar-header">
    <h3>📖 目錄</h3>
    <button class="sidebar-close" onclick="toggleSidebar()" title="關閉目錄">✕</button>
  </div>
  {"".join(sidebar_toc_html)}
</aside>
<div class="container">
  <header>
    <h1>{DATA["course_title"]}</h1>
    <div class="meta-info">
      講師：{DATA["author"]} ・ 共 {DATA["total_videos"]} 支影片 ・ 生成日期：{date.today().isoformat()}
    </div>
  </header>

  <div class="toolbar">
    <input type="text" id="search" placeholder="Search transcript content..." autocomplete="off">
    <button onclick="clearSearch()">清除</button>
    <button onclick="toggleTheme()" id="theme-btn">🌙 深色模式</button>
  </div>

  <div class="expand-controls">
    <button onclick="expandAll()">全部展開</button>
    <button onclick="collapseAll()">全部收合</button>
    <span style="margin-left: auto;"></span>
    <div class="font-controls">
      <button onclick="changeFontSize(-1)" title="縮小字體">A-</button>
      <span class="size-label" id="size-label">M</span>
      <button onclick="changeFontSize(1)" title="放大字體">A+</button>
      <button onclick="toggleEyeFriendly()" id="eye-btn">👁 護眼模式</button>
    </div>
  </div>

  <nav class="toc">
    <h3>目錄</h3>
    <ol>
      {"".join(toc_html)}
    </ol>
  </nav>

  {"".join(videos_html)}

  <footer>
    {DATA["course_title"]} — {DATA["author"]} ・ Transcript from YouTube auto-generated subtitles
  </footer>
</div>

<script>
// Click-to-load YouTube player (replaces thumbnail with iframe)
function loadVideo(el, ytId) {{
  const container = document.createElement('div');
  container.className = 'video-container';
  container.innerHTML = '<iframe width="560" height="315"'
    + ' src="https://www.youtube.com/embed/' + ytId + '?autoplay=1"'
    + ' title="YouTube video player" frameborder="0"'
    + ' allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"'
    + ' referrerpolicy="strict-origin-when-cross-origin"'
    + ' allowfullscreen></iframe>';
  el.replaceWith(container);
  // Auto-expand transcript and make it scrollable
  const section = container.closest('.video-section');
  if (section) {{
    const details = section.querySelector('details');
    const transcript = section.querySelector('.transcript');
    if (details) details.open = true;
    if (transcript) transcript.classList.add('scrollable');
  }}
}}

// Dark mode toggle
function toggleTheme() {{
  const body = document.documentElement;
  const current = body.getAttribute('data-theme');
  const next = current === 'dark' ? 'light' : 'dark';
  body.setAttribute('data-theme', next);
  localStorage.setItem('theme', next);
  document.getElementById('theme-btn').textContent =
    next === 'dark' ? '☀️ 淺色模式' : '🌙 深色模式';
}}

// Restore theme
(function() {{
  const saved = localStorage.getItem('theme');
  if (saved === 'dark') {{
    document.documentElement.setAttribute('data-theme', 'dark');
    document.addEventListener('DOMContentLoaded', () => {{
      document.getElementById('theme-btn').textContent = '☀️ 淺色模式';
    }});
  }}
}})();

// Search
const searchInput = document.getElementById('search');
let searchTimeout;
searchInput.addEventListener('input', () => {{
  clearTimeout(searchTimeout);
  searchTimeout = setTimeout(doSearch, 300);
}});

function doSearch() {{
  const query = searchInput.value.trim().toLowerCase();
  const sections = document.querySelectorAll('.video-section');

  // Clear previous highlights
  document.querySelectorAll('mark').forEach(m => {{
    m.replaceWith(m.textContent);
  }});

  if (!query) {{
    sections.forEach(s => s.classList.remove('hidden'));
    return;
  }}

  sections.forEach(section => {{
    const text = section.textContent.toLowerCase();
    if (text.includes(query)) {{
      section.classList.remove('hidden');
      // Open details if match is in transcript
      const details = section.querySelector('details');
      const transcript = section.querySelector('.transcript');
      if (transcript && transcript.textContent.toLowerCase().includes(query)) {{
        details.open = true;
        highlightText(transcript, query);
      }}
      // Also highlight in summary
      const summary = section.querySelector('.summary');
      if (summary && summary.textContent.toLowerCase().includes(query)) {{
        highlightText(summary, query);
      }}
    }} else {{
      section.classList.add('hidden');
    }}
  }});
}}

function highlightText(el, query) {{
  const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
  const nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  nodes.forEach(node => {{
    const idx = node.textContent.toLowerCase().indexOf(query);
    if (idx >= 0) {{
      const span = document.createElement('span');
      span.innerHTML = node.textContent.substring(0, idx)
        + '<mark>' + node.textContent.substring(idx, idx + query.length) + '</mark>'
        + node.textContent.substring(idx + query.length);
      node.replaceWith(span);
    }}
  }});
}}

function clearSearch() {{
  searchInput.value = '';
  doSearch();
}}

function expandAll() {{
  document.querySelectorAll('details').forEach(d => d.open = true);
}}

function collapseAll() {{
  document.querySelectorAll('details').forEach(d => d.open = false);
}}

// Font size control
const SIZES = [
  {{ label: 'XS', size: '0.85rem', line: '1.6', spacing: '0' }},
  {{ label: 'S',  size: '0.95rem', line: '1.8', spacing: '0' }},
  {{ label: 'M',  size: '1rem',    line: '1.8', spacing: '0' }},
  {{ label: 'L',  size: '1.15rem', line: '2.0', spacing: '0.02em' }},
  {{ label: 'XL', size: '1.3rem',  line: '2.2', spacing: '0.03em' }},
  {{ label: '2XL', size: '1.5rem', line: '2.4', spacing: '0.04em' }},
];
let currentSizeIdx = parseInt(localStorage.getItem('fontSizeIdx') || '2');
let eyeFriendly = localStorage.getItem('eyeFriendly') === 'true';
let preEyeTheme = localStorage.getItem('preEyeTheme') || 'light';
let preEyeSizeIdx = parseInt(localStorage.getItem('preEyeSizeIdx') || '2');

function applyFontSize() {{
  const s = SIZES[currentSizeIdx];
  const root = document.documentElement;
  root.style.setProperty('--font-size', s.size);
  root.style.setProperty('--line-height', s.line);
  root.style.setProperty('--letter-spacing', s.spacing);
  document.getElementById('size-label').textContent = s.label;
  localStorage.setItem('fontSizeIdx', currentSizeIdx);
}}

function changeFontSize(delta) {{
  currentSizeIdx = Math.max(0, Math.min(SIZES.length - 1, currentSizeIdx + delta));
  applyFontSize();
}}

function toggleEyeFriendly() {{
  eyeFriendly = !eyeFriendly;
  applyEyeFriendly();
}}

function applyEyeFriendly() {{
  const btn = document.getElementById('eye-btn');
  if (eyeFriendly) {{
    // Save current state before switching
    preEyeTheme = document.documentElement.getAttribute('data-theme') || 'light';
    preEyeSizeIdx = currentSizeIdx;
    localStorage.setItem('preEyeTheme', preEyeTheme);
    localStorage.setItem('preEyeSizeIdx', preEyeSizeIdx);
    // Jump to at least L size
    if (currentSizeIdx < 3) currentSizeIdx = 3;
    applyFontSize();
    document.documentElement.setAttribute('data-theme', 'dark');
    document.getElementById('theme-btn').textContent = '☀️ 淺色模式';
    localStorage.setItem('theme', 'dark');
    btn.textContent = '👁 護眼開啟';
    btn.classList.add('active');
  }} else {{
    // Restore previous theme
    const restoreTheme = preEyeTheme || 'light';
    document.documentElement.setAttribute('data-theme', restoreTheme);
    document.getElementById('theme-btn').textContent =
      restoreTheme === 'dark' ? '☀️ 淺色模式' : '🌙 深色模式';
    localStorage.setItem('theme', restoreTheme);
    // Restore previous font size
    currentSizeIdx = preEyeSizeIdx;
    applyFontSize();
    btn.textContent = '👁 護眼模式';
    btn.classList.remove('active');
  }}
  localStorage.setItem('eyeFriendly', eyeFriendly);
}}

// Floating TOC Sidebar
function toggleSidebar() {{
  const sidebar = document.getElementById('floating-toc');
  const isWide = window.innerWidth > 1200;

  if (isWide) {{
    sidebar.classList.toggle('closed');
    document.body.classList.toggle('sidebar-open');
    localStorage.setItem('sidebarOpen', !sidebar.classList.contains('closed'));
  }} else {{
    sidebar.classList.toggle('mobile-open');
  }}
}}

// Active section tracking with IntersectionObserver
function initSidebarObserver() {{
  const sidebarLinks = document.querySelectorAll('#floating-toc a[data-target]');
  const sections = document.querySelectorAll('.video-section');

  if (!sections.length) return;

  const observer = new IntersectionObserver((entries) => {{
    entries.forEach(entry => {{
      if (entry.isIntersecting) {{
        // Remove active from all links
        sidebarLinks.forEach(link => link.classList.remove('active'));
        // Add active to matching link
        const target = entry.target.id;
        const activeLink = document.querySelector(
          `#floating-toc a[data-target="${{target}}"]`
        );
        if (activeLink) {{
          activeLink.classList.add('active');
          // Auto-scroll sidebar to keep active link visible
          activeLink.scrollIntoView({{ block: 'nearest', behavior: 'smooth' }});
        }}
      }}
    }});
  }}, {{
    rootMargin: '-10% 0px -80% 0px',
    threshold: 0
  }});

  sections.forEach(section => observer.observe(section));
}}

// Sidebar click handler: smooth scroll + close on mobile
document.getElementById('floating-toc').addEventListener('click', (e) => {{
  const link = e.target.closest('a[data-target]');
  if (!link) return;
  e.preventDefault();
  const target = document.getElementById(link.dataset.target);
  if (target) {{
    target.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
  }}
  // Close sidebar on mobile after click
  if (window.innerWidth <= 1200) {{
    document.getElementById('floating-toc').classList.remove('mobile-open');
  }}
}});

// Restore on load
document.addEventListener('DOMContentLoaded', () => {{
  applyFontSize();
  if (eyeFriendly) applyEyeFriendly();

  // Restore sidebar state (desktop only)
  const isWide = window.innerWidth > 1200;
  const sidebarPref = localStorage.getItem('sidebarOpen');
  const sidebar = document.getElementById('floating-toc');
  if (isWide) {{
    if (sidebarPref === 'false') {{
      sidebar.classList.add('closed');
    }} else {{
      document.body.classList.add('sidebar-open');
    }}
  }}

  // Init observer
  initSidebarObserver();
}});
</script>
</body>
</html>"""


def main():
    html = generate_html()
    html_path = DEPLOY_DIR / "打造第二大腦，資訊超載時代的高效能知識管理術_transcript.html"
    html_path.write_text(html, encoding="utf-8")
    print(f"Wrote {html_path} ({len(html):,} chars)")


if __name__ == "__main__":
    main()
