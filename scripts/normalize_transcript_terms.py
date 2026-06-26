from __future__ import annotations

import json
import re
from pathlib import Path


TRANSCRIPT_DIR = Path("transcript")


REPLACEMENTS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\bOCR ([12]) \.0\b"), r"OCR \1.0"),
    (re.compile(r"\b([0-9]+) \.([0-9]+)\b"), r"\1.\2"),
    (re.compile(r"\bPP -OCR\b"), "PP-OCR"),
    (re.compile(r"\bGutty OCR 2\.0\b"), "GOT-OCR 2.0"),
    (re.compile(r"\bIBM Dockling\b"), "IBM Docling"),
    (re.compile(r"\bDockling\b"), "Docling"),
    (re.compile(r"\bAllen AI, almost CR2 -7B\b"), "AllenAI olmOCR-7B"),
    (re.compile(r"\bQ4KM gguf\b"), "Q4_K_M GGUF"),
    (re.compile(r"\bllama \.cpp\b"), "llama.cpp"),
    (re.compile(r"\blatex\b", re.IGNORECASE), "LaTeX"),
    (re.compile(r"\bjpeg\b", re.IGNORECASE), "JPEG"),
    (re.compile(r"\bdesktop TPU\b"), "desktop GPU"),
    (re.compile(r"\b([0-9]+) -bit\b"), r"\1-bit"),
    (re.compile(r"\b([0-9]+) -gigabyte\b"), r"\1-gigabyte"),
    (re.compile(r"\bhigh -resolution\b"), "high-resolution"),
    (re.compile(r"\bmulti -page\b"), "multi-page"),
    (re.compile(r"\btrade -offs\b"), "trade-offs"),
    (re.compile(r"\bworst -case\b"), "worst-case"),
    (re.compile(r"\b4 -bit\b"), "4-bit"),
    (re.compile(r"\bfour -lane\b"), "four-lane"),
    (re.compile(r"\btwo -lane\b"), "two-lane"),
    (re.compile(r"\btop -tier\b"), "top-tier"),
    (re.compile(r"\benterprise -grade\b"), "enterprise-grade"),
    (re.compile(r"\bcloud -based\b"), "cloud-based"),
    (re.compile(r"\b([0-9]+)GB\b"), r"\1 GB"),
    (re.compile(r"\bAI native\b"), "AI-native"),
    (
        re.compile(r"^But for structure, so things like academic papers, math, complex tables, you have to$"),
        "But for structure - academic papers, math, complex tables -",
    ),
    (re.compile(r"^it, you'd use\b"), "you'd use"),
    (re.compile(r"^dealing with\b"), "You're dealing with"),
]


def fmt_clock(seconds: float) -> str:
    seconds = max(0.0, float(seconds))
    minutes, sec = divmod(seconds, 60)
    hours, minutes = divmod(int(minutes), 60)
    return f"{hours:02d}:{minutes:02d}:{sec:05.2f}"


def fmt_srt(seconds: float) -> str:
    seconds = max(0.0, float(seconds))
    whole = int(seconds)
    millis = int(round((seconds - whole) * 1000))
    if millis == 1000:
        whole += 1
        millis = 0
    hours, rem = divmod(whole, 3600)
    minutes, sec = divmod(rem, 60)
    return f"{hours:02d}:{minutes:02d}:{sec:02d},{millis:03d}"


def normalize(text: str) -> str:
    for pattern, replacement in REPLACEMENTS:
        text = pattern.sub(replacement, text)
    return text


def make_map(segments: list[dict], duration: float) -> str:
    beats: list[list[dict]] = []
    current: list[dict] = []
    beat_start = 0.0

    for segment in segments:
        if not current:
            beat_start = segment["start"]
        current.append(segment)
        span = segment["end"] - beat_start
        ends_sentence = segment["text"].rstrip().endswith((".", "?", "!"))
        if span >= 42 and ends_sentence:
            beats.append(current)
            current = []
        elif span >= 58:
            beats.append(current)
            current = []

    if current:
        beats.append(current)

    lines = [
        "# Transcript Map",
        "",
        f"- Duration: {fmt_clock(duration)}",
        f"- Segments: {len(segments)}",
        f"- Beats: {len(beats)}",
        "",
    ]
    for index, beat in enumerate(beats, start=1):
        start = beat[0]["start"]
        end = beat[-1]["end"]
        text = " ".join(item["text"].strip() for item in beat)
        summary = text[:140].strip()
        if len(text) > 140:
            summary += "..."
        lines.extend([f"## Beat {index}: {fmt_clock(start)} - {fmt_clock(end)}", "", summary, ""])
    return "\n".join(lines)


def main() -> None:
    segments_path = TRANSCRIPT_DIR / "segments.json"
    metadata_path = TRANSCRIPT_DIR / "metadata.json"
    segments = json.loads(segments_path.read_text(encoding="utf-8"))
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))

    for segment in segments:
        segment["text"] = normalize(segment["text"])

    segments_path.write_text(json.dumps(segments, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    transcript_lines = [
        f"[{fmt_clock(segment['start'])} - {fmt_clock(segment['end'])}] {segment['text']}"
        for segment in segments
    ]
    (TRANSCRIPT_DIR / "transcript.txt").write_text("\n".join(transcript_lines) + "\n", encoding="utf-8")

    srt_lines: list[str] = []
    for index, segment in enumerate(segments, start=1):
        srt_lines.extend(
            [
                str(index),
                f"{fmt_srt(segment['start'])} --> {fmt_srt(segment['end'])}",
                segment["text"],
                "",
            ]
        )
    (TRANSCRIPT_DIR / "transcript.srt").write_text("\n".join(srt_lines), encoding="utf-8")
    (TRANSCRIPT_DIR / "transcript-map.md").write_text(
        make_map(segments, float(metadata["duration"])),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
