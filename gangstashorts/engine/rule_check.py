#!/usr/bin/env python3
"""Pre-render rule checker for gangstashorts + ANDINGTV skits.

usage: python3 rule_check.py <skit_dir> [spec_py]
   e.g. python3 rule_check.py ../ad_bulcachong spec_bulcachong.py

Reads <skit_dir>/spec.json (script), wx.json (subtitle cache), plan.json (timing)
and engine/<spec_py> (scene setup). Prints ERROR / WARN lines.
Exit code 1 if any ERROR, so render_part.sh stops before wasting a render.
Skip on purpose with RULECHECK=off.

Length range for series parts (e.g. Pares, 70-90 s): put "length": [70, 90] in spec.json,
or set RULE_LEN=70-90 in the environment. Every other check keeps running.
Optional loudness check on the previous render: LUFS_CHECK=1 (target -14 LUFS, warns beyond 2 LU).
Also warns when a gangstashorts caption file does not lead with #gangstashorts.

Rules enforced (from MASTER_RULES.md):
  1. Anding calls Shi "Babe" (never "ni/si/kay Shi" in Anding's lines).
     Shi calls Anding "Andeng"; Elgin calls him "Andro".
  2. Bisaya skits: Mama and Shi speak Bisaya, Anding translates after EVERY line:
     MAMA -> ANDING -> SHI -> ANDING -> MAMA ...
  3. Length: final must land 56-60 s (ANDINGTV target 57-59 s).
  4. ANDINGTV: no 'top' / 'number' countdown wording.
  5. Human world only: no cow helpers (crowd_person, crowd_backs, cows.py) for people.
  6. Re-recorded line = clear its cache: subtitles in wx.json must match the script.
  7. No unnecessary moves: no 'dance' acts unless the script asks for dancing.
  8. plan.json must be rebuilt after the script changed (same line count).
"""
import json, os, re, sys, unicodedata

ERR, WARN = [], []
FINAL_SHRINK = 1.7   # renders come out ~1.7-3.3 s shorter than the skit_build estimate (measured)


def norm(s):
    s = unicodedata.normalize('NFKD', s).lower()
    return re.sub(r'[^a-z0-9 ]+', ' ', s).split()


def main(d, spec_py=None):
    sp = os.path.join(d, 'spec.json')
    if not os.path.exists(sp):
        print(f'rule_check: no spec.json in {d}, skipped'); return 0
    S = json.load(open(sp))
    lines = S.get('lines', [])
    badge = (S.get('badge') or '') + ' ' + (S.get('prefix') or '')
    andingtv = 'andingtv' in badge.lower()
    who = [L.get('who', '').upper() for L in lines]

    # 1. names
    for i, L in enumerate(lines):
        t, w = L.get('text', ''), who[i]
        if w == 'ANDING' and re.search(r'\b(ni|si|kay|kina|sina)\s+Shi\b', t, re.I):
            ERR.append(f'line {i} ({L["wav"]}): Anding says "{re.search(r"(ni|si|kay|kina|sina)\s+Shi", t, re.I).group(0)}" -> must be "Babe" (e.g. "ni Babe")')
        if w == 'ANDING' and re.search(r'\bShi\b', t) and not re.search(r'\bBabe\b', t):
            WARN.append(f'line {i}: Anding names "Shi" — he calls her "Babe"')
        if w == 'SHI' and re.search(r'\bAnding\b', t, re.I):
            ERR.append(f'line {i}: Shi says "Anding" -> she calls him "Andeng"')
        if w in ('ELGIN', 'KUYA ELGIN') and re.search(r'\bAnding\b', t, re.I):
            ERR.append(f'line {i}: Elgin says "Anding" -> he calls him "Andro"')

    # 2. Bisaya translate order
    bisaya = 'bisaya' in badge.lower() and 'MAMA' in who and 'ANDING' in who
    if bisaya:
        exp = None
        for i, w in enumerate(who):
            if w == 'ANDING':
                if i == 0 or who[i - 1] == 'ANDING':
                    ERR.append(f'line {i}: two Anding lines in a row / Anding first — order is MAMA -> ANDING -> SHI -> ANDING')
            elif w in ('MAMA', 'SHI'):
                if exp and w != exp:
                    ERR.append(f'line {i}: {w} speaks but it is {exp}\'s turn (MAMA -> ANDING -> SHI -> ANDING)')
                if i + 1 >= len(who) or who[i + 1] != 'ANDING':
                    ERR.append(f'line {i}: {w} line is not followed by Anding\'s Tagalog translation')
                exp = 'SHI' if w == 'MAMA' else 'MAMA'
                if 'SHI' not in who: exp = 'MAMA'

    # 8 + 3. plan / length
    pp = os.path.join(d, 'plan.json')
    if os.path.exists(pp):
        P = json.load(open(pp))
        g = [x for x in P.get('groups', []) if x[6] != 'HOOK']
        if len(g) != len(lines):
            ERR.append(f'plan.json has {len(g)} lines but spec.json has {len(lines)} -> rerun skit_build.py')
        else:
            for x, L in zip(g, lines):
                if x[5] != L['wav']:
                    ERR.append(f'plan.json order differs at {L["wav"]} (plan has {x[5]}) -> rerun skit_build.py'); break
        tail = P.get('tail') or []
        if len(tail) >= 3:
            est = tail[2] - FINAL_SHRINK
            lo, hi = 56.0, 60.0
            rl = os.environ.get('RULE_LEN', '')
            if S.get('length') and len(S['length']) == 2:
                lo, hi = float(S['length'][0]), float(S['length'][1])
            elif re.match(r'^\d+(\.\d+)?-\d+(\.\d+)?$', rl):
                lo, hi = (float(x) for x in rl.split('-'))
            custom_len = (lo, hi) != (56.0, 60.0)
            if est > hi + 0.6 or est < lo - 1.0:
                ERR.append(f'estimated final ~{est:.1f} s is outside {lo:.0f}-{hi:.0f} s (estimate {tail[2]:.2f})')
            elif est > hi or est < lo:
                WARN.append(f'estimated final ~{est:.1f} s is close to the {lo:.0f}-{hi:.0f} s limit — check after render')
            elif andingtv and not custom_len and not (57 <= est <= 59.5):
                WARN.append(f'ANDINGTV target is 57-59 s, estimate ~{est:.1f} s')
    else:
        WARN.append('no plan.json yet -> run skit_build.py first')

    # 4. countdown wording (ANDINGTV)
    if andingtv:
        cd = re.compile(r'\btop\s*\d+|\bnumber\s*\d+|\bnumero\s*\d+|#\s*\d+\b', re.I)
        for i, L in enumerate(lines):
            if cd.search(L.get('text', '')):
                ERR.append(f'line {i}: countdown wording "{cd.search(L["text"]).group(0)}" is not allowed on ANDINGTV')

    # 6. subtitle cache must match script
    wp = os.path.join(d, 'wx.json')
    if os.path.exists(wp):
        WX = json.load(open(wp))
        for L in lines:
            k = L['wav'][:-4]
            if k in WX:
                said = norm(' '.join(x.get('w', '') for x in WX[k]))
                want = norm(L.get('text', ''))
                if said != want:
                    ERR.append(f'{L["wav"]}: subtitle cache says "{" ".join(said)[:60]}…" but script says "{" ".join(want)[:60]}…" -> delete "{k}" from wx.json and rerun skit_build.py')
            wav = os.path.join(d, L['wav'])
            if k in WX and os.path.exists(wav) and os.path.getmtime(wav) > os.path.getmtime(wp) + 1:
                WARN.append(f'{L["wav"]} is newer than wx.json — if it was re-recorded, clear its cache')

    # 9. caption: gangstashorts posts must lead with #gangstashorts
    if not andingtv:
        for cf in ('CAPTION.txt', 'CAPTIONS.txt'):
            cp = os.path.join(d, cf)
            if os.path.exists(cp):
                m = re.search(r'#[A-Za-z]\w*', open(cp, encoding='utf-8', errors='replace').read())
                if m and m.group(0).lower() != '#gangstashorts':
                    WARN.append(f'{cf}: first hashtag is {m.group(0)} — #gangstashorts must come first')

    # 10. loudness of the previous render (opt-in, LUFS_CHECK=1)
    if os.environ.get('LUFS_CHECK') == '1':
        import glob, subprocess
        for fm in sorted(glob.glob(os.path.join(d, '*_FINAL.mp4')))[-1:]:
            r = subprocess.run(['ffmpeg', '-nostats', '-i', fm, '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'],
                               capture_output=True, text=True)
            m = re.findall(r'I:\s+(-?\d+(?:\.\d+)?)\s+LUFS', r.stderr)
            if m:
                lu = float(m[-1])
                if abs(lu + 14) > 2:
                    WARN.append(f'{os.path.basename(fm)} loudness {lu:.1f} LUFS — target -14 (±2)')

    # 5 + 7. scene spec checks
    if spec_py:
        f = spec_py if os.path.exists(spec_py) else os.path.join(os.path.dirname(os.path.abspath(__file__)), spec_py)
        if os.path.exists(f):
            src = open(f).read()
            code = '\n'.join(l.split('#', 1)[0] for l in src.splitlines())
            for bad in ('crowd_person(', 'crowd_backs(', 'import cows', 'from cows'):
                if bad in code and 'dog world' not in src.lower() and 'cow world' not in src.lower():
                    ERR.append(f'{os.path.basename(f)} uses {bad.strip("(")} — human world only (cow helpers draw cow heads)')
            if re.search(r"['\"]dance['\"]", code):
                said = ' '.join(L.get('text', '') for L in lines).lower()
                if not re.search(r'danc|sayaw|c-walk|cwalk', said):
                    WARN.append(f'{os.path.basename(f)} has a dance act but nobody mentions dancing — no unnecessary moves')
            # lip sync: render_cowvoice.set_speaker does getattr(SC, <CAST key>), so the
            # Person variable must be named exactly like its CAST key or the mouth never moves
            pairs = re.findall(r"CAST\[\s*['\"](\w+)['\"]\s*\]\s*=\s*\(\s*(\w+)\s*,", code)
            pairs += re.findall(r"\(\s*['\"](\w+)['\"]\s*,\s*\(\s*(\w+)\s*,", code)
            for key, var in pairs:
                if (key != var and re.match(r'[A-Z][A-Z0-9_]*$', key) and re.match(r'[A-Za-z_]', var)
                        and not re.search(rf'^{key}\s*=', code, re.M)):   # an alias KEY = var is fine
                    ERR.append(f'{os.path.basename(f)}: CAST "{key}" uses Person variable {var} — rename it to {key} '
                               f'(set_speaker looks up SC.{key}; otherwise the mouth never moves)')

    name = os.path.basename(os.path.abspath(d))
    for w in WARN: print(f'  WARN  {w}')
    for e in ERR: print(f'  ERROR {e}')
    print(f'rule_check {name}: {len(ERR)} error(s), {len(WARN)} warning(s)' + (' — OK' if not ERR else ' — FIX BEFORE RENDER'))
    return 1 if ERR else 0


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    sys.exit(main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None))
