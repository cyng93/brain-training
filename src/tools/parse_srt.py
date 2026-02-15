#!/usr/bin/env python3
"""Parse all 28 SRT files and output structured JSON for HTML/Markdown generation.

Course: 打造第二大腦，資訊超載時代的高效能知識管理術 (Building a Second Brain)
Author: Tiago Forte
"""

import json
import re
import sys
from pathlib import Path

# Video metadata in order (28 lessons, 6 chapters)
VIDEOS = [
    # Chapter 1
    ("1-1", "第二大腦的願景與價值"),
    ("1-2", "第二大腦是什麼"),
    ("1-3", "第二大腦如何運作"),
    ("1-4", "選擇適合的筆記應用程式"),
    ("1-5", "個人筆記vs工作筆記"),
    ("1-6", "CODE系統"),
    # Chapter 2
    ("2-1", "建立自己的知識庫"),
    ("2-2", "我最喜愛的12個問題"),
    ("2-3", "四個紀錄標準：如何避免紀錄過多或過少"),
    ("2-4", "打造你的筆記獲取工作箱"),
    # Chapter 3
    ("3-1", "行動導向的筆記整理方式"),
    ("3-2", "PARA系統如何運作"),
    ("3-3", "PARA的實踐運用"),
    ("3-4", "這個筆記應該存放在哪裡"),
    ("3-5", "完成專案的重要性"),
    # Chapter 4
    ("4-1", "可發現性質——讓筆記變得有用的關鍵"),
    ("4-2", "重點標示2.0：漸進式摘要技術"),
    ("4-3", "漸進式摘要的四個範例"),
    ("4-4", "三個常見的錯誤及如何避免"),
    # Chapter 5
    ("5-1", "你的注意力是你最珍貴的資源"),
    ("5-2", "如何創造中間產物封包"),
    ("5-3", "如何快速找到需要的筆記"),
    # Chapter 6
    ("6-1", "思維發散與收斂：增強創意"),
    ("6-2", "創意工作的三個策略"),
    ("6-3", "第二大腦檢查表1：專案啟動"),
    ("6-4", "第二大腦檢查表二：專案完成"),
    ("6-5", "第二大腦檢查表三：每週回顧"),
    ("6-6", "從匱乏到靈感豐富的轉變"),
]

# SRT file suffix — YouTube auto-generated English subtitles
SRT_SUFFIX = "_en-us_youtube_autogen.srt"


def parse_srt(filepath: Path) -> list[str]:
    """Parse SRT file and return list of subtitle text lines (no timestamps/numbers).

    Handles YouTube auto-generated SRT quirks:
    - Strips HTML tags like <font> that may appear
    - Handles overlapping timestamp segments
    """
    content = filepath.read_text(encoding="utf-8")
    lines = content.strip().split("\n")

    texts = []
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        # Skip sequence number (digit-only lines)
        if re.match(r"^\d+$", line):
            i += 1
            # Skip timestamp line
            if i < len(lines) and "-->" in lines[i]:
                i += 1
            # Read subtitle text (could be multi-line)
            while i < len(lines) and lines[i].strip():
                text = lines[i].strip()
                # Strip HTML/font tags from YouTube auto-subs
                text = re.sub(r"<[^>]+>", "", text)
                if text:
                    texts.append(text)
                i += 1
        i += 1

    return texts


def deduplicate(texts: list[str]) -> list[str]:
    """Deduplicate consecutive identical lines and return as list.

    YouTube auto-subs often repeat the same text across overlapping segments.
    """
    if not texts:
        return []

    deduped = [texts[0]]
    for t in texts[1:]:
        if t != deduped[-1]:
            deduped.append(t)

    return deduped


def main():
    base_dir = Path(__file__).parent
    sub_dir = base_dir / ".." / "subtitles"
    results = []

    for video_id, title in VIDEOS:
        srt_file = sub_dir / f"{video_id}_{title}{SRT_SUFFIX}"
        if not srt_file.exists():
            print(f"WARNING: {srt_file.name} not found!", file=sys.stderr)
            continue

        texts = parse_srt(srt_file)
        lines = deduplicate(texts)
        entry_count = len(texts)

        results.append({
            "id": video_id,
            "title": title,
            "full_title": f"{video_id} {title}",
            "entry_count": entry_count,
            "lines": lines,
        })
        print(f"  Parsed {srt_file.name}: {entry_count} entries, {len(lines)} lines", file=sys.stderr)

    # Output JSON
    output = {
        "course_title": "打造第二大腦，資訊超載時代的高效能知識管理術",
        "author": "Tiago Forte",
        "total_videos": len(results),
        "videos": results,
    }

    json_path = base_dir / ".." / "transcripts.json"
    json_path.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nWrote {json_path} ({len(results)} videos)", file=sys.stderr)


if __name__ == "__main__":
    main()
