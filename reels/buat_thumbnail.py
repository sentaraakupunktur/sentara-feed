#!/usr/bin/env python3
"""Thumbnail kasus Sentara bertema feed Instagram (hijau teal, judul putih+emas, tab logo putih).
Pakai: python3 reels/buat_thumbnail.py <frame.jpg> <out.jpg> "BARIS 1" ["BARIS 2"]
frame.jpg = 1 frame adegan keluhan 1080x1920 (ffmpeg -ss 0.8..3 -i video.mp4 -frames:v 1 frame.jpg).
Hasil: <out>.jpg dan <out>_tiktok_fb.jpg (isi sama). Semua elemen penting ada di zona aman y 240..1680
(grid profil TikTok/Facebook/Instagram memotong 9:16 jadi 3:4). Logo: aset/logo-sentara-bulat.png."""
import sys, os
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
FS = '/usr/share/fonts/truetype/google-fonts/Poppins-SemiBold.ttf'
if not os.path.exists(FS): FS = F
TEAL = (18, 75, 69); TEAL2 = (29, 107, 99); MINT = (243, 248, 247); EMAS = (242, 196, 107)
frame, out, baris = sys.argv[1], sys.argv[2], sys.argv[3:]
logo = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'aset', 'logo-sentara-bulat.png')
W, H = 1080, 1920
im = Image.new('RGB', (W, H), TEAL); d = ImageDraw.Draw(im)
for y in range(H):  # gradasi halus
    k = y / H; d.line([0, y, W, y], fill=tuple(int(TEAL[i] + (TEAL2[i] - TEAL[i]) * k * .6) for i in range(3)))
# tab logo putih
d.rounded_rectangle([460, 235, 620, 395], 36, fill=(255, 255, 255))
lg = Image.open(logo).convert('RGBA').resize((112, 112)); im.paste(lg, (484, 259), lg)
# judul
n = len(baris); sz = 150 if n > 1 else 200
for s in range(sz, 60, -4):
    f = ImageFont.truetype(F, s)
    if max(d.textlength(b, font=f) for b in baris) <= 940: break
lh = s * 1.12; top = 410 + (350 - lh * n) / 2 - s * 0.1
for i, b in enumerate(baris):
    w = d.textlength(b, font=f); col = EMAS if (n > 1 and i > 0) else (255, 255, 255)
    d.text(((W - w) / 2, top + i * lh), b, font=f, fill=col)
# kartu adegan
src = Image.open(frame).convert('RGB').crop((0, 500, 1080, 1340)).resize((960, 747))
m = Image.new('L', src.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, src.size[0], src.size[1]], 44, fill=255)
d.rounded_rectangle([50, 774, 1030, 1533], 50, fill=(255, 255, 255))
im.paste(src, (60, 780), m)
# footer pill
t = "085292566690  ·  @sentara_akupunktur"; f2 = ImageFont.truetype(FS, 34); w = d.textlength(t, font=f2)
d.rounded_rectangle([(W - w) / 2 - 30, 1570, (W + w) / 2 + 30, 1642], 36, fill=MINT)
d.text(((W - w) / 2, 1582), t, font=f2, fill=TEAL)
im.save(out, quality=92); im.save(out.replace('.jpg', '_tiktok_fb.jpg'), quality=92)
