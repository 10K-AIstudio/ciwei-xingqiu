#!/usr/bin/env python3
import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path


ACT_RE = re.compile(r"^# 第([0-9一二三四五六七八九十百]+)幕[^\n]*$", re.MULTILINE)
SCENE_RE = re.compile(r"^## 场[ \t]*(\d+)[.．、][ \t]*(.+)$", re.MULTILINE)
SPEAKER_RE = re.compile(r"^([^#【】“”\n：:]{1,16})[：:]", re.MULTILINE)

MODERN_TERMS = (
    "流量",
    "闭环",
    "赛道",
    "朋友圈",
    "预算",
    "群众演员",
    "房牙",
    "热度",
    "高端美食",
    "门牌",
)


def clean_speaker(value: str) -> str:
    value = re.sub(r"\s+", "", value.strip())
    value = re.sub(r"[（(](?:小声|低声|画外音|轻声|回头|隔窗|笑)[）)]$", "", value)
    return value


def split_acts(text: str):
    matches = list(ACT_RE.finditer(text))
    acts = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        acts.append((match.group(1), text[match.start():end]))
    return acts


def analyze(path: Path):
    text = path.read_text(encoding="utf-8-sig")
    acts = split_acts(text)
    result = {
        "file": str(path.resolve()),
        "characters": len(text),
        "act_count": len(acts),
        "acts": [],
        "modern_terms": {},
        "character_presence": defaultdict(list),
        "warnings": [],
    }

    if not acts:
        result["warnings"].append("No act headings recognized. Check the Markdown format manually.")

    for act_name, act_text in acts:
        scene_matches = list(SCENE_RE.finditer(act_text))
        if not scene_matches:
            result["warnings"].append(f"Act {act_name} has no recognized scene headings.")
        scene_numbers = [int(match.group(1)) for match in scene_matches]
        speakers = Counter(clean_speaker(x) for x in SPEAKER_RE.findall(act_text))
        speakers = Counter({k: v for k, v in speakers.items() if k and not k.startswith("核心")})
        for speaker in speakers:
            result["character_presence"][speaker].append(act_name)

        scenes = []
        for index, match in enumerate(scene_matches):
            end = scene_matches[index + 1].start() if index + 1 < len(scene_matches) else len(act_text)
            chunk = act_text[match.start():end]
            turns = len(SPEAKER_RE.findall(chunk))
            scenes.append(
                {
                    "number": int(match.group(1)),
                    "heading": match.group(2).strip(),
                    "characters": len(chunk),
                    "dialogue_turns": turns,
                }
            )
            if turns <= 3:
                result["warnings"].append(
                    f"Act {act_name} scene {match.group(1)} has only {turns} dialogue turns; check whether it is montage, action, or underdeveloped."
                )

        result["acts"].append(
            {
                "act": act_name,
                "scene_count": len(scene_matches),
                "scene_numbers_sequential": scene_numbers == list(range(1, len(scene_numbers) + 1)),
                "top_speakers": speakers.most_common(10),
                "scenes": scenes,
            }
        )

    for term in MODERN_TERMS:
        hits = [index + 1 for index, line in enumerate(text.splitlines()) if term in line]
        if hits:
            result["modern_terms"][term] = hits

    result["character_presence"] = dict(sorted(result["character_presence"].items()))
    return result


def print_text(result):
    print(f"File: {result['file']}")
    print(f"Acts: {result['act_count']} | Characters: {result['characters']}")
    for act in result["acts"]:
        print(
            f"Act {act['act']}: {act['scene_count']} scenes | sequential={act['scene_numbers_sequential']} | "
            f"top speakers={act['top_speakers'][:6]}"
        )
        for scene in act["scenes"]:
            print(
                f"  {scene['number']:>2}. {scene['heading']} | chars={scene['characters']} | turns={scene['dialogue_turns']}"
            )
    if result["modern_terms"]:
        print("Modern terms:")
        for term, lines in result["modern_terms"].items():
            print(f"  {term}: lines {lines}")
    if result["warnings"]:
        print("Warnings:")
        for warning in result["warnings"]:
            print(f"  - {warning}")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Audit a Markdown screenplay structure.")
    parser.add_argument("screenplay", type=Path)
    parser.add_argument("--json", action="store_true", help="Emit JSON instead of text.")
    args = parser.parse_args()
    result = analyze(args.screenplay)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print_text(result)


if __name__ == "__main__":
    main()
