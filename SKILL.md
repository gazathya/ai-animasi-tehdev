---
name: teh-developer-animasi
description: Membuat video animasi vertikal 9:16 untuk Teh Developer (latar 3D Three.js, karakter kartun 2D, subtitle, efek suara, kartu CTA) dari MP3 voice over, naskah, dan rancangan adegan, lalu ZIP render setelah user bilang acc. Pakai skill ini setiap kali user menyebut Teh Dev atau Teh Developer, minta episode atau animasi baru, mengirim MP3 beserta naskah/rancangan adegan, minta revisi animasinya, atau minta ZIP render.
---

# Animasi Teh Developer

Balas dalam bahasa Indonesia santai, singkat.

## Alur
1. Terima MP3, naskah, rancangan adegan. Kalau ada yang kurang, tanyakan.
2. Baca `references/gaya-visual.md` dan `references/riwayat-revisi.md`. Riwayat revisi berisi kesalahan yang sudah pernah dikeluhkan; jangan diulang.
3. Ambil timing dari audio, bukan dari durasi di rancangan:
   `ffmpeg -i vo.mp3 -af silencedetect=noise=-30dB:d=0.08 -f null -` (pakai juga `-35dB:d=0.22` untuk batas kalimat), lalu cocokkan jeda dengan kalimat naskah berdasarkan jumlah kata.
4. Salin `assets/engine/template-ep4.html`, ganti set, aktor (`stageAt`), kamera (`C`), `MOOD`, `CAP`, teks CTA, `TOTAL`, `END`, slider `max`, judul, dan meta. Angka `52.3` di tombol Putar/slider juga ikut diganti. Karakter ada di `assets/engine/mascot.js`.
5. Buat efek suara: tulis cues sesuai aksi (contoh `assets/engine/cues-ep4.json`), lalu `scripts/sfx.py`.
6. Rakit: `scripts/build.py template.html campuran.mp3 episodeN.html`.
7. Kirim sebagai **artefak**. Revisi di artefak yang sama. Bilang jujur kalau tampilan atau suara belum bisa kamu cek.
8. Tunggu user bilang **acc**. Baru jalankan `scripts/make_zip.py`. Perubahan setelah acc (misalnya suara) perlu acc lagi.
9. Setiap revisi baru, tambahkan ke riwayat revisi dan berikan skill versi terbaru kalau user minta.

## Aturan utama
- Latar 3D, karakter 2D. Vertikal 9:16.
- Maskot = topi dan kemeja putih berlogo daun (seperti ep1 dan ep3), **bukan yang botak**.
- Kalau adegan di rancangan kurang menarik, improve sendiri.
- Gerak tidak boleh kaku, kamera tidak boleh melulu dari depan.
- CTA penutup selalu gaya ep2/ep3, mulai setelah voice over selesai (sekitar 4,5 detik).
- Semua gerak dihitung dari waktu `T` supaya slider dan render sama.
- `render.mjs` butuh `window.__step`, `window.__duration`, `logo`, `icon`, dan mode `?render`.

## Contoh
`assets/contoh/episode1-4.html` (audionya dikosongkan supaya ringan). Ep4 paling baru dan jadi acuan gerak serta kamera; ep2/3 acuan CTA dan subtitle; ep1 hanya untuk set kamar malam.
Jangan baca file HTML utuh karena base64 boros token. Pakai:
`sed -E 's/base64,[A-Za-z0-9+\/=]{200,}/base64,X/g' episode4.html`
Kalau user mengirim contoh baru dan minta hemat, tidak perlu membaca HTML/MP3-nya.
