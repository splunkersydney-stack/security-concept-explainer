#!/usr/bin/env python3
"""Render evenly spaced Remotion stills and stitch them into a 4x2 QA contact sheet."""

from __future__ import annotations

import argparse
import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def stitch_with_pillow(frame_paths: list[Path], out_path: Path, cols: int = 4) -> None:
    """Stitch frame images into a grid contact sheet using Pillow."""
    from PIL import Image, ImageDraw

    images = [Image.open(p).convert("RGB") for p in frame_paths]
    w, h = images[0].size
    thumb_w = 640
    thumb_h = int(round(thumb_w * (h / w)))
    rows = math.ceil(len(images) / cols)

    canvas = Image.new("RGB", (cols * thumb_w, rows * thumb_h), (11, 16, 32))
    draw = ImageDraw.Draw(canvas)

    for idx, img in enumerate(images):
        resized = img.resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        r = idx // cols
        c = idx % cols
        x0 = c * thumb_w
        y0 = r * thumb_h
        canvas.paste(resized, (x0, y0))
        # Subtle tile border
        draw.rectangle([x0, y0, x0 + thumb_w - 1, y0 + thumb_h - 1], outline=(56, 189, 248), width=2)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path, format="PNG")


def stitch_with_ffmpeg(frame_dir: Path, out_path: Path, cols: int, rows: int) -> None:
    """Stitch frame_00.png.. into a contact sheet using ffmpeg tile filter."""
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("Neither Pillow nor ffmpeg is available to stitch the QA contact sheet.")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            ffmpeg,
            "-y",
            "-i",
            str(frame_dir / "frame_%02d.png"),
            "-vf",
            f"scale=640:-1,tile={cols}x{rows}",
            str(out_path),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a 4x2 Remotion visual QA filmstrip")
    parser.add_argument("--project-dir", required=True, help="Path to Remotion project root")
    parser.add_argument("--composition", required=True, help="Remotion composition ID")
    parser.add_argument("--frames", required=True, type=int, help="Total durationInFrames of composition")
    parser.add_argument("--out", required=True, help="Output PNG path for the contact sheet")
    parser.add_argument("--count", type=int, default=8, help="Number of frames to sample (default: 8)")
    args = parser.parse_args()

    project_dir = Path(args.project_dir).resolve()
    out_path = Path(args.out).resolve()
    total_frames = max(2, args.frames)
    count = max(2, args.count)

    # Sample evenly across [5%, 95%] of the timeline to avoid blank fade-in/out endpoints
    start_f = max(0, int(round(total_frames * 0.04)))
    end_f = max(start_f + 1, int(round(total_frames * 0.96)))
    if count == 1:
        sample_frames = [start_f]
    else:
        sample_frames = [
            int(round(start_f + i * (end_f - start_f) / (count - 1))) for i in range(count)
        ]

    with tempfile.TemporaryDirectory(prefix="remotion_qa_") as tmp:
        tmp_dir = Path(tmp)
        frame_paths: list[Path] = []

        for idx, frame_num in enumerate(sample_frames):
            frame_file = tmp_dir / f"frame_{idx:02d}.png"
            print(f"[{idx + 1}/{count}] Rendering still frame {frame_num}...")
            subprocess.run(
                [
                    "npx",
                    "remotion",
                    "still",
                    args.composition,
                    str(frame_file),
                    f"--frame={frame_num}",
                ],
                cwd=str(project_dir),
                check=True,
            )
            frame_paths.append(frame_file)

        cols = 4 if count >= 4 else count
        rows = math.ceil(count / cols)

        try:
            stitch_with_pillow(frame_paths, out_path, cols=cols)
        except ImportError:
            stitch_with_ffmpeg(tmp_dir, out_path, cols=cols, rows=rows)

    print(f"Saved QA filmstrip ({count} frames -> {cols}x{rows}) to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
