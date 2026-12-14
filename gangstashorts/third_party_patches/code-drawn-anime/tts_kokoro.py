"""Free offline voices with Kokoro (no API key), drop-in for tts_json.py: writes audio/<ep>/L01.wav ... at 24 kHz.
   <kit>/.venv/bin/python tools/tts_kokoro.py <ep_id> [--only=2,5]
   Voice per speaker: add "kokoro": "<voice>" (and optional "kspeed") to a voice in the episode JSON; otherwise
   known female Sarvam speakers get af_heart and everyone else am_michael."""
import json, os, sys, shutil, tempfile, pathlib
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro, EspeakConfig
import espeakng_loader

root = pathlib.Path(__file__).resolve().parent.parent
KIT = pathlib.Path(os.environ.get('KOKORO_KIT', '/home/user/claude-animation-skills/kit'))
ep = sys.argv[1]
args = dict(a[2:].split('=', 1) for a in sys.argv[2:] if a.startswith('--') and '=' in a)
only = {int(x) for x in args['only'].split(',')} if 'only' in args else None

data = espeakng_loader.get_data_path()
if len(data) > 100:
    short = os.path.join(tempfile.gettempdir(), 'kokoro-espeak-ng-data')
    if not os.path.exists(os.path.join(short, 'phontab')):
        shutil.rmtree(short, ignore_errors=True); shutil.copytree(data, short)
    data = short
k = Kokoro(str(KIT / 'models/kokoro-v1.0.onnx'), str(KIT / 'models/voices-v1.0.bin'),
           espeak_config=EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=data))

FEMALE = {'kavitha', 'anushka', 'manisha', 'vidya', 'arya', 'priya', 'neha', 'ritu', 'pooja', 'simran', 'kavya', 'ishita', 'shreya', 'roopa', 'amelia', 'sophia'}
MALE_ALT = ['am_michael', 'am_adam', 'bm_george', 'am_eric']
D = json.loads((root / 'app/anime/eps' / f'{ep}.json').read_text(encoding='utf-8-sig'))
out = root / 'audio' / ep; out.mkdir(parents=True, exist_ok=True)
pick, mi = {}, 0
for who, v in D['voices'].items():
    if 'kokoro' in v: pick[who] = v['kokoro']
    elif v.get('speaker', '').lower() in FEMALE: pick[who] = 'af_heart'
    else: pick[who] = MALE_ALT[mi % len(MALE_ALT)]; mi += 1
for l in D['lines']:
    if only and l['id'] not in only: continue
    dst = out / f'L{l["id"]:02d}.wav'
    if 'src' in l: shutil.copyfile(root / l['src'], dst); continue
    v = D['voices'][l['who']]
    speed = float(v.get('kspeed', min(1.3, 0.95 * l.get('pace', v.get('pace', 1.0)))))
    s, sr = k.create(l['tts'], voice=pick[l['who']], speed=speed, lang='en-us')
    a = np.abs(s); idx = np.where(a > 0.01)[0]
    s = s[max(0, idx[0] - int(0.02 * sr)): idx[-1] + int(0.06 * sr)]
    sf.write(dst, s, sr, subtype='PCM_16')
    print(f'{dst.name}: {pick[l["who"]]} x{speed:.2f}  {len(s) / sr:.2f}s')
