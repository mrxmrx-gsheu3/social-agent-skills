---
name: social-agent-skills
description: One universal, token-optimized AI agent skill for ALL major social media platforms (TikTok, YouTube, Instagram, Facebook, X/Twitter, Reddit, Telegram, Snapchat, Twitch, Threads, LinkedIn, Pinterest, Vimeo, Dailymotion, Kick, SoundCloud, Bilibili, and any public OpenGraph URL). Uses compact JSON and a single storyboard.jpg grid to save ~70-85% tokens. Includes automatic web-search fallback for cloud chat apps.
---

# social-agent-skills — All-in-One Social Media Skill (Token-Optimized)

Use this skill whenever the user sends **ANY social media link** (TikTok, YouTube, Instagram, Facebook, X/Twitter, Reddit, Telegram, Snapchat, Twitch, Threads, LinkedIn, Pinterest, Vimeo, Kick, SoundCloud, Bilibili, etc.).

## Token-Saving Rules (Always Follow)
1. Always call `social_tool.py` with `--compact` (default) — **never** dump raw unformatted JSON unless the user explicitly asks for `--full`.
2. For video inspection, run `video_vision.py --frames 6` and open **only `storyboard.jpg`** first (1 single image instead of 6–24 separate image calls). Only inspect an individual frame inside `frames/` if a detail is unreadable in the grid.
3. Keep replies crisp, structured, and free of filler.

## Mode 1 — Local Agent / Terminal Environment (Claude Code, Gemini CLI, Codex, Cursor, Windsurf, Termux)
1. **Metadata & Profile (compact JSON)**:
   ```bash
   python3 scripts/social_tool.py --url "<URL>" --compact
   ```
2. **Full Video Vision (single `storyboard.jpg` + Whisper transcript)**:
   ```bash
   python3 scripts/video_vision.py --url "<URL>" --frames 6 --out ./social_analysis
   ```
3. Open `./social_analysis/storyboard.jpg` and read `transcript.text` from `analysis.json`, then summarize:
   - What happens visually across the video
   - Spoken words / transcript summary
   - Platform, title/caption, creator/channel, and key stats

## Mode 2 — Cloud / No-Terminal Fallback (Gemini App / ChatGPT Web)
If shell execution or `yt-dlp` is blocked in your environment:
1. Use built-in web search / browsing tools to search for the URL, creator handle, title, and public discussions.
2. Clearly separate verified web findings from parts requiring local execution (`social_tool.py` + `video_vision.py`). Never invent stats or unseen frames.
