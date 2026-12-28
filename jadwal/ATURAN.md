# Aturan konten mingguan Sentara (mulai 29 Des 2026)

Keputusan user (28 Des 2026): konten jangan monoton; jadwal disusun per minggu (Senin–Minggu pagi); topik tidak boleh dobel dengan yang sudah tayang; Minggu malam evaluasi. Tidak ada lagi teaser "video berikutnya".
Jadwal: `jadwal/mingguan.json`. Tampilan untuk user: halaman "Kalender konten Sentara".

## Untuk semua video
- Penonton awam: tanpa nama/kode/letak titik akupunktur, tanpa mengajarkan menusuk jarum sendiri. Klaim hati-hati ("bisa membantu", "bisa jadi pendamping").
- Tanpa teaser video berikutnya di suara, layar, caption, maupun deskripsi.
- Detik 0–2: kejadian atau pertanyaan aneh, sudah bergerak sejak frame pertama. Satu ide per video. Tanpa jeda hening > 0,4 dtk; setiap 2–3 detik ada perubahan visual.
- Penutup: ajakan komentar yang mudah dijawab, lalu logo asli (`aset/logo-sentara-bulat.png`) + "terapis datang ke rumah Anda" 2–3 detik.
- Jangan selalu memakai tokoh hoodie ungu meringis; ganti tokoh, tempat, dan warna latar antar hari.
- Subtitle per kata, teks jauh dari 180 px atas, 300 px bawah, 150 px kanan. Fakta wajib dicek ke sumber medis tepercaya.

## Format (nilai `format`)
| format | durasi | alur |
|---|---|---|
| `penasaran` | 25–35 dtk, ±55–70 kata | pertanyaan aneh → bikin makin penasaran → masuk ke dalam tubuh, jawabannya → catatan jujur → ajakan komentar. Contoh: reels/2026-12-31-ditusuk-jarum-nggak-berdarah |
| `mitos` | 25–35 dtk | kejadian sehari-hari yang "membeku" → cap MITOS → kenapa keliru (di dalam tubuh) → cap FAKTA → apa yang sebaiknya dilakukan / kapan ke dokter → ajakan komentar |
| `organ` | 25–40 dtk | organ/benda jadi tokoh 3D bermata yang curhat dan bercanda → apa yang ia rasakan → satu kebiasaan yang ia minta → ajakan komentar. Visual 3D dari kode (three.js, gaya clay-3d/tubuh-anime di skill motion-format), tokoh tiap video berbeda. Tanpa video/gambar berbayar |
| `cerita` | 30–40 dtk | adegan pintu diketuk → tokoh fiksi dengan masalah sehari-hari → apa yang dilakukan terapis → akhir hangat tanpa janji sembuh. Selalu beri tulisan kecil "ilustrasi", bukan testimoni |
| `kasus` | 44–52 dtk | pola cepat lama (lihat reels/2026-12-28-nyeri-rahang-tmj/naskah.md): keluhan → di dalam tubuh sebelum detik 6 → gejala → pemicu → mitos/fakta → dua saran aman → kapan ke dokter → peran terapis → penutup homecare. TANPA adegan "video berikutnya". Maksimal 1–2 kali seminggu |

## Carousel Instagram (nilai `jenis`)
- `kasus`: template Kasus #NN seperti biasa (hook, penyebab, cara akupunktur membantu, saran). Hanya jenis ini yang memakai nomor kasus.
- `mitos`: 4 slide: hook → 2 slide mitos vs fakta → ringkasan + WA.
- `checklist`: 4 slide: hook → 2 slide isi (2–3 poin per slide) → ringkasan yang enak disimpan + kapan ke dokter + WA.
- `mitos` dan `checklist` memakai warna, font, logo, dan footer template yang sama; label "MITOS VS FAKTA" / "CHECKLIST" menggantikan "KASUS #NN"; tanpa titik akupunktur.

## Menyusun minggu baru (Minggu malam)
- 7 video, 3 Reels (video yang sama; bawaan Selasa, Kamis, Sabtu), 3 carousel (Senin, Rabu, Jumat).
- Format yang sama tidak berturut-turut; format yang paling lama ditonton boleh dapat jatah dua kali lipat. Data satu minggu masih sedikit: tulis sebagai dugaan.
- CEK DOBEL: bandingkan setiap topik dengan semua `post.json` di reels/ dan feed/, minggu-minggu sebelumnya di mingguan.json, dan post TikTok/Instagram di Buffer. Topik yang jawabannya sama dianggap dobel walau judulnya beda. Cocokkan juga antara video, feed, dan Threads di minggu yang sama.
