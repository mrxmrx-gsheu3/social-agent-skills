#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=========================================="
echo "  social-agent-skills | Easy Termux Menu"
echo "  (15+ Platforms · Token-Optimized)"
echo "=========================================="

if ! command -v python3 >/dev/null 2>&1; then
  pkg install -y python 2>/dev/null || true
fi

if ! python3 -c "import requests" >/dev/null 2>&1; then
  python3 -m pip install -r "$DIR/requirements.txt"
fi

echo ""
echo "  [1] تحليل أي رابط من 15+ منصة (واجهة تفاعلية)"
echo "  [2] تحليل فيديو كامل + صورة storyboard.jpg + صوت"
echo "  [3] تحميل فيديو MP4"
echo "  [4] تحميل صوت MP3 فقط"
echo "  [0] خروج"
echo ""
read -rp "اختيارك: " CHOICE

case "$CHOICE" in
  1) python3 "$DIR/scripts/social_tool.py" ;;
  2)
    read -rp "الصق أي رابط فيديو: " URL
    python3 "$DIR/scripts/video_vision.py" --url "$URL" --frames 6 --out "$DIR/social_analysis"
    ;;
  3)
    read -rp "الصق أي رابط فيديو: " URL
    python3 "$DIR/scripts/social_tool.py" --url "$URL" --download-video
    ;;
  4)
    read -rp "الصق أي رابط فيديو: " URL
    python3 "$DIR/scripts/social_tool.py" --url "$URL" --download-audio
    ;;
  0) echo "مع السلامة!" ;;
  *) echo "[!] خيار غير صحيح." ;;
esac
