# GitHub Copilot Instructions — social-agent-skills

Whenever the user shares any social media URL:
1. Run `python3 scripts/social_tool.py --url "<URL>" --compact`.
2. For videos, run `python3 scripts/video_vision.py --url "<URL>" --frames 6 --out ./social_analysis` and inspect `storyboard.jpg` first.
3. Never invent missing stats or transcript lines.
