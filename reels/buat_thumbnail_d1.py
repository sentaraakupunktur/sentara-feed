#!/usr/bin/env python3
"""Thumbnail gaya D1 (pola edukasi): latar biru gelap, kartu adegan "di dalam tubuh" bergaris biru menyala,
lingkaran wajah pasien bergaris kuning, judul 2 baris (putih + sorot kuning), lencana merah, logo & WA.
Semua elemen penting di zona aman y 240..1680 (grid 3:4 TikTok/FB/IG).

Pakai:
  python3 reels/buat_thumbnail_d1.py <frame_dalam.jpg> <frame_wajah.jpg> <out.jpg> "BARIS 1" "BARIS 2" \
      [--lencana "INI PENYEBABNYA"] [--kotak x0,y0,x1,y1] [--wajah cx,cy,r]
  frame_dalam = 1 frame adegan "di dalam tubuh" saat bagian yang bermasalah menyala (ffmpeg -ss <detik> -i video.mp4 -frames:v 1 ...)
  frame_wajah = 1 frame adegan rumah yang wajah pasiennya meringis & tidak tertutup chip/teks
  --kotak = area frame_dalam yang dipotong ke kartu (bawaan 80,470,1000,1250: di antara chip atas & chip bawah)
  --wajah = pusat & jari-jari wajah di frame_wajah (bawaan 382,800,190: pasien duduk di sofa template)
  BARIS 1 = keluhan singkat (mis. "TUMIT SAKIT"), BARIS 2 = hook pertanyaan (mis. "TIAP PAGI?").
Hasil: <out>.jpg (YouTube) dan <out>_tiktok_fb.jpg (isi sama)."""
import sys, os, argparse
from PIL import Image, ImageDraw, ImageFont
ap = argparse.ArgumentParser()
ap.add_argument('dalam'); ap.add_argument('wajah'); ap.add_argument('out'); ap.add_argument('b1'); ap.add_argument('b2')
ap.add_argument('--lencana', default='INI PENYEBABNYA'); ap.add_argument('--kotak', default='80,470,1000,1250'); ap.add_argument('--wajah', dest='wj', default='382,800,190')
a = ap.parse_args()
FB = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
FS = '/usr/share/fonts/truetype/google-fonts/Poppins-SemiBold.ttf'
if not os.path.exists(FS): FS = FB
LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'aset', 'logo-sentara-bulat.png')
W, H = 1080, 1920; N1, N2 = (11, 30, 58), (4, 10, 24); KUNING = (255, 210, 63); INK = (43, 34, 51); MERAH = (240, 82, 90); BIRU = (95, 212, 255)
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
for y in range(H): k = y / H; d.line([0, y, W, y], fill=tuple(int(N1[i] + (N2[i] - N1[i]) * k) for i in range(3)))
d.rounded_rectangle([470, 250, 610, 390], 32, fill=(255, 255, 255)); lg = Image.open(LOGO).convert('RGBA').resize((100, 100)); im.paste(lg, (490, 270), lg)
def fit(s, maxw, start):
    for z in range(start, 40, -4):
        f = ImageFont.truetype(FB, z)
        if d.textlength(s, font=f) <= maxw: return f
    return f
f1 = fit(a.b1, 940, 128); w = d.textlength(a.b1, font=f1); d.text(((W - w) / 2, 420), a.b1, font=f1, fill=(255, 255, 255))
f2 = fit(a.b2, 900, 124); w = d.textlength(a.b2, font=f2); bb = f2.getbbox(a.b2); x0 = (W - w) / 2; y = 565
d.rounded_rectangle([x0 - 22, y + bb[1] - 13, x0 + w + 22, y + bb[3] + 13], 22, fill=KUNING); d.text((x0, y), a.b2, font=f2, fill=INK)
kx = [int(v) for v in a.kotak.split(',')]; c = Image.open(a.dalam).convert('RGB').crop(kx); cw = 960; c = c.resize((cw, int(c.height * cw / c.width)))
if c.height > 780: c = c.crop((0, (c.height - 780) // 2, cw, (c.height - 780) // 2 + 780))
ch = c.height; y0 = 770; m = Image.new('L', (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, cw, ch], 46, fill=255)
d.rounded_rectangle([50, y0 - 10, 50 + cw + 20, y0 + ch + 10], 54, fill=BIRU); im.paste(c, (60, y0), m)
cx, cy, r = [int(v) for v in a.wj.split(',')]; R = 175; px, py = 830, 910
f = Image.open(a.wajah).convert('RGB').crop((cx - r, cy - r, cx + r, cy + r)).resize((2 * R, 2 * R))
mk = Image.new('L', (2 * R, 2 * R), 0); ImageDraw.Draw(mk).ellipse([0, 0, 2 * R, 2 * R], fill=255)
d.ellipse([px - R - 14, py - R - 14, px + R + 14, py + R + 14], fill=INK); d.ellipse([px - R - 9, py - R - 9, px + R + 9, py + R + 9], fill=KUNING); im.paste(f, (px - R, py - R), mk)
fl = ImageFont.truetype(FB, 40); lw = int(d.textlength(a.lencana, font=fl)) + 60
b = Image.new('RGBA', (lw + 20, 110), (0, 0, 0, 0)); db = ImageDraw.Draw(b); db.rounded_rectangle([14, 14, lw + 14, 96], 26, fill=INK); db.rounded_rectangle([4, 4, lw + 4, 86], 26, fill=MERAH); db.text((34, 14), a.lencana, font=fl, fill=(255, 255, 255))
b = b.rotate(-6, expand=True, resample=Image.BICUBIC); bx = max(70, min(330 - b.width // 2, W - 70 - b.width)); im.paste(b, (bx, 1490 - b.height // 2), b)
t = "085292566690  ·  @sentara_akupunktur"; f3 = ImageFont.truetype(FS, 34); w = d.textlength(t, font=f3)
d.rounded_rectangle([(W - w) / 2 - 30, 1600, (W + w) / 2 + 30, 1672], 36, fill=(243, 248, 247)); d.text(((W - w) / 2, 1612), t, font=f3, fill=N1)
im.save(a.out, quality=92); im.save(a.out.replace('.jpg', '_tiktok_fb.jpg'), quality=92)
