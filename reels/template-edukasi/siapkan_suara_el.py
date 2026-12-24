#!/usr/bin/env python3
"""Siapkan suara dari hasil ElevenLabs (tanpa whisper).
Pakai: python3 siapkan_suara_el.py <hasil_status.json> <proyek>
hasil_status.json = hasil creative_get_flow_run_status yang disimpan ke file (_save_result_to_file: true),
berisi media[0].url dan media[0].words (waktu tiap kata).
Hasil di <proyek>: assets/audio/vo.m4a, kata.js (subtitle per kata), amplop.js (gerak mulut), lalu
mencetak durasi dan daftar kata@detik untuk mengisi AD dan waktu muncul di scene.html."""
import json, subprocess, sys, os, urllib.request
import numpy as np
js, proyek = sys.argv[1], sys.argv[2]
d = json.load(open(js)); m = d['media'][0]
os.makedirs(os.path.join(proyek, 'assets', 'audio'), exist_ok=True)
mp3 = os.path.join(proyek, 'vo.mp3')
subprocess.run(['curl', '-sS', '-o', mp3, m['url']], check=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', mp3, '-c:a', 'aac', '-b:a', '192k', os.path.join(proyek, 'assets', 'audio', 'vo.m4a')], check=True)
K = [{'w': w['text'], 't0': w['start'], 't1': w['end']} for w in m['words'] if w.get('type') == 'word']
open(os.path.join(proyek, 'kata.js'), 'w').write('window.KATA=' + json.dumps(K, ensure_ascii=False) + ';')
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp3, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout
aud = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
df = np.diff(aud, prepend=0); hop = 16000 // 30; n = len(df) // hop
rms = np.array([np.sqrt(np.mean(df[k * hop:(k + 1) * hop] ** 2)) for k in range(n)])
v = np.clip(rms / (np.percentile(rms, 95) + 1e-9), 0, 1.2); v = np.where(v < .08, 0, v)
for k in range(1, len(v)): v[k] = max(v[k], v[k - 1] * .55)
open(os.path.join(proyek, 'amplop.js'), 'w').write('window.AMP=' + json.dumps([round(float(z), 2) for z in v]) + ';')
os.remove(mp3)
print(f'durasi {len(aud) / 16000:.2f} dtk · {len(K)} kata')
print(' '.join(f"{k['w']}@{k['t0']}" for k in K))
