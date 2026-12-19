#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
==============================================================================
Universal Social Media Analyzer (Token-Optimized AI Agent + Termux Engine)
------------------------------------------------------------------------------
Auto-detects and analyzes public content from 15+ social platforms in ONE script:
  TikTok, YouTube, Instagram, Facebook, X (Twitter), Reddit, Telegram,
  Snapchat, Twitch, Threads, LinkedIn, Pinterest, Vimeo, Dailymotion, Kick,
  SoundCloud, Bilibili — plus universal OpenGraph fallback for any web link.

Built for AI Agents (Claude Code, Gemini CLI, Cursor, Codex, Windsurf, Termux):
  - `--compact` (default): trims null/empty/bloated fields to save ~70-85% tokens
  - `--full`: emits all available metadata fields
  - `--download-video` / `--download-audio`: saves media locally

Requirements:
    pip install requests
    (Recommended): pip install yt-dlp
    (Optional YouTube captions): pip install youtube-transcript-api

Usage:
    python3 scripts/social_tool.py --url "https://..." --compact
    python3 scripts/social_tool.py --url "https://..." --full
    python3 scripts/social_tool.py --detect "https://..."
    python3 scripts/social_tool.py   # interactive Termux menu
==============================================================================
"""

from __future__ import annotations

import argparse
import html as html_lib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from urllib.parse import parse_qs, urlparse

try:
    import requests
except ImportError:
    print("[!] Missing 'requests'. Run: pip install requests", file=sys.stderr)
    sys.exit(1)


DEFAULT_TIMEOUT = 25
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "ar,en-US;q=0.9,en;q=0.8",
}

PLATFORM_DOMAINS: Dict[str, Tuple[str, ...]] = {
    "tiktok": ("tiktok.com", "vt.tiktok.com", "vm.tiktok.com", "douyin.com"),
    "youtube": ("youtube.com", "youtu.be", "youtube-nocookie.com"),
    "instagram": ("instagram.com", "instagr.am"),
    "facebook": ("facebook.com", "fb.watch", "fb.com", "m.facebook.com"),
    "x": ("x.com", "twitter.com", "mobile.twitter.com", "t.co"),
    "reddit": ("reddit.com", "redd.it", "old.reddit.com"),
    "telegram": ("t.me", "telegram.me", "telegram.org"),
    "snapchat": ("snapchat.com", "story.snapchat.com"),
    "twitch": ("twitch.tv", "clips.twitch.tv"),
    "threads": ("threads.net",),
    "linkedin": ("linkedin.com", "lnkd.in"),
    "pinterest": ("pinterest.com", "pin.it"),
    "vimeo": ("vimeo.com",),
    "dailymotion": ("dailymotion.com", "dai.ly"),
    "kick": ("kick.com",),
    "soundcloud": ("soundcloud.com",),
    "bilibili": ("bilibili.com", "b23.tv"),
}


# ==============================================================================
# Helpers
# ==============================================================================

def extract_url(raw: str) -> str:
    m = re.search(r"https?://[^\s\"'<>]+", raw.strip())
    return m.group(0).rstrip(".,;)!؟،]") if m else raw.strip()


def detect_platform(url: str) -> str:
    host = urlparse(extract_url(url)).netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    for name, domains in PLATFORM_DOMAINS.items():
        if any(host == d or host.endswith("." + d) for d in domains):
            return name
    return "web"


def safe_int(v: Any, default: int = 0) -> int:
    try:
        return int(float(v)) if v not in (None, "") else default
    except (ValueError, TypeError):
        return default


def compact_dict(data: Dict[str, Any], max_desc: int = 500) -> Dict[str, Any]:
    """Strip empty/null/zero fields and truncate oversized text to save AI tokens."""
    out: Dict[str, Any] = {}
    for k, v in data.items():
        if v is None or v == "" or v == [] or v == {} or v == 0 or v is False:
            continue
        if isinstance(v, dict):
            nested = compact_dict(v, max_desc=max_desc)
            if nested:
                out[k] = nested
        elif isinstance(v, str) and k in ("description", "caption", "bio", "transcript_text"):
            limit = 1600 if k == "transcript_text" else max_desc
            out[k] = (v[:limit].rstrip() + "…") if len(v) > limit else v
        elif isinstance(v, list) and k == "tags":
            out[k] = v[:12]
        else:
            out[k] = v
    return out


def extract_youtube_id(url: str) -> Optional[str]:
    parsed = urlparse(url)
    host = parsed.netloc.lower()
    if "youtu.be" in host:
        vid = parsed.path.strip("/").split("/")[0]
        return vid if re.match(r"^[A-Za-z0-9_-]{11}$", vid) else None
    qs = parse_qs(parsed.query)
    if "v" in qs and qs["v"]:
        return qs["v"][0]
    for prefix in ("/shorts/", "/embed/", "/live/", "/v/"):
        if prefix in parsed.path:
            return parsed.path.split(prefix, 1)[1].split("/")[0].split("?")[0]
    return None


def get_default_output_dir() -> Path:
    termux_dl = Path("/sdcard/Download/SocialAgentSkills")
    if Path("/sdcard/Download").exists() and os.access("/sdcard/Download", os.W_OK):
        termux_dl.mkdir(parents=True, exist_ok=True)
        return termux_dl
    local_dir = Path.cwd() / "social_downloads"
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir


# ==============================================================================
# Platform Extractors (Layered Fallback Chain)
# ==============================================================================

class SocialAnalyzer:
    def __init__(self, timeout: int = DEFAULT_TIMEOUT) -> None:
        self.timeout = timeout
        self.session = requests.Session()
        self.has_ytdlp = shutil.which("yt-dlp") is not None

    def resolve_url(self, url: str) -> str:
        try:
            r = self.session.get(url, headers=HEADERS, allow_redirects=True, timeout=self.timeout, stream=True)
            final = r.url or url
            r.close()
            return final
        except requests.RequestException:
            return url

    def _from_tikwm(self, url: str) -> Optional[Dict[str, Any]]:
        try:
            r = self.session.post(
                "https://www.tikwm.com/api/",
                data={"url": url, "hd": 1},
                headers={"User-Agent": HEADERS["User-Agent"], "Referer": "https://www.tikwm.com/"},
                timeout=self.timeout,
            )
            payload = r.json() if r.status_code == 200 else None
        except (requests.RequestException, ValueError):
            return None
        if not payload or payload.get("code") != 0:
            return None
        d = payload.get("data") or {}
        a = d.get("author") or {}
        return {
            "platform": "tiktok",
            "source": "tikwm_api",
            "id": str(d.get("id") or ""),
            "url": url,
            "title": str(d.get("title") or ""),
            "duration_sec": safe_int(d.get("duration")),
            "region": str(d.get("region") or ""),
            "views": safe_int(d.get("play_count")),
            "likes": safe_int(d.get("digg_count")),
            "comments": safe_int(d.get("comment_count")),
            "shares": safe_int(d.get("share_count")),
            "saves": safe_int(d.get("collect_count")),
            "music": str((d.get("music_info") or {}).get("title") or ""),
            "author": {
                "username": str(a.get("unique_id") or ""),
                "name": str(a.get("nickname") or ""),
                "id": str(a.get("id") or ""),
            },
            "download_url": str(d.get("hdplay") or d.get("play") or ""),
        }

    def _from_youtube_transcript(self, video_id: str) -> Optional[str]:
        if not video_id:
            return None
        try:
            from youtube_transcript_api import YouTubeTranscriptApi
            api = YouTubeTranscriptApi()
            if hasattr(api, "fetch"):
                items = api.fetch(video_id, languages=["ar", "en", "en-US"])
                return " ".join(str(getattr(i, "text", "")).strip() for i in items).strip()
            raw = YouTubeTranscriptApi.get_transcript(video_id, languages=["ar", "en", "en-US"])
            return " ".join(str(i.get("text", "")).strip() for i in raw).strip()
        except Exception:
            return None

    def _from_ytdlp(self, url: str, platform: str) -> Optional[Dict[str, Any]]:
        if not self.has_ytdlp:
            return None
        cmd = ["yt-dlp", "--dump-single-json", "--no-warnings", "--skip-download", url]
        try:
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=60, check=False)
            if res.returncode != 0 or not res.stdout.strip():
                return None
            raw = json.loads(res.stdout)
        except (subprocess.SubprocessError, ValueError, OSError):
            return None

        ud = str(raw.get("upload_date") or "")
        if len(ud) == 8 and ud.isdigit():
            ud = f"{ud[:4]}-{ud[4:6]}-{ud[6:8]}"
        chapters = [
            f"{int(c.get('start_time', 0) // 60):02d}:{int(c.get('start_time', 0) % 60):02d} {c.get('title', '')}".strip()
            for c in (raw.get("chapters") or [])[:15]
        ]
        info: Dict[str, Any] = {
            "platform": platform,
            "source": "yt-dlp",
            "id": str(raw.get("id") or ""),
            "url": str(raw.get("webpage_url") or url),
            "title": str(raw.get("title") or ""),
            "description": str(raw.get("description") or ""),
            "duration_sec": safe_int(raw.get("duration")),
            "upload_date": ud,
            "views": safe_int(raw.get("view_count")),
            "likes": safe_int(raw.get("like_count")),
            "comments": safe_int(raw.get("comment_count")),
            "reposts": safe_int(raw.get("repost_count")),
            "tags": [str(t) for t in (raw.get("tags") or [])[:15]],
            "chapters": chapters,
            "author": {
                "name": str(raw.get("uploader") or raw.get("channel") or ""),
                "handle": str(raw.get("uploader_id") or ""),
                "url": str(raw.get("uploader_url") or raw.get("channel_url") or ""),
                "followers": safe_int(raw.get("channel_follower_count")),
            },
            "thumbnail": str(raw.get("thumbnail") or ""),
        }
        if platform == "youtube":
            vid = str(raw.get("id") or extract_youtube_id(url) or "")
            tr = self._from_youtube_transcript(vid)
            if tr:
                info["transcript_text"] = tr
        return info

    def _from_opengraph(self, url: str, platform: str) -> Optional[Dict[str, Any]]:
        try:
            r = self.session.get(url, headers=HEADERS, timeout=self.timeout, allow_redirects=True)
            if r.status_code != 200:
                return None
            page = r.text
            resolved = r.url or url
        except requests.RequestException:
            return None

        def og(prop: str) -> str:
            m = re.search(
                rf'<meta[^>]+(?:property|name)=["\']{re.escape(prop)}["\'][^>]+content=["\'](.*?)["\']',
                page,
                re.IGNORECASE | re.DOTALL,
            )
            return html_lib.unescape(m.group(1)).strip() if m else ""

        title = og("og:title") or og("twitter:title")
        desc = og("og:description") or og("description") or og("twitter:description")
        img = og("og:image") or og("twitter:image")
        if not (title or desc):
            return None
        return {
            "platform": platform,
            "source": "opengraph_html",
            "url": resolved,
            "title": title,
            "description": desc,
            "thumbnail": img,
        }

    def analyze(self, raw_url: str, compact: bool = True) -> Dict[str, Any]:
        url = extract_url(raw_url)
        platform = detect_platform(url)
        resolved = self.resolve_url(url) if platform in ("tiktok", "facebook", "x", "pinterest") else url
        if platform == "web":
            platform = detect_platform(resolved)

        data: Optional[Dict[str, Any]] = None
        if platform == "tiktok":
            data = self._from_tikwm(url) or (self._from_tikwm(resolved) if resolved != url else None)
        if not data:
            data = self._from_ytdlp(resolved, platform)
        if not data:
            data = self._from_opengraph(resolved, platform)

        if not data:
            return {
                "ok": False,
                "platform": platform,
                "url": resolved,
                "error": "Could not extract metadata (content may be private, deleted, login-walled, or yt-dlp is missing).",
            }

        payload = compact_dict(data) if compact else data
        return {"ok": True, "mode": "compact" if compact else "full", "data": payload}

    def download(self, url: str, out_dir: Path, audio_only: bool = False, quiet: bool = False) -> Tuple[bool, str]:
        if not self.has_ytdlp:
            return False, "yt-dlp not installed. Run: pip install yt-dlp"
        out_dir.mkdir(parents=True, exist_ok=True)
        out_tpl = str(out_dir / "social_%(extractor)s_%(id)s.%(ext)s")
        cmd = (
            ["yt-dlp", "-x", "--audio-format", "mp3", "-o", out_tpl, url]
            if audio_only
            else ["yt-dlp", "-f", "mp4[height<=720]/best[height<=720]/best", "-o", out_tpl, url]
        )
        try:
            res = subprocess.run(
                cmd,
                check=False,
                stdout=subprocess.DEVNULL if quiet else None,
                stderr=subprocess.DEVNULL if quiet else None,
            )
            if res.returncode == 0:
                files = sorted(out_dir.glob("social_*.*"), key=lambda p: p.stat().st_mtime, reverse=True)
                return True, str(files[0]) if files else str(out_dir)
            return False, f"yt-dlp exited with code {res.returncode}"
        except OSError as exc:
            return False, str(exc)


def run_interactive() -> None:
    analyzer = SocialAnalyzer()
    out_dir = get_default_output_dir()
    print("=" * 62)
    print("  social-agent-skills | Universal Analyzer (Termux Edition)")
    print("=" * 62)
    print(f" Platforms: TikTok · YouTube · IG · FB · X · Reddit · TG +10")
    print(f" Output   : {out_dir}")
    while True:
        print("\n[1] Analyze any social link (compact JSON)")
        print("[2] Download video (MP4)")
        print("[3] Download audio only (MP3)")
        print("[0] Exit")
        ch = input("\nChoice (or paste any URL): ").strip()
        if ch == "0":
            break
        elif ch in ("2", "3"):
            url = input("Paste URL: ").strip()
            ok, msg = analyzer.download(url, out_dir, audio_only=(ch == "3"))
            print(f"[{'+' if ok else '!'}] {msg}")
        else:
            url = input("Paste URL: ").strip() if ch == "1" else ch
            print(json.dumps(analyzer.analyze(url, compact=True), ensure_ascii=False, indent=2))


def main() -> None:
    p = argparse.ArgumentParser(description="Universal Token-Optimized Social Media Analyzer (15+ platforms).")
    p.add_argument("--url", help="Any public social media URL.")
    p.add_argument("--detect", help="Only print the detected platform name.")
    p.add_argument("--compact", action="store_true", default=True, help="Compact token-saving JSON (default).")
    p.add_argument("--full", action="store_true", help="Emit full untruncated JSON fields.")
    p.add_argument("--download-video", action="store_true", help="Download video (MP4).")
    p.add_argument("--download-audio", action="store_true", help="Download audio only (MP3).")
    p.add_argument("--out", help="Output directory for downloads.")
    args = p.parse_args()

    if args.detect:
        print(detect_platform(args.detect))
        return

    if not args.url:
        try:
            run_interactive()
        except KeyboardInterrupt:
            print("\n[!] Stopped.")
        return

    analyzer = SocialAnalyzer()
    result = analyzer.analyze(args.url, compact=not args.full)

    if args.download_video or args.download_audio:
        out_dir = Path(args.out).expanduser().resolve() if args.out else get_default_output_dir()
        dl: Dict[str, Any] = {}
        if args.download_video:
            ok, msg = analyzer.download(args.url, out_dir, audio_only=False, quiet=True)
            dl["video_path"] = msg if ok else None
            dl["video_error"] = None if ok else msg
        if args.download_audio:
            ok, msg = analyzer.download(args.url, out_dir, audio_only=True, quiet=True)
            dl["audio_path"] = msg if ok else None
            dl["audio_error"] = None if ok else msg
        result["downloads"] = dl

    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if result.get("ok") else 1)


if __name__ == "__main__":
    main()
