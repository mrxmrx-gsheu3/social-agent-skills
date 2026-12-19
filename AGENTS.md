# AGENTS.md — social-agent-skills

Whenever the user sends a link from **any social media platform** (TikTok, YouTube, Instagram, Facebook, X/Twitter, Reddit, Telegram, Snapchat, Twitch, Threads, LinkedIn, Pinterest, Vimeo, Kick, SoundCloud, Bilibili, or any public URL):

1. **Local Mode**:
   - Run `python3 scripts/social_tool.py --url "<URL>" --compact` (saves ~70–85% tokens).
   - For videos, run `python3 scripts/video_vision.py --url "<URL>" --frames 6 --out ./social_analysis`.
   - Inspect **one** combined image (`storyboard.jpg`) first + `transcript.text` before opening individual frames.
2. **Cloud Fallback**: Use built-in web search/browsing to gather public details and honestly note what requires local execution.
