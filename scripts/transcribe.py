#!/usr/bin/env python3
"""
Podcast transcription using faster-whisper.
Outputs JSON to stdout with timestamped segments.
"""

import argparse
import json
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

# Load .env from project root
project_root = Path(__file__).parent.parent
load_dotenv(project_root / ".env")


def format_timecode(seconds: float) -> str:
    """Convert seconds to HH:MM:SS.mmm timecode format."""
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    ms = int((seconds % 1) * 1000)
    return f"{h:02d}:{m:02d}:{s:02d}.{ms:03d}"


def format_duration(seconds: float) -> str:
    """Convert seconds to HH:MM:SS format."""
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


def get_device():
    """Detect best available device for faster-whisper."""
    # faster-whisper/ctranslate2 only supports cuda and cpu
    try:
        import torch
        if torch.cuda.is_available():
            return "cuda"
    except ImportError:
        pass
    return "cpu"


def get_audio_duration(audio_path: str) -> float:
    """Get audio duration using ffprobe."""
    import subprocess
    result = subprocess.run(
        ["ffprobe", "-v", "quiet", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", audio_path],
        capture_output=True, text=True
    )
    return float(result.stdout.strip())


def transcribe(audio_path: str, model_size: str = "base", language: str = None):
    """
    Transcribe audio using faster-whisper.

    Returns dict with segments and duration.
    """
    from faster_whisper import WhisperModel

    device = get_device()
    compute_type = "float16" if device == "cuda" else "int8"

    # Get audio duration
    print(f"Loading audio: {audio_path}", file=sys.stderr)
    duration_sec = get_audio_duration(audio_path)

    # Load model
    print(f"Loading {model_size} model on {device}...", file=sys.stderr)
    model = WhisperModel(model_size, device=device, compute_type=compute_type)

    # Transcribe with VAD filter
    print("Transcribing...", file=sys.stderr)
    segments_iter, info = model.transcribe(
        audio_path,
        language=language,
        vad_filter=True,
        vad_parameters=dict(min_silence_duration_ms=500)
    )

    detected_language = info.language
    print(f"Detected language: {detected_language} (probability: {info.language_probability:.2f})", file=sys.stderr)

    # Build output segments
    segments = []
    for seg in segments_iter:
        start_sec = round(seg.start, 3)
        end_sec = round(seg.end, 3)
        segments.append({
            "start": start_sec,
            "end": end_sec,
            "start_timecode": format_timecode(start_sec),
            "end_timecode": format_timecode(end_sec),
            "duration_sec": round(end_sec - start_sec, 2),
            "speaker": "SPEAKER_00",  # No diarization, single speaker placeholder
            "text": seg.text.strip()
        })

    # Extract episode name from filename
    episode_name = Path(audio_path).stem

    return {
        "episode_name": episode_name,
        "duration_sec": round(duration_sec, 2),
        "duration_formatted": format_duration(duration_sec),
        "language": detected_language,
        "speakers": ["SPEAKER_00"],
        "speaker_count": 1,
        "segment_count": len(segments),
        "segments": segments
    }


def main():
    parser = argparse.ArgumentParser(description="Transcribe podcast audio")
    parser.add_argument("audio_path", help="Path to audio file")
    parser.add_argument("--model", default="base", choices=["tiny", "base", "small", "medium", "large-v2", "large-v3"])
    parser.add_argument("--language", default=None, help="Language code (e.g., 'en', 'es'). Auto-detect if not specified.")
    parser.add_argument("--output-dir", default="output", help="Directory to save transcript JSON (default: output)")

    args = parser.parse_args()

    if not os.path.exists(args.audio_path):
        print(f"Error: File not found: {args.audio_path}", file=sys.stderr)
        sys.exit(1)

    result = transcribe(
        args.audio_path,
        model_size=args.model,
        language=args.language
    )

    # Save to file
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    episode_name = Path(args.audio_path).stem
    output_path = output_dir / f"{episode_name}-transcript.json"

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    print(f"Transcript saved to: {output_path}", file=sys.stderr)

    # Also print to stdout
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
