#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
==============================================================================
Universal Video Vision & Transcript Pipeline (Token-Optimized)
------------------------------------------------------------------------------
Works for ANY public video link across TikTok, YouTube, Instagram, Facebook,
X, Reddit, Twitch, Vimeo, Kick, Dailymotion, etc. — or any local video file.

Token-saving design:
  - Defaults to `--frames 6` combined into ONE timestamped `storyboard.jpg`
    image so multimodal AI sees the entire video in 1 image call (~80% fewer
    vision tokens than inspecting 12-24 separate frame files).
  - Compact `analysis.json` manifest ready for Claude Code, Gemini, Cursor,
    Codex, Windsurf, and Termux.

Usage:
    python3 scripts/video_vision.py --url "https://..." --frames 6 --out ./analysis
    python3 scripts/video_vision.py --file ./clip.mp4 --frames 9 --out ./analysis
==============================================================================
"""

from __future__ import annotations

import argparse
import json
import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Optional

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

try:
    from social_tool import SocialAnalyzer
except ImportError:
    SocialAnalyzer = None  # type: ignore


def run_cmd(cmd: List[str], timeout: int = 120) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, check=False)


def check_dependencies() -> Dict[str, Any]:
    deps = {
        "yt_dlp": shutil.which("yt-dlp") is not None,
        "ffmpeg": shutil.which("ffmpeg") is not None,
        "ffprobe": shutil.which("ffprobe") is not None,
        "pillow": False,
        "faster_whisper": False,
        "openai_whisper": False,
    }
    for mod, key in [("PIL", "pillow"), ("faster_whisper", "faster_whisper")]:
        try:
            __import__(mod)
            deps[key] = True
        except ImportError:
            pass
    if not deps["faster_whisper"]:
        try:
            __import__("whisper")
            deps["openai_whisper"] = True
        except ImportError:
            pass
    return deps


def probe_video(video_path: Path) -> Dict[str, Any]:
    if not shutil.which("ffprobe"):
        return {}
    res = run_cmd(
        ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(video_path)],
        timeout=30,
    )
    if res.returncode != 0 or not res.stdout.strip():
        return {}
    try:
        raw = json.loads(res.stdout)
    except ValueError:
        return {}
    fmt = raw.get("format") or {}
    streams = raw.get("streams") or []
    vs = next((s for s in streams if s.get("codec_type") == "video"), {})
    aus = next((s for s in streams if s.get("codec_type") == "audio"), {})
    try:
        dur = round(float(fmt.get("duration") or vs.get("duration") or 0.0), 2)
    except ValueError:
        dur = 0.0
    return {
        "duration_sec": dur,
        "width": vs.get("width"),
        "height": vs.get("height"),
        "has_audio": bool(aus),
    }


def extract_frames(video_path: Path, frames_dir: Path, num_frames: int, duration: float) -> List[Dict[str, Any]]:
    if not shutil.which("ffmpeg"):
        return []
    frames_dir.mkdir(parents=True, exist_ok=True)
    num_frames = max(1, min(num_frames, 24))
    out: List[Dict[str, Any]] = []
    if duration > 0.5:
        step = duration / (num_frames + 1)
        for idx in range(1, num_frames + 1):
            ts = round(step * idx, 2)
            fpath = frames_dir / f"frame_{idx:02d}_{int(ts):04d}s.jpg"
            res = run_cmd(["ffmpeg", "-y", "-ss", str(ts), "-i", str(video_path), "-frames:v", "1", "-q:v", "3", str(fpath)], timeout=30)
            if res.returncode == 0 and fpath.exists():
                out.append({"i": idx, "t": ts, "path": str(fpath)})
    else:
        run_cmd(["ffmpeg", "-y", "-i", str(video_path), "-vf", "fps=1,scale=720:-2", "-frames:v", str(num_frames), "-q:v", "3", str(frames_dir / "frame_%02d.jpg")], timeout=60)
        for idx, p in enumerate(sorted(frames_dir.glob("frame_*.jpg")), 1):
            out.append({"i": idx, "t": None, "path": str(p)})
    return out


def build_storyboard(frames: List[Dict[str, Any]], out_path: Path) -> Optional[str]:
    if not frames:
        return None
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return None
    imgs, labels = [], []
    for f in frames:
        p = Path(f["path"])
        if p.exists():
            imgs.append(Image.open(p).convert("RGB"))
            ts = f.get("t")
            labels.append(f"{int(ts // 60):02d}:{int(ts % 60):02d}" if ts is not None else f"#{f['i']}")
    if not imgs:
        return None

    cols = 3 if len(imgs) <= 6 else min(4, max(2, math.ceil(math.sqrt(len(imgs)))))
    rows = math.ceil(len(imgs) / cols)
    tw = 320
    ratio = imgs[0].height / max(1, imgs[0].width)
    th = max(180, min(520, int(tw * ratio)))
    pad = 8
    canvas = Image.new("RGB", (cols * tw + (cols + 1) * pad, rows * th + (rows + 1) * pad), (10, 10, 14))
    draw = ImageDraw.Draw(canvas)
    for idx, (im, label) in enumerate(zip(imgs, labels)):
        r, c = divmod(idx, cols)
        x, y = pad + c * (tw + pad), pad + r * (th + pad)
        canvas.paste(im.resize((tw, th), Image.Resampling.LANCZOS), (x, y))
        draw.rectangle([x + 6, y + 6, x + 64, y + 28], fill=(0, 0, 0))
        draw.text((x + 12, y + 10), label, fill=(37, 244, 238))
    canvas.save(out_path, quality=86)
    return str(out_path)


def transcribe_audio(video_path: Path, out_dir: Path, model_size: str) -> Dict[str, Any]:
    if not shutil.which("ffmpeg"):
        return {"status": "missing_ffmpeg"}
    wav = out_dir / "audio.wav"
    res = run_cmd(["ffmpeg", "-y", "-i", str(video_path), "-vn", "-ac", "1", "-ar", "16000", str(wav)], timeout=90)
    if res.returncode != 0 or not wav.exists():
        return {"status": "no_audio"}
    try:
        from faster_whisper import WhisperModel
        model = WhisperModel(model_size, device="cpu", compute_type="int8")
        segs_iter, info = model.transcribe(str(wav), beam_size=1)
        text = " ".join(s.text.strip() for s in segs_iter if s.text.strip())
        return {"status": "ok", "engine": "faster-whisper", "lang": getattr(info, "language", ""), "text": text[:2000]}
    except ImportError:
        return {"status": "missing_dependency", "hint": "pip install faster-whisper"}
    except Exception as exc:
        return {"status": "error", "error": str(exc)}


def main() -> None:
    p = argparse.ArgumentParser(description="Universal token-optimized video vision pipeline.")
    p.add_argument("--url", help="Any supported public social video URL.")
    p.add_argument("--file", help="Local video file path.")
    p.add_argument("--frames", type=int, default=6, help="Keyframes to merge into storyboard.jpg (default: 6 to save tokens).")
    p.add_argument("--out", help="Output directory.")
    p.add_argument("--no-transcript", action="store_true", help="Skip Whisper audio transcription.")
    p.add_argument("--whisper-model", default="base", help="Whisper model size (default: base).")
    args = p.parse_args()

    deps = check_dependencies()
    out_dir = Path(args.out).expanduser().resolve() if args.out else Path(tempfile.mkdtemp(prefix="social_vision_"))
    out_dir.mkdir(parents=True, exist_ok=True)
    result: Dict[str, Any] = {"ok": False, "output_dir": str(out_dir), "deps": deps}

    video_path: Optional[Path] = None
    if args.file:
        cand = Path(args.file).expanduser().resolve()
        if not cand.exists():
            print(json.dumps({"ok": False, "error": f"File not found: {cand}"}))
            sys.exit(1)
        video_path = cand
    elif args.url and SocialAnalyzer is not None:
        analyzer = SocialAnalyzer()
        meta = analyzer.analyze(args.url, compact=True)
        result["meta"] = meta.get("data")
        ok, msg = analyzer.download(args.url, out_dir, audio_only=False, quiet=True)
        if not ok:
            result["error"] = msg
            result["ok"] = bool(meta.get("ok"))
            print(json.dumps(result, ensure_ascii=False, indent=2))
            sys.exit(0 if result["ok"] else 1)
        video_path = Path(msg)
        result["video_path"] = str(video_path)
    else:
        print(json.dumps({"ok": False, "error": "Provide --url or --file"}))
        sys.exit(1)

    media = probe_video(video_path)
    result["media"] = media
    if deps["ffmpeg"]:
        frames = extract_frames(video_path, out_dir / "frames", args.frames, float(media.get("duration_sec") or 0.0))
        result["frame_count"] = len(frames)
        result["storyboard_path"] = build_storyboard(frames, out_dir / "storyboard.jpg")
        if not args.no_transcript and media.get("has_audio", True):
            result["transcript"] = transcribe_audio(video_path, out_dir, args.whisper_model)
    result["ok"] = True
    (out_dir / "analysis.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
