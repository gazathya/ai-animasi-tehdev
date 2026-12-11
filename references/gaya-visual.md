# Gaya visual Teh Developer

Dirangkum dari episode 1-3. Kalau bertentangan dengan riwayat-revisi.md, ikuti riwayat revisi.

## Format
- Vertikal 9:16 (1080×1920), satu file HTML mandiri.
- Background 3D (Three.js r128 dari cdnjs), karakter 2D (canvas).
- MP3 dan logo ditanam sebagai base64.
- Durasi: VO 55–60 dtk + CTA 3,8–4,6 dtk.
- Bahasa Indonesia santai.

## Karakter 2D
- Digambar di canvas 1024×1600 (koordinat 512×800), dipasang pada plane 1.4×2.1875, skala 1.25, y=1.375, selalu menghadap kamera.
- Gaya: kepala bulat besar, kaki dan lengan garis (stick), badan kotak membulat (radius 44), garis tepi tebal `#2b1d14`, pipi merona.
- Maskot: kulit `#f2c49b`, kemeja krem `#fbf6ea` dengan logo di kantong, topi krem berlidah hijau dengan ikon logo.
- Figuran: bos (botak, jam tangan), pemburu promo (kupluk kuning, kacamata, kemeja gelap), pelanggan (rambut cokelat, baju biru, tas selempang).
- Ekspresi: curious, happy, proud, shock, awe, panic, think, smirk, sly, squint, angry, blank, cry.
- Pose: idle, idle0, shrug, shake, up, point, pointL, chin, phonepoint, phonetap, typing, frantic, cheer, thumb, wave, cry, bill.
- Hidup: kedip tiap 2,5–4,5 dtk, ayun lengan, napas naik turun, lompat (`J`), geleng, efek properti (koin, bintang, tanda seru, keringat).
- Urutan lapisan: lengan atas, badan, kepala, aksesori, properti, lengan bawah dan tangan.

## Dunia 3D
- Primitif: box, cylinder, sphere, cone. Tekstur lantai dan papan dibuat dengan canvas.
- Ambient + directional (bayangan lembut) + point light, fog, background sewarna suasana.
- Set yang sudah ada: kamar kerja malam (ep1), kantor terang dan kamar (ep2), ruang digital neon dengan kubus melayang (ep3).
- Satu set per lokasi cerita (`Group`, ganti lewat `SETS`).
- **Layar hidup** di dalam dunia (laptop, papan grafik, layar QR) menjelaskan isi naskah.
- Poster logo di dinding (ep1, ep2).

## Penyutradaraan (data berbasis waktu)
| Data | Isi |
|---|---|
| `shots` | posisi dan titik pandang kamera |
| `C` | [waktu, shot awal, shot akhir, dolly, geser] |
| `M` | [waktu, ekspresi, pose, karakter] |
| `SETS` | pergantian lokasi |
| `XP`, `J`, `SHK` | posisi karakter, lompat, guncang kamera |
| `CAP` | subtitle |
| `END`, `TOTAL` | awal CTA, durasi total |

- Ganti ekspresi atau shot mengikuti kalimat VO, kira-kira tiap 2–5 dtk.
- Variasi: wide, medium, close-up karakter, close-up layar. Pindah halus dengan smoothstep.
- Momen kejutan: guncang kamera, lompat, asap, tanda silang.
- Pola cerita: hook (0–5 dtk), masalah atau tebakan, eskalasi, jawaban atau pelajaran, ajakan, kartu CTA.
- Ep3 menambah interaksi: pilihan A/B/C, hitung mundur 3-2-1, tantangan scan layar penuh.

## Subtitle
- Kuning `#ffe14a`, tebal 900, outline hitam, animasi pop.
- `left/right: 18%`, `bottom: 25%` (aman dari UI TikTok/Reels).
- Frasa pendek sesuai ucapan, kosong saat jeda.
- Ukuran memakai `--u` = 1% lebar stage.

## Kartu CTA penutup
- Latar `#fffaf1`, dua lingkaran lembut (`#e6f1df`, `#fdf0d4`), font Inter 600–800.
- Susunan: ikon + "TEH DEVELOPER" (top 30%), headline hijau `#1d6b2e` (42%), tombol hijau `#2e7d37` (58%), subteks (66,5%).
- Muncul bertahap, tombol memantul lalu berdenyut.
- Teks mengikuti topik (CHAT SEKARANG / FOLLOW SEKARANG).

## Kontrak preview dan render
- Preview: tombol Putar/Jeda, slider, penunjuk waktu. Waktu mengikuti `audio.currentTime`.
- `?render`: UI disembunyikan, stage penuh, tanpa audio, `preserveDrawingBuffer`.
- Skrip render memanggil `window.__step(1/fps)` per frame dan membaca `window.__duration`. Audio digabung belakangan.

