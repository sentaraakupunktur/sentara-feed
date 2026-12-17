#!/usr/bin/env python3
"""Thumbnail kasus Sentara (1080x1920).
Pakai: python3 reels/buat_thumbnail.py <frame.jpg> <out.jpg> "BARIS 1" ["BARIS 2"]
frame.jpg = 1 frame adegan keluhan (ffmpeg -ss 0.8..3 -i video.mp4 -frames:v 1 frame.jpg), 1080x1920.
Menghasilkan DUA file: <out>.jpg (YouTube) dan <out>_tiktok_fb.jpg (zona aman grid 3:4 TikTok/Facebook:
judul dan logo di tengah, bagian atas/bawah dikosongkan karena terpotong).
Hasil: panel krem + nama kasus besar di atas, adegan di tengah, logo + 'Akupunktur Homecare' di bawah.
Logo: aset/logo-sentara-bulat.png (relatif repo)."""
import sys, os
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
DK = (43, 31, 48); KREM = (255, 243, 214)
frame, out, baris = sys.argv[1], sys.argv[2], sys.argv[3:]
logo = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'aset', 'logo-sentara-bulat.png')
im = Image.open(frame).convert('RGB'); W, H = im.size; d = ImageDraw.Draw(im)
d.rectangle([0, 0, W, 540], fill=KREM); d.rectangle([0, 534, W, 548], fill=DK)
d.rectangle([0, 1380, W, H], fill=KREM); d.rectangle([0, 1374, W, 1388], fill=DK)
n = len(baris); sz = 240 if n == 1 else 200
for s in range(sz, 60, -4):
    f = ImageFont.truetype(F, s)
    if max(d.textlength(b, font=f) for b in baris) <= 940: break
lh = s * 1.15; y0 = (534 - lh * n) / 2 - s * 0.12
for i, b in enumerate(baris):
    w = d.textlength(b, font=f)
    col = (255, 196, 0) if (n > 1 and i > 0) else (255, 255, 255)
    d.text(((W - w) / 2, y0 + i * lh), b, font=f, fill=col, stroke_width=10, stroke_fill=DK)
lg = Image.open(logo).convert('RGBA').resize((220, 220)); im.paste(lg, ((W - 220) // 2, 1420), lg)
for t, y, z, c in [("Sentara Akupunktur", 1665, 68, DK), ("Akupunktur Homecare", 1760, 48, (120, 75, 30))]:
    f2 = ImageFont.truetype(F, z); w = d.textlength(t, font=f2); d.text(((W - w) / 2, y), t, font=f2, fill=c)
im.save(out, quality=92)

# --- versi TikTok/Facebook: semua elemen penting di zona aman y 240..1680 ---
src = Image.open(frame).convert('RGB')
cv = Image.new('RGB', (W, H), KREM); d2 = ImageDraw.Draw(cv)
cv.paste(src.crop((0, 500, W, 1340)), (0, 690))
d2.rectangle([0, 684, W, 698], fill=DK); d2.rectangle([0, 1522, W, 1536], fill=DK)
for s2 in range(sz, 60, -4):
    f = ImageFont.truetype(F, s2)
    if max(d2.textlength(b, font=f) for b in baris) <= 940: break
lh = s2 * 1.15; y0 = 250 + (420 - lh * n) / 2 - s2 * 0.12
for i, b in enumerate(baris):
    w = d2.textlength(b, font=f)
    col = (255, 196, 0) if (n > 1 and i > 0) else (255, 255, 255)
    d2.text(((W - w) / 2, y0 + i * lh), b, font=f, fill=col, stroke_width=10, stroke_fill=DK)
lg2 = Image.open(logo).convert('RGBA').resize((120, 120)); cv.paste(lg2, (250, 1550), lg2)
f3 = ImageFont.truetype(F, 52); d2.text((395, 1572), "Sentara Akupunktur", font=f3, fill=DK)
cv.save(out.replace('.jpg', '_tiktok_fb.jpg'), quality=92)
