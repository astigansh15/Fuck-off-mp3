"""Build a skit project folder (plan.json, lines.json, wx.json, HOOK.wav) from a small spec.

usage: python3 skit_build.py ../wu-skit2/spec.json

spec = {
  "prefix": "gangstashorts_wu_skit2",
  "badge": "DRAMATIZED ...",
  "lines": [{"wav": "L00.wav", "who": "GHOST", "ex": "sad", "text": "exact words said"}, ...],
  "hook": {"line": 5, "from": 0.0, "to": null},     # flash-forward clip taken from one line
  "pad": 0.3                                        # breath after each line
}
Words come from faster-whisper timings, with the text replaced by the script's exact words.
"""
import json, os, subprocess, sys, wave
import numpy as np

spec_path = sys.argv[1]
D = os.path.dirname(os.path.abspath(spec_path))
S = json.load(open(spec_path))
SR = 24000


def rd(f):
    w = wave.open(f); sr = w.getframerate(); n = w.getnchannels()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, n).mean(1)
    return a, sr


def load16(f):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def align(ws, text):
    """Give the script's exact words the whisper timings."""
    toks = text.split()
    if not ws:
        return []
    if len(ws) == len(toks):
        return [dict(w=t, s=w['s'], e=w['e']) for t, w in zip(toks, ws)]
    s0, e0 = ws[0]['s'], ws[-1]['e']
    tot = sum(len(t) for t in toks)
    out, p = [], s0
    for t in toks:
        d = (e0 - s0) * len(t) / tot
        out.append(dict(w=t, s=round(p, 2), e=round(p + d, 2))); p += d
    return out


wxp = os.path.join(D, 'wx.json')
wx = json.load(open(wxp)) if os.path.exists(wxp) else {}
hk = S['hook']
extra = [hk] if 'wav' in hk else []
need = [L for L in S['lines'] + extra if L['wav'][:-4] not in wx or L.get('redo')]
if need:
    from faster_whisper import WhisperModel
    m = WhisperModel(os.environ.get('WX_MODEL', 'small.en'), device='cpu', compute_type='int8')
    for L in need:
        segs, _ = m.transcribe(load16(os.path.join(D, L['wav'])), word_timestamps=True, language=os.environ.get('WX_LANG') or None)
        ws = [dict(w=w.word.strip(), s=round(w.start, 2), e=round(w.end, 2)) for sg in segs for w in sg.words]
        wx[L['wav'][:-4]] = align(ws, L['text'])

# ---- hook: flash-forward clip + gap + VHS rewind whoosh
HL = hk if 'wav' in hk else S['lines'][hk['line']]
v, sr = rd(os.path.join(D, HL['wav']))
a0 = hk.get('from', 0.0)
a1 = hk.get('to') or (wx[HL['wav'][:-4]][-1]['e'] + 0.15)
seg = v[int(a0 * sr):int(a1 * sr)]
b, bsr = rd(os.path.join(D, 'music', 'beat.wav'))
chunk = b[int(4 * bsr):int((4 + hk.get('rw', 1.6)) * bsr)][::-1]
idx = np.arange(0, len(chunk), 2 * bsr / sr)
rw = np.interp(idx, np.arange(len(chunk)), chunk)
rw = rw / (np.abs(rw).max() + 1) * 9000 * np.linspace(0.3, 1, len(rw))
f = int(0.03 * sr); rw[-f:] *= np.linspace(1, 0, f)
gap = np.zeros(int(hk.get('gap', 0.35) * sr))
out = np.concatenate([seg, gap, rw]).clip(-32768, 32767).astype(np.int16)
o = wave.open(os.path.join(D, 'HOOK.wav'), 'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(out.tobytes()); o.close()
H = round(len(out) / sr, 2)
rewind_at = round((len(seg) + len(gap)) / sr, 2)
wx['HOOK'] = [dict(w, s=round(w['s'] - a0, 2), e=round(w['e'] - a0, 2)) for w in wx[HL['wav'][:-4]] if w['s'] >= a0 - 0.02 and w['e'] <= a1 + 0.05]
json.dump(wx, open(wxp, 'w'))

# ---- plan + lines
pad = S.get('pad', 0.3)
groups = [[0, H, 0, H, 1.0, 'HOOK.wav', 'HOOK']]
lines = [{'who': HL['who'], 'start': 0.0, 'end': H, 'hook': True, 'rewind_at': rewind_at}]
speakers, exprs = [HL['who']], ['shock']
t = H
for L in S['lines']:
    ws = wx[L['wav'][:-4]]
    re_ = round(ws[-1]['e'] + pad, 2)
    groups.append([0, re_, round(t, 3), round(t + re_, 3), 1.0, L['wav'], L['wav'][:-4]])
    lines.append({'who': L['who'], 'start': round(t, 3), 'end': round(t + re_, 3)})
    speakers.append(L['who']); exprs.append(L.get('ex', 'serious'))
    t += re_
plan = dict(src=os.path.basename(D), out=os.path.basename(D), prefix=S['prefix'], narr='HOOK.wav', maxgap=S.get('maxgap', 0.4), words='HOOK',
            groups=groups, banter=[], tail=[3.6, round(t, 3), round(t + 3.6, 3), ''], badge=S['badge'], comic=S.get('comic', False),
            fix={}, exprs=exprs, looks=[None] * len(groups), outfits={}, mascot=False, speakers=speakers,
            members=sorted(set(speakers)))
json.dump(plan, open(os.path.join(D, 'plan.json'), 'w'), indent=1)
json.dump(lines, open(os.path.join(D, 'lines.json'), 'w'))
if not os.path.exists(os.path.join(D, 'words.json')):
    json.dump([], open(os.path.join(D, 'words.json'), 'w'))
print('hook', H, 'rewind_at', rewind_at, 'story', round(t, 2), 'total ~', round(t + 3.6, 2))
