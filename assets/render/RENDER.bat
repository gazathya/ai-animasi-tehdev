@echo off
cd /d "%~dp0"
echo === Render Episode {{EP}} - Teh Developer ===
where node >nul 2>nul || (echo Node.js belum terpasang. Pasang dari nodejs.org lalu jalankan lagi. & pause & exit /b 1)
where ffmpeg >nul 2>nul || (echo ffmpeg belum terpasang. Pasang dari ffmpeg.org lalu jalankan lagi. & pause & exit /b 1)
if not exist node_modules\playwright (
  echo Menyiapkan Playwright, sekali saja. Tunggu beberapa menit...
  call npm install playwright || (pause & exit /b 1)
  call npx playwright install chromium || (pause & exit /b 1)
)
node render.mjs %* --html episode{{EP}}.html --audio voiceover.mp3 --out episode{{EP}}.mp4
if errorlevel 1 (echo Ada error. Salin teks error di atas dan kirim ke Claude. & pause & exit /b 1)
echo.
echo Selesai! Hasilnya: episode{{EP}}.mp4 di folder ini.
pause
