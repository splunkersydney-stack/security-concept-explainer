#!/usr/bin/env python3
"""Generate voiceover narration MP3 and word-level captions.json for Remotion."""

from __future__ import annotations

import argparse
import asyncio
import json
import math
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


def get_audio_duration_sec(audio_path: Path) -> float | None:
    """Return exact audio duration in seconds using ffprobe or afinfo if available."""
    ffprobe = shutil.which("ffprobe")
    if ffprobe:
        try:
            out = subprocess.check_output(
                [
                    ffprobe,
                    "-v",
                    "error",
                    "-show_entries",
                    "format=duration",
                    "-of",
                    "default=noprint_wrappers=1:nokey=1",
                    str(audio_path),
                ],
                text=True,
            ).strip()
            if out:
                return float(out)
        except Exception:
            pass

    afinfo = shutil.which("afinfo")
    if afinfo:
        try:
            out = subprocess.check_output([afinfo, str(audio_path)], text=True)
            match = re.search(r"estimated duration:\s*([0-9.]+)\s*sec", out)
            if match:
                return float(match.group(1))
        except Exception:
            pass

    return None


def proportional_word_timings(text: str, duration_sec: float) -> list[dict[str, Any]]:
    """Build fallback proportional word timestamps weighted by character length."""
    tokens = [tok for tok in re.split(r"\s+", text.strip()) if tok]
    if not tokens:
        return []

    weights = [max(2, len(re.sub(r"[^\w]", "", tok)) + (2 if tok.endswith((".", "!", "?", ",")) else 0)) for tok in tokens]
    total_weight = sum(weights)
    total_ms = int(round(duration_sec * 1000))
    # Leave a small lead-in/lead-out pad
    usable_ms = max(500, total_ms - 250)
    cursor = 100
    words: list[dict[str, Any]] = []

    for tok, w in zip(tokens, weights):
        span = max(80, int(round((w / total_weight) * usable_ms)))
        start_ms = cursor
        end_ms = min(total_ms, start_ms + span)
        words.append({"text": tok, "startMs": start_ms, "endMs": end_ms})
        cursor = end_ms

    return words


async def synthesize_edge(text: str, voice: str, out_mp3: Path) -> tuple[list[dict[str, Any]], float]:
    """Synthesize speech with edge-tts and collect WordBoundary events."""
    import edge_tts

    communicate = edge_tts.Communicate(text, voice, boundary="WordBoundary")
    words: list[dict[str, Any]] = []

    with out_mp3.open("wb") as audio_file:
        async for chunk in communicate.stream():
            chunk_type = chunk.get("type")
            if chunk_type == "audio":
                audio_file.write(chunk["data"])
            elif chunk_type == "WordBoundary":
                offset_ticks = chunk.get("offset", 0)
                duration_ticks = chunk.get("duration", 0)
                word_text = str(chunk.get("text", "")).strip()
                if word_text:
                    start_ms = int(round(offset_ticks / 10_000))
                    dur_ms = max(60, int(round(duration_ticks / 10_000)))
                    words.append(
                        {
                            "text": word_text,
                            "startMs": start_ms,
                            "endMs": start_ms + dur_ms,
                        }
                    )

    duration_sec = get_audio_duration_sec(out_mp3)
    if duration_sec is None:
        if words:
            duration_sec = round((words[-1]["endMs"] + 350) / 1000.0, 3)
        else:
            # Conservative fallback ~150 wpm
            word_count = max(1, len(text.split()))
            duration_sec = round(word_count / 2.5, 3)

    if not words:
        words = proportional_word_timings(text, duration_sec)

    return words, duration_sec


def synthesize_say_fallback(text: str, out_mp3: Path, voice: str = "Daniel") -> tuple[list[dict[str, Any]], float]:
    """Fallback using macOS `say` + ffmpeg/afconvert if offline."""
    say_bin = shutil.which("say")
    if not say_bin:
        raise RuntimeError("macOS `say` binary not found for offline fallback.")

    tmp_aiff = out_mp3.with_suffix(".aiff")
    subprocess.run([say_bin, "-v", voice, "-o", str(tmp_aiff), text], check=True)

    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg:
        subprocess.run(
            [ffmpeg, "-y", "-i", str(tmp_aiff), "-codec:a", "libmp3lame", "-qscale:a", "2", str(out_mp3)],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        tmp_aiff.unlink(missing_ok=True)
    else:
        # Remotion <Audio> also supports wav/m4a if needed; afconvert to m4a/mp3 or keep wav
        afconvert = shutil.which("afconvert")
        if afconvert:
            tmp_m4a = out_mp3.with_suffix(".m4a")
            subprocess.run([afconvert, "-f", "m4af", "-d", "aac", str(tmp_aiff), str(tmp_m4a)], check=True)
            tmp_aiff.unlink(missing_ok=True)
            tmp_m4a.replace(out_mp3)
        else:
            tmp_aiff.replace(out_mp3)

    duration_sec = get_audio_duration_sec(out_mp3) or round(max(1, len(text.split())) / 2.5, 3)
    words = proportional_word_timings(text, duration_sec)
    return words, duration_sec


def synthesize_elevenlabs(text: str, voice_id: str, out_mp3: Path) -> tuple[list[dict[str, Any]], float]:
    """Synthesize speech with ElevenLabs API using ELEVENLABS_API_KEY."""
    api_key = os.environ.get("ELEVENLABS_API_KEY")
    if not api_key:
        raise RuntimeError("ELEVENLABS_API_KEY environment variable is not set.")

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    payload = json.dumps(
        {
            "text": text,
            "model_id": "eleven_multilingual_v2",
            "voice_settings": {"stability": 0.5, "similarity_boost": 0.75},
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        url,
        data=payload,
        headers={
            "xi-api-key": api_key,
            "Content-Type": "application/json",
            "Accept": "audio/mpeg",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        out_mp3.write_bytes(resp.read())

    duration_sec = get_audio_duration_sec(out_mp3) or round(max(1, len(text.split())) / 2.5, 3)
    return proportional_word_timings(text, duration_sec), duration_sec


def synthesize_gemini(text: str, voice: str, out_mp3: Path) -> tuple[list[dict[str, Any]], float]:
    """Synthesize speech with Gemini TTS API using GEMINI_API_KEY."""
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable is not set.")

    import base64
    import wave

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-tts:generateContent?key={api_key}"
    payload = json.dumps(
        {
            "contents": [{"parts": [{"text": text}]}],
            "generationConfig": {
                "responseModalities": ["AUDIO"],
                "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}},
            },
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    inline = data["candidates"][0]["content"]["parts"][0]["inlineData"]
    pcm_bytes = base64.b64decode(inline["data"])

    tmp_wav = out_mp3.with_suffix(".wav")
    with wave.open(str(tmp_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(24000)
        wf.writeframes(pcm_bytes)

    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg:
        subprocess.run(
            [ffmpeg, "-y", "-i", str(tmp_wav), "-codec:a", "libmp3lame", "-qscale:a", "2", str(out_mp3)],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        tmp_wav.unlink(missing_ok=True)
        duration_sec = get_audio_duration_sec(out_mp3) or round(len(pcm_bytes) / (24000 * 2), 3)
    else:
        duration_sec = round(len(pcm_bytes) / (24000 * 2), 3)
        tmp_wav.replace(out_mp3)

    return proportional_word_timings(text, duration_sec), duration_sec


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate narration audio and captions.json")
    parser.add_argument("--script", required=True, help="Path to plain-text narration script")
    parser.add_argument("--out-dir", required=True, help="Output directory for narration.mp3 and captions.json")
    parser.add_argument(
        "--provider",
        choices=["edge", "gemini", "elevenlabs", "say"],
        default="edge",
        help="TTS provider (default: edge)",
    )
    parser.add_argument("--voice", default=None, help="Voice name or ID for the chosen provider")
    parser.add_argument(
        "--fallback-say",
        action="store_true",
        help="Fall back to macOS `say` if the primary provider fails",
    )
    args = parser.parse_args()

    script_path = Path(args.script).resolve()
    if not script_path.is_file():
        print(f"Error: script file not found: {script_path}", file=sys.stderr)
        return 1

    text = " ".join(script_path.read_text(encoding="utf-8").split())
    if not text:
        print("Error: script file is empty.", file=sys.stderr)
        return 1

    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_mp3 = out_dir / "narration.mp3"
    out_captions = out_dir / "captions.json"

    default_voices = {
        "edge": "en-US-AndrewNeural",
        "gemini": "Kore",
        "elevenlabs": "JBFqnCBsd6RMkjVDRZzb",
        "say": "Daniel",
    }
    voice = args.voice or default_voices[args.provider]
    provider_used = args.provider

    try:
        if args.provider == "edge":
            words, duration_sec = asyncio.run(synthesize_edge(text, voice, out_mp3))
        elif args.provider == "gemini":
            words, duration_sec = synthesize_gemini(text, voice, out_mp3)
        elif args.provider == "elevenlabs":
            words, duration_sec = synthesize_elevenlabs(text, voice, out_mp3)
        else:
            words, duration_sec = synthesize_say_fallback(text, out_mp3, voice)
    except Exception as exc:
        if args.fallback_say and args.provider != "say":
            print(f"Warning: {args.provider} failed ({exc}); falling back to macOS say.", file=sys.stderr)
            provider_used = "say"
            voice = "Daniel"
            words, duration_sec = synthesize_say_fallback(text, out_mp3, voice)
        else:
            print(f"Error generating narration with {args.provider}: {exc}", file=sys.stderr)
            return 1

    payload = {
        "durationSec": round(float(duration_sec), 3),
        "provider": provider_used,
        "voice": voice,
        "wordCount": len(words),
        "words": words,
    }
    out_captions.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print(
        f"Generated {out_mp3} and {out_captions} "
        f"(provider={provider_used}, duration={payload['durationSec']}s, words={len(words)})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
