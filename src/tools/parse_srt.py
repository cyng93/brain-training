#!/usr/bin/env python3
"""Parse all 63 SRT files and output structured JSON for HTML/Markdown generation."""

import json
import re
import sys
from pathlib import Path

# Video metadata in order
VIDEOS = [
    # Chapter 0: 序
    ("0-1", "停止內耗是一段自我探索與轉化的旅程"),

    # Chapter 1: 認識內耗
    ("1-1", "你怎麼活得這麼累，是什麼卡住你的人生：內耗是什麼?"),
    ("1-2", "阿德勒心理學：內耗是自卑感的補償機制與虛構目標"),
    ("1-3", "完形心理學：你的未竟事宜有哪些？"),
    ("1-4", "從人生三大發展任務理解內耗"),
    ("1-5", "從阿德勒與完形心理學理解內耗現象"),
    ("1-6", "內耗的幾種表現方式"),
    ("1-7", "為何會發展出假我與生存策略"),

    # Chapter 2: 辨識假我
    ("2-1", "假我人生：你活的是你，還是你以為的你？（瑪麗蓮．夢露）"),
    ("2-2", "阿德勒虛構目標 V.S. 完形心理學內攝，你過著誰要的人生？"),
    ("2-3", "四型內耗人格的五大心理面向分析"),
    ("2-4", "四型人格量表檢測說明與完整題目"),
    ("2-5", "內耗行為與情緒語言的辨識"),
    ("2-6", "練習：辨識我的內攝與自卑補償行為"),
    ("2-7", "假我投射練習：動物隱喻測驗"),
    ("2-8", "三面鏡練習"),

    # Chapter 3: 深入來源
    ("3-1", "創傷型、環境型、自我期待型的內耗來源"),
    ("3-2-1", "為什麼我們總是內耗？三型內耗來源檢測工具"),
    ("3-2-2", "三種內耗的信念辨識與未竟事宜"),
    ("3-3-1", "反芻思考：為何我們會一直想「那個決定是對的嗎？」"),
    ("3-3-2", "練習：停止反芻思考的信念覺察"),
    ("3-4-1", "我的內耗觸發點是什麼？──找出你的羞愧感彈珠球"),
    ("3-4-2", "找出你的彈珠球清單"),
    ("3-5-1", "羞愧感四種防衛（上）預設否定與扭曲詮釋"),
    ("3-5-2", "羞愧感四種防衛（下）理性切割與情緒懲罰"),
    ("3-5-3", "練習：轉化羞愧感的三步驟"),
    ("3-6-1", "內耗迴圈與練習"),
    ("3-6-2", "打斷內耗迴圈：六步繪圖學習單"),
    ("3-6-3", "打斷內耗迴圈：4週微行動計劃"),
    ("3-7", "內耗骨牌結構圖解"),
    ("3-8", "練習：寫信給未來的自己"),
    ("3-9", "練習：空椅練習與「唱衰魔人」對話"),
    ("3-10", "練習：和內在小孩對話"),

    # Chapter 4: 情境練習
    ("4-1-1", "【拖延怠惰】我怕做不好、不夠好，所以什麼都不敢開始"),
    ("4-1-2", "【拖延怠惰】大腦的拖延密碼：前額葉與瑣碎任務的關係"),
    ("4-2-1", "【配得感過低】別人都覺得我可以，但我不確定..."),
    ("4-2-2", "【配得感過低】冒牌者現象轉化行動"),
    ("4-3-1", "【情緒壓抑】我怕衝突，所以什麼都忍，但回家自己又會爆炸"),
    ("4-3-2", "【情緒壓抑】我怕衝突，所以什麼都忍，但回家自己又會爆炸"),
    ("4-4-1", "【討好恐懼】我怕讓人失望，所以一直演「懂事的人」"),
    ("4-4-2", "【討好恐懼】解除懂事面具"),
    ("4-5-1", "【比較與嫉妒】他們越閃耀，我就越覺得自己暗淡"),
    ("4-5-2", "【比較與嫉妒】解除比較與嫉妒的三層練習"),
    ("4-6-1", "【存在迷惘】我好像做了很多事，卻不知道自己是誰"),
    ("4-6-2", "【存在迷惘】解除生涯迷惘的三層練習"),
    ("4-6-3", "【存在迷惘】延伸挑戰：完整版生涯探索實驗"),
    ("4-7-1", "【中年危機】為什麼明明人生「應該穩定了」，你卻開始懷疑一切"),
    ("4-7-2", "【中年危機】解除中年危機的三層練習"),

    # Chapter 5: 關係
    ("5-1", "關係裡的內耗：你扮演了什麼角色？"),
    ("5-2-1", "重新建立自我價值：建立關係情緒界線，不討好也不退縮"),
    ("5-2-2", "練習：重新建立自我價值的三層練習"),
    ("5-3", "從防衛到連結：表達情緒與需求，讓真實的自己有機會被理解、被擁抱"),
    ("5-4-1", "放下有毒關係：你值得一段不用讓你懷疑自己的美好關係"),
    ("5-4-2", "練習：放下有毒關係的三層練習"),
    ("5-5-1", "學會關係裡的鼓勵"),
    ("5-5-2", "練習：建立鼓勵習慣的三層練習"),

    # Chapter 6: 轉化
    ("6-1-1", "畫出屬於你的內耗反應地圖"),
    ("6-1-2", "練習：改寫彈珠球反應"),
    ("6-2-1", "鬆綁信念：從受害者、英雄劇本，到冒險者劇本"),
    ("6-2-2", "練習：改寫你的人生劇本"),
    ("6-3", "長回我自己：你想成為什麼樣的人"),
    ("6-4", "生活中的內耗急救包"),
    ("6-5", "打造你的人生低耗行動挑戰卡"),
]

SRT_SUFFIX = "_zh-TW_visual.srt"


def parse_timestamp(ts: str) -> float:
    """Convert SRT timestamp 'HH:MM:SS,mmm' to seconds."""
    match = re.match(r"(\d{2}):(\d{2}):(\d{2}),(\d{3})", ts.strip())
    if not match:
        return 0.0
    h, m, s, ms = map(int, match.groups())
    return h * 3600 + m * 60 + s + ms / 1000.0


def parse_srt(filepath: Path) -> list[dict]:
    """Parse SRT file and return list of subtitle entries with timestamps.

    Returns:
        [{"text": str, "start": float, "end": float}, ...]
    """
    content = filepath.read_text(encoding="utf-8")
    lines = content.strip().split("\n")

    entries: list[dict] = []
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        # Skip sequence number (digit-only lines)
        if re.match(r"^\d+$", line):
            i += 1
            # Parse timestamp line
            start = 0.0
            end = 0.0
            if i < len(lines) and "-->" in lines[i]:
                parts = lines[i].strip().split(" --> ")
                if len(parts) == 2:
                    start = parse_timestamp(parts[0])
                    end = parse_timestamp(parts[1])
                i += 1
            # Read subtitle text (could be multi-line)
            text_parts = []
            while i < len(lines) and lines[i].strip():
                text_parts.append(lines[i].strip())
                i += 1
            text = " ".join(text_parts)
            if text:
                entries.append({"text": text, "start": start, "end": end})
        i += 1

    return entries


def deduplicate(entries: list[dict]) -> list[dict]:
    """Deduplicate consecutive identical text, merging time spans."""
    if not entries:
        return []

    deduped = [entries[0].copy()]
    for entry in entries[1:]:
        if entry["text"] == deduped[-1]["text"]:
            # Extend end time to cover the repeated entry
            deduped[-1]["end"] = entry["end"]
        else:
            deduped.append(entry.copy())

    return deduped


def find_srt_by_id(base_dir: Path, video_id: str) -> Path | None:
    """Find SRT file matching video_id prefix (e.g., '1-1_*_zh-TW_visual.srt').

    Subagents may create filenames with slightly different titles
    (missing punctuation like ？、【】、「」、...), so we match by ID prefix
    rather than exact title.
    """
    import glob
    pattern = str(base_dir / f"{video_id}_*{SRT_SUFFIX}")
    matches = glob.glob(pattern)
    if len(matches) == 1:
        return Path(matches[0])
    elif len(matches) > 1:
        # Multiple matches — prefer shortest name (least likely to be a copy)
        matches.sort(key=len)
        return Path(matches[0])
    return None


def main():
    base_dir = Path(__file__).parent.parent / "subtitles"
    results = []

    for video_id, title in VIDEOS:
        srt_file = find_srt_by_id(base_dir, video_id)
        if srt_file is None:
            print(f"WARNING: No SRT file found for {video_id} ({title})", file=sys.stderr)
            continue

        entries = parse_srt(srt_file)
        lines = deduplicate(entries)
        entry_count = len(entries)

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
        "course_title": "停止內耗｜阿德勒Ｘ完形心理學，帶你走出反覆卡關的人生",
        "author": "哈理斯 Harris",
        "total_videos": len(results),
        "videos": results,
    }

    json_path = base_dir.parent / "transcripts.json"
    json_path.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nWrote {json_path}", file=sys.stderr)


if __name__ == "__main__":
    main()
