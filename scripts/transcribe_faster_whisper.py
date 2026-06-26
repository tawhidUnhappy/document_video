from __future__ import annotations

import argparse
import json
import os
import re
from pathlib import Path


MUSIC_RE = re.compile(r"^[\u266a-\u266f]+$")


def add_project_cuda_dll_dirs() -> None:
    try:
        import torch
    except Exception:
        return

    torch_lib = Path(torch.__file__).resolve().parent / "lib"
    if not torch_lib.exists():
        return

    os.environ["PATH"] = str(torch_lib) + os.pathsep + os.environ.get("PATH", "")
    if hasattr(os, "add_dll_directory"):
        os.add_dll_directory(str(torch_lib))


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


def clean_word(text: str) -> str:
    text = text.strip()
    if not text:
        return ""
    if MUSIC_RE.match(text):
        return ""
    if text in {"�", "\ufffd"}:
        return ""
    return text


def write_json(path: Path, data: object) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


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
        lines.extend(
            [
                f"## Beat {index}: {fmt_clock(start)} - {fmt_clock(end)}",
                "",
                summary,
                "",
            ]
        )
    return "\n".join(lines)


def main() -> None:
    add_project_cuda_dll_dirs()
    from faster_whisper import WhisperModel

    parser = argparse.ArgumentParser()
    parser.add_argument("audio", type=Path)
    parser.add_argument("--model", default="medium")
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--compute-type", default="float16")
    parser.add_argument("--language", default=None)
    parser.add_argument("--output-dir", type=Path, default=Path("transcript"))
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)

    model = WhisperModel(args.model, device=args.device, compute_type=args.compute_type)
    segments_iter, info = model.transcribe(
        str(args.audio),
        beam_size=5,
        word_timestamps=True,
        language=args.language,
        vad_filter=True,
        vad_parameters={"min_silence_duration_ms": 500},
        condition_on_previous_text=False,
    )

    segments: list[dict] = []
    words: list[dict] = []
    for idx, segment in enumerate(segments_iter, start=1):
        segment_words = []
        for word in segment.words or []:
            text = clean_word(word.word)
            if not text:
                continue
            item = {
                "text": text,
                "start": round(float(word.start), 3),
                "end": round(float(word.end), 3),
                "probability": round(float(word.probability), 4),
            }
            segment_words.append(item)
            words.append(item)

        text = " ".join(item["text"] for item in segment_words).strip()
        if not text:
            text = segment.text.strip()

        segments.append(
            {
                "id": idx,
                "start": round(float(segment.start), 3),
                "end": round(float(segment.end), 3),
                "text": text,
                "avg_logprob": round(float(segment.avg_logprob), 4),
                "no_speech_prob": round(float(segment.no_speech_prob), 4),
                "words": segment_words,
            }
        )
        print(f"[{idx:03d}] {fmt_clock(segment.start)} - {fmt_clock(segment.end)} {text}")

    duration = max([0.0, *(segment["end"] for segment in segments), *(word["end"] for word in words)])
    metadata = {
        "audio": str(args.audio),
        "model": args.model,
        "device": args.device,
        "compute_type": args.compute_type,
        "language": getattr(info, "language", None),
        "language_probability": round(float(getattr(info, "language_probability", 0.0)), 4),
        "duration": round(duration, 3),
        "word_count": len(words),
        "segment_count": len(segments),
    }

    write_json(args.output_dir / "metadata.json", metadata)
    write_json(args.output_dir / "segments.json", segments)
    write_json(args.output_dir / "words.json", words)

    transcript_lines = [
        f"[{fmt_clock(segment['start'])} - {fmt_clock(segment['end'])}] {segment['text']}"
        for segment in segments
    ]
    (args.output_dir / "transcript.txt").write_text("\n".join(transcript_lines) + "\n", encoding="utf-8")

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
    (args.output_dir / "transcript.srt").write_text("\n".join(srt_lines), encoding="utf-8")
    (args.output_dir / "transcript-map.md").write_text(make_map(segments, duration), encoding="utf-8")

    print()
    print(json.dumps(metadata, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
