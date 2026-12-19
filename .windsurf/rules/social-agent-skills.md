# social-agent-skills (Windsurf Rule)

When the user shares ANY social media link:
1. Run `python3 scripts/social_tool.py --url "<URL>" --compact`.
2. For videos, run `python3 scripts/video_vision.py --url "<URL>" --frames 6 --out ./social_analysis` and inspect `storyboard.jpg` first.
3. Summarize concisely without dumping raw JSON.
