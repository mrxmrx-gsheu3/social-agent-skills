<div align="center">

<img src="./assets/banner.jpg" alt="social-agent-skills banner" width="100%" />

# social-agent-skills

**One universal, token-optimized AI agent skill for ALL major social media platforms — built for Claude Code, Gemini, Cursor, Codex, Windsurf, Copilot & Termux.**

[English](./README.md) · [العربية](./README.ar.md)

[![GitHub Stars](https://img.shields.io/github/stars/mrxmrx-gsheu3/social-agent-skills?style=for-the-badge&color=25F4EE&labelColor=09090B)](https://github.com/mrxmrx-gsheu3/social-agent-skills/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/mrxmrx-gsheu3/social-agent-skills?style=for-the-badge&color=E1306C&labelColor=09090B)](https://github.com/mrxmrx-gsheu3/social-agent-skills/network/members)
[![License: MIT](https://img.shields.io/badge/License-MIT-white?style=for-the-badge&labelColor=09090B)](./LICENSE)
[![Token Saver](https://img.shields.io/badge/Token_Saver-~70--85%25-22C55E?style=for-the-badge&labelColor=09090B)](#-token-optimization)
[![Platforms](https://img.shields.io/badge/Platforms-17%2B-FF0033?style=for-the-badge&labelColor=09090B)](#-supported-platforms)

<br/>

![Claude Code](https://img.shields.io/badge/Claude_Code-D97757?style=flat-square&logo=anthropic&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini_CLI-4285F4?style=flat-square&logo=googlegemini&logoColor=white)
![Cursor](https://img.shields.io/badge/Cursor-000000?style=flat-square&logo=cursor&logoColor=white)
![Codex](https://img.shields.io/badge/OpenAI_Codex-10A37F?style=flat-square&logo=openai&logoColor=white)
![Windsurf](https://img.shields.io/badge/Windsurf-09B6A2?style=flat-square)
![GitHub Copilot](https://img.shields.io/badge/GitHub_Copilot-181717?style=flat-square&logo=githubcopilot&logoColor=white)
![Termux](https://img.shields.io/badge/Termux_Android-000000?style=flat-square&logo=android&logoColor=3DDC84)

</div>

---

## Supported Platforms (17+ Built-In + Any Public Web Link)

Every platform below works **out of the box** inside this single skill via [`scripts/social_tool.py`](./scripts/social_tool.py) and [`scripts/video_vision.py`](./scripts/video_vision.py). Four flagship platforms also include dedicated standalone repositories.

| Platform | Short Links / Modes | Video & Vision | Engine / Companion Repo |
| --- | --- | :---: | --- |
| **TikTok** | `vt.tiktok.com`, `vm.tiktok.com`, `/video/`, `/photo/` | ✅ | [`tiktok-agent-skill`](https://github.com/mrxmrx-gsheu3/tiktok-agent-skill) |
| **YouTube** | `youtu.be`, Shorts, Live, Chapters & Transcripts | ✅ | [`youtube-agent-skill`](https://github.com/mrxmrx-gsheu3/youtube-agent-skill) |
| **Instagram** | Reels, `/p/`, `/tv/`, public profiles | ✅ | [`instagram-agent-skill`](https://github.com/mrxmrx-gsheu3/instagram-agent-skill) |
| **Facebook** | Reels, `fb.watch`, Watch, public pages | ✅ | [`facebook-agent-skill`](https://github.com/mrxmrx-gsheu3/facebook-agent-skill) |
| **X (Twitter)** | Tweets, videos, `t.co` | ✅ | [`Built-in · social_tool.py`](./scripts/social_tool.py) |
| **Reddit** | Posts, videos, `redd.it` | ✅ | [`Built-in · social_tool.py`](./scripts/social_tool.py) |
| **Telegram** | Public channels & posts (`t.me`) | OpenGraph | [`Built-in · social_tool.py`](./scripts/social_tool.py) |
| **Snapchat** | Spotlight & public stories | ✅ | [`Built-in · social_tool.py`](./scripts/social_tool.py) |
| **Twitch** | Clips & public VODs | ✅ | [`Built-in · social_tool.py`](./scripts/social_tool.py) |
| **Kick** | Clips & public streams | ✅ | [`Built-in · social_tool.py`](./scripts/social_tool.py) |
| **Threads** | Public posts & profiles | OpenGraph | [`Built-in · social_tool.py`](./scripts/social_tool.py) |
| **LinkedIn** | Public posts & profiles | OpenGraph | [`Built-in · social_tool.py`](./scripts/social_tool.py) |
| **Pinterest** | Public pins & boards | ✅ / OpenGraph | [`Built-in · social_tool.py`](./scripts/social_tool.py) |
| **Vimeo** | Public videos & channels | ✅ | [`Built-in · social_tool.py`](./scripts/social_tool.py) |
| **Dailymotion** | Public videos | ✅ | [`Built-in · social_tool.py`](./scripts/social_tool.py) |
| **Bilibili** | Public videos | ✅ | [`Built-in · social_tool.py`](./scripts/social_tool.py) |
| **SoundCloud** | Public tracks & playlists | ✅ Audio | [`Built-in · social_tool.py`](./scripts/social_tool.py) |
| **Any Public URL** | Universal OpenGraph fallback | Metadata | [`OpenGraph · social_tool.py`](./scripts/social_tool.py) |

---

## Token Optimization

- **`--compact` by default**: strips nulls, zeroes, empty arrays, and oversized raw fields — cutting JSON tokens by roughly **70–85%**.
- **Single `storyboard.jpg` grid**: merges 6 evenly spaced keyframes into **1 single image**, so multimodal AI sees the full video without burning tokens on 12–24 separate image calls.
- **`--full` available anytime**: for developers building APIs or full archival reports.

---

## Architecture

<p align="center">
  <img src="./assets/architecture.jpg" alt="social-agent-skills architecture" width="100%" />
</p>

## Live Preview

<p align="center">
  <img src="./assets/preview.jpg" alt="social-agent-skills preview" width="100%" />
</p>

---

## Quick Install (Click Copy on Any Block)

### Universal — Skills CLI (`npx`)
```bash
npx skills add mrxmrx-gsheu3/social-agent-skills
```

### All AI Agents at Once (Linux / macOS / WSL)
```bash
git clone https://github.com/mrxmrx-gsheu3/social-agent-skills.git && cd social-agent-skills && bash install.sh --all
```

### Claude Code
```bash
git clone https://github.com/mrxmrx-gsheu3/social-agent-skills.git ~/.claude/skills/social-agent-skills && pip install -r ~/.claude/skills/social-agent-skills/requirements.txt
```

### Gemini CLI
```bash
git clone https://github.com/mrxmrx-gsheu3/social-agent-skills.git ~/.gemini/skills/social-agent-skills && pip install -r ~/.gemini/skills/social-agent-skills/requirements.txt
```

### OpenAI Codex CLI
```bash
git clone https://github.com/mrxmrx-gsheu3/social-agent-skills.git ~/.codex/skills/social-agent-skills && pip install -r ~/.codex/skills/social-agent-skills/requirements.txt
```

### Cursor
```bash
git clone https://github.com/mrxmrx-gsheu3/social-agent-skills.git /tmp/social-agent-skills && bash /tmp/social-agent-skills/install.sh --cursor
```

### Termux (Android)
```bash
pkg update -y && pkg install -y python git ffmpeg && git clone https://github.com/mrxmrx-gsheu3/social-agent-skills.git && cd social-agent-skills && bash termux_run.sh
```

---

## Direct CLI Usage

Analyze any link in compact token-saving JSON:
```bash
python3 scripts/social_tool.py --url "https://..." --compact
```

Detect platform only:
```bash
python3 scripts/social_tool.py --detect "https://youtu.be/dQw4w9WgXcQ"
```

Full video vision (1 single `storyboard.jpg` + Whisper transcript):
```bash
python3 scripts/video_vision.py --url "https://..." --frames 6 --out ./social_analysis
```

<div align="center">
  <sub>Made with ❤️ by <a href="https://github.com/mrxmrx-gsheu3">mrxmrx-gsheu3</a> · Licensed under MIT · Star ⭐ to support the project!</sub>
</div>
