# Template video Sentara — pola edukasi awam (mulai 25 Des 2026)

Contoh jadi: `contoh-nyeri-tumit.mp4` (60,6 dtk) dan `contoh-thumbnail-d1.jpg`. Kode adegannya ada di `scene-contoh-nyeri-tumit.html`, sudah lengkap dan siap dirakit dengan mesin motion-format (`mf.py`).

## Pola 13 adegan (±60 dtk, naskah ±130–136 kata, TANPA nama/letak titik akupunktur)
| # | tag | isi |
|---|---|---|
| 1 | KELUHAN | ruang tamu hangat (`ruangTamu`), pasien duduk di sofa (`pasienDuduk`), bagian tubuh sakit menyala + zigzag, chip nama kasus. VO: hook. |
| 2 | KENALI GEJALANYA | bel "TING TONG!" (sfx bel), pintu terbuka, terapis masuk membawa tas medis (`terapisBawa`), chip 2 ciri khas. VO: 2–3 ciri gejala. |
| 3 | DI DALAM … | kamera zoom ke bagian tubuh, kilat putih (sfx whoosh). VO: "Yuk, lihat ke dalam …" |
| 4 | DI DALAM … | latar biru gelap ala anime (`latarDalam`), bagian tubuh tembus pandang: tulang putih bercahaya, jaringan bermasalah menyala merah berdenyut (contoh `kakiDalam`; buat fungsi baru untuk bagian tubuh lain dengan pola yang sama). Chip istilah + chip masalah. VO: penjelasan sederhana. |
| 5 | PEMICU | pasien berdiri, 3–4 chip pemicu sehari-hari muncul sesuai kata. |
| 6 | MITOS VS FAKTA | cap merah "MITOS" + chip salah kaprah → cap hijau "FAKTA" + chip fakta (sfx ting). Wajib dari sumber medis. |
| 7–8 | COBA DI RUMAH | dua gerakan/saran aman, pasien memperagakan, chip bernomor + dosis, chip "JANGAN DIPAKSA" di adegan kedua. |
| 9 | KEBIASAAN KECIL | dua ikon ✓/✗ (mis. alas kaki empuk ✓, sandal jepit ✗). |
| 10 | KAPAN KE DOKTER | terapis besar, dua balon tanda bahaya, chip "PERIKSA KE DOKTER". |
| 11 | PERAN TERAPIS | ruang tamu, terapis menunjuk bagian sakit, chip "AKUPUNKTUR – bisa jadi pendamping", chip "dinilai & ditangani terapis terlatih", pasien lega. |
| 12 | VIDEO BERIKUTNYA | tanda tanya besar + ilustrasi topik besok + chip nama topik. |
| 13 | BUTUH TERAPI DI RUMAH? | logo asli besar, Sentara Akupunktur, HOMECARE, "terapis datang ke rumah Anda", chip WA 0852-9256-6690 (tidak disuarakan), rumah, terapis melambai. |

## Langkah cepat
```
M=<folder skill motion-format>; T=reels/template-edukasi
python3 $M/scripts/mf.py baru <proyek> --dasar 2d --rasio 9:16
cp $T/scene-contoh-nyeri-tumit.html <proyek>/scene.html
mkdir -p <proyek>/assets/audio && cp $T/assets/audio/*.wav <proyek>/assets/audio/ && cp aset/logo-sentara-bulat.png <proyek>/assets/logo.png
python3 $T/buat_musik.py <proyek>/assets/audio/musik.wav 66
# suara ElevenLabs: simpan hasil creative_get_flow_run_status ke file (_save_result_to_file: true), lalu
python3 $T/siapkan_suara_el.py <file_hasil.json> <proyek>      # vo.m4a, kata.js, amplop.js + daftar kata@detik
```
Lalu di `scene.html` ubah bagian `/* ===== Pola edukasi awam ... */`: `AD` (batas detik tiap adegan dari waktu kata), semua detik `pop(t, …)`, teks chip, fungsi bagian tubuh "dalam", `SCENE.dur`, `sub.kunci`, dan waktu `audio.sfx` (bel di awal adegan 2, whoosh saat zoom, ting saat jaringan menyala & saat FAKTA). Fungsi pustaka (terapis, pasien, ruangTamu, pasienDuduk, terapisBawa, kakiSamping, peregangBetis, kakiDalam, latarDalam, chip, balon, dll.) ada di bagian atas file yang sama.

## Thumbnail D1
`python3 reels/buat_thumbnail_d1.py <frame_dalam.jpg> <frame_wajah.jpg> reels/<folder>/thumbnail.jpg "KELUHAN" "HOOK?"` (lihat docstring). frame_dalam = frame adegan 4 saat jaringan menyala; frame_wajah = frame adegan 2 sebelum chip ke-2 muncul (wajah tidak tertutup).
