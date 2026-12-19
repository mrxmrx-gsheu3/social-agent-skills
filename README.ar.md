<div align="center" dir="rtl">

<img src="./assets/banner.jpg" alt="social-agent-skills banner" width="100%" />

# social-agent-skills

**مهارة ذكاء اصطناعي واحدة تجمع أكثر من 17 منصة تواصل اجتماعي في العالم — موفّرة للتوكنات (~70–85%) وتعمل مع Claude Code وGemini وCursor وCodex وTermux.**

[English](./README.md) · [العربية](./README.ar.md)

[![GitHub Stars](https://img.shields.io/github/stars/mrxmrx-gsheu3/social-agent-skills?style=for-the-badge&color=25F4EE&labelColor=09090B)](https://github.com/mrxmrx-gsheu3/social-agent-skills/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/mrxmrx-gsheu3/social-agent-skills?style=for-the-badge&color=E1306C&labelColor=09090B)](https://github.com/mrxmrx-gsheu3/social-agent-skills/network/members)
[![License: MIT](https://img.shields.io/badge/License-MIT-white?style=for-the-badge&labelColor=09090B)](./LICENSE)
[![Token Saver](https://img.shields.io/badge/Token_Saver-~70--85%25-22C55E?style=for-the-badge&labelColor=09090B)](#توفير-التوكنات)
[![Platforms](https://img.shields.io/badge/Platforms-17%2B-FF0033?style=for-the-badge&labelColor=09090B)](#المنصات-المدعومة)

</div>

---

<div dir="rtl">

## المنصات المدعومة

جميع المنصات تعمل **مباشرة ومجاناً** داخل هذه المهارة عبر [`scripts/social_tool.py`](./scripts/social_tool.py)، مع مستودعات مستقلة لأشهر 4 منصات:

| المنصة | الفيديو والرؤية | المحرك / المستودع |
| --- | :---: | --- |
| **TikTok** | ✅ | [`tiktok-agent-skill`](https://github.com/mrxmrx-gsheu3/tiktok-agent-skill) |
| **YouTube** | ✅ | [`youtube-agent-skill`](https://github.com/mrxmrx-gsheu3/youtube-agent-skill) |
| **Instagram** | ✅ | [`instagram-agent-skill`](https://github.com/mrxmrx-gsheu3/instagram-agent-skill) |
| **Facebook** | ✅ | [`facebook-agent-skill`](https://github.com/mrxmrx-gsheu3/facebook-agent-skill) |
| **X (Twitter)** | ✅ | [`مدمج · social_tool.py`](./scripts/social_tool.py) |
| **Reddit** | ✅ | [`مدمج · social_tool.py`](./scripts/social_tool.py) |
| **Telegram** | OpenGraph | [`مدمج · social_tool.py`](./scripts/social_tool.py) |
| **Snapchat** | ✅ | [`مدمج · social_tool.py`](./scripts/social_tool.py) |
| **Twitch** | ✅ | [`مدمج · social_tool.py`](./scripts/social_tool.py) |
| **Kick** | ✅ | [`مدمج · social_tool.py`](./scripts/social_tool.py) |
| **Threads** | OpenGraph | [`مدمج · social_tool.py`](./scripts/social_tool.py) |
| **LinkedIn** | OpenGraph | [`مدمج · social_tool.py`](./scripts/social_tool.py) |
| **Pinterest** | ✅ / OpenGraph | [`مدمج · social_tool.py`](./scripts/social_tool.py) |
| **Vimeo** | ✅ | [`مدمج · social_tool.py`](./scripts/social_tool.py) |
| **Dailymotion** | ✅ | [`مدمج · social_tool.py`](./scripts/social_tool.py) |
| **Bilibili** | ✅ | [`مدمج · social_tool.py`](./scripts/social_tool.py) |
| **SoundCloud** | ✅ صوت | [`مدمج · social_tool.py`](./scripts/social_tool.py) |
| **أي رابط ويب عام** | OpenGraph | [`مدمج · social_tool.py`](./scripts/social_tool.py) |

## توفير التوكنات

- وضع **`--compact`** مفعّل تلقائياً لتقليص حجم JSON بنسبة **70–85%**.
- دمج **6 لقطات** من الفيديو داخل **صورة واحدة (`storyboard.jpg`)** عشان يشوفها الذكاء الاصطناعي بدون حرق التوكنات.

</div>

---

<p align="center">
  <img src="./assets/architecture.jpg" alt="architecture" width="100%" />
</p>

<p align="center">
  <img src="./assets/preview.jpg" alt="preview" width="100%" />
</p>

---

<div dir="rtl">

## التثبيت بضغطة واحدة (اضغط زر النسخ أعلى كل مربع)

### تثبيت عالمي عبر Skills CLI
</div>

```bash
npx skills add mrxmrx-gsheu3/social-agent-skills
```

<div dir="rtl">

### تثبيت لجميع الأدوات دفعة واحدة
</div>

```bash
git clone https://github.com/mrxmrx-gsheu3/social-agent-skills.git && cd social-agent-skills && bash install.sh --all
```

<div dir="rtl">

### Claude Code
</div>

```bash
git clone https://github.com/mrxmrx-gsheu3/social-agent-skills.git ~/.claude/skills/social-agent-skills && pip install -r ~/.claude/skills/social-agent-skills/requirements.txt
```

<div dir="rtl">

### Gemini CLI
</div>

```bash
git clone https://github.com/mrxmrx-gsheu3/social-agent-skills.git ~/.gemini/skills/social-agent-skills && pip install -r ~/.gemini/skills/social-agent-skills/requirements.txt
```

<div dir="rtl">

### Termux (أندرويد — الأسهل)
</div>

```bash
pkg update -y && pkg install -y python git ffmpeg && git clone https://github.com/mrxmrx-gsheu3/social-agent-skills.git && cd social-agent-skills && bash termux_run.sh
```

<div dir="rtl">

### تطبيقات السحابة (تطبيق Gemini / ChatGPT ويب)
انسخ محتوى `CHAT_PROMPT.txt` أو ارفع ملف `SKILL.md` مباشرة داخل المهارات/المحادثة — وفي حال ما قدر المساعد يشغّل الكود محلياً، يفعّل تلقائياً وضع البحث في جوجل/الويب.

لا تنسَ دعم المستودع بـ **نجمة ⭐** على GitHub!
</div>
