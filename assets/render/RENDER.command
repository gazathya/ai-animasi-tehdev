#!/bin/bash
cd "$(dirname "$0")"
echo "=== Render Episode {{EP}} - Teh Developer ==="
command -v node >/dev/null || { echo "Node.js belum terpasang. Pasang dari nodejs.org lalu jalankan lagi."; read -p "Tekan Enter..."; exit 1; }
command -v ffmpeg >/dev/null || { echo "ffmpeg belum terpasang. Pasang dari ffmpeg.org lalu jalankan lagi."; read -p "Tekan Enter..."; exit 1; }
if [ ! -d node_modules/playwright ]; then
  echo "Menyiapkan Playwright, sekali saja. Tunggu beberapa menit..."
  npm install playwright && npx playwright install chromium || { read -p "Gagal. Tekan Enter..."; exit 1; }
fi
node render.mjs "$@" --html episode{{EP}}.html --audio voiceover.mp3 --out episode{{EP}}.mp4 || { echo "Ada error. Salin teks error di atas dan kirim ke Claude."; read -p "Tekan Enter..."; exit 1; }
echo
echo "Selesai! Hasilnya: episode{{EP}}.mp4 di folder ini."
read -p "Tekan Enter untuk menutup..."
