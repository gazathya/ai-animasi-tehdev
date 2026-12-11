# Riwayat revisi (jangan diulang)

## Ep4 revisi 1: "kaku, kayak nggak niat"
| Keluhan | Penyebab | Aturan |
|---|---|---|
| "Tiba-tiba websitenya mati" kaku | gelap mendadak, balon jatuh seperti batu | lampu berkedip dulu lalu meredup; warna langit berubah bertahap (`MOOD`); balon melambat, mengempis, turun melayang; reaksi karakter bertahap |
| "Ada orang hitam" | siluet tukang pos dibuat hitam pekat | jangan pakai siluet hitam; tokoh berjalan masuk, tint kebiruan lalu normal |
| "Pasti diretas hacker": dua perpindahan kamera terlalu cepat | potongan keras berjarak < 1 dtk | satu gerakan kamera mengalir; potong hanya saat pindah lokasi, pakai fade |
| Banyak yang kaku | karakter muncul diam di tempat | berjalan masuk, squash-stretch tiap ganti pose, napas, miring, bayangan lantai |
| Kamera kebanyakan dari depan | semua shot frontal | variasikan samping, tinggi, rendah, 3/4, orbit |
| Adegan terasa kosong | set minim | awan, bendera hias, pot bunga, reaksi tokoh pendamping |

Hasil: "udah bagus banget".

## Ep4 revisi 2
- Tepung di kalender terlihat seperti **bunga** (bola 3D menggumpal melingkar sebelum animasinya mulai). Pakai lapisan debu halus dari canvas yang memudar dan butiran kecil; partikel harus tersembunyi sebelum waktunya.
- CTA "logo saja" (sesuai rancangan) diminta diganti **gaya ep2/ep3**.

## Ep4 revisi 3
- User ingin **efek suara** sebelum acc. Sejak sekarang sertakan sejak draf pertama, suara narator tetap dominan.

## Catatan teknis
- Rancangan ep4 tertulis 50 dtk, MP3 asli 47,6 dtk: audio yang jadi patokan.
- Ep1: caption beda gaya, kamera pakai `lerp` per frame. Jangan ditiru.
- Template ep4: animasi subtitle dihitung dari `T` (bukan CSS) supaya muncul di hasil render.
- Teks canvas yang hanya digambar sekali (kalender) bisa memakai font cadangan kalau Inter belum termuat; gambar ulang setelah `document.fonts.ready` di episode baru.
- Belum ada musik latar. Hasil render MP4 ep4 belum dikonfirmasi user.
