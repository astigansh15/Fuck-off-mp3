"""Original synthesized sound effects (no samples, no copyright) + mixer.

usage: python3 sfx.py <project_dir> <in.wav> <cues.json> <out.wav>
cues.json: [[time_s, "type", gain_db], ...]   gain_db optional (default per type)
Types (see make()): thunder, rain, moto, moto_rev, car, car_pass, screech, horn, car_door, gun_cock, glass, pop,
       footsteps, knock, keyboard, shutter, radio, heli, boat, skate, bike_bell, murmur, gasp, drumroll, stamp, vinyl, chime,
       rewind, whoosh, siren, crowd, cheer, flash, scratch, gavel, phone, boom, bang, typewriter, cash,
       heartbeat, impact, riser, ding, paper, door, plane, crickets, tape_stop, beep, moo, carabao, boil, tick
The mix is re-normalized to -14 LUFS / -1.5 dBTP (two-pass loudnorm).
"""
import sys, os, json, subprocess, wave
import numpy as np

SR = 48000
rng = np.random.default_rng(7)


def env(n, a=0.01, r=0.2):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] *= np.linspace(1, 0, nr)
    return e


def noise(d):
    return rng.standard_normal(int(d * SR))


def lp(x, k):
    # simple one-pole low-pass, k in (0,1): higher = brighter
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)):
        acc += k * (x[i] - acc); y[i] = acc
    return y


def bp_sweep(d, f0, f1, q=0.05):
    """noise through a moving resonant band (cheap: ring-modulated low-passed noise)."""
    n = int(d * SR); t = np.arange(n) / SR
    f = np.geomspace(f0, f1, n)
    ph = 2 * np.pi * np.cumsum(f) / SR
    base = lp(noise(d), q)
    return base * np.sin(ph) * 6


def tone(d, f, kind='sine'):
    t = np.arange(int(d * SR)) / SR
    if kind == 'sine': return np.sin(2 * np.pi * f * t)
    if kind == 'saw': return 2 * ((f * t) % 1) - 1
    if kind == 'square': return np.sign(np.sin(2 * np.pi * f * t))


def chirp(d, f0, f1, kind='saw'):
    n = int(d * SR)
    f = np.geomspace(f0, f1, n)
    ph = np.cumsum(f) / SR
    if kind == 'sine': return np.sin(2 * np.pi * ph)
    return 2 * (ph % 1) - 1


def norm(x, peak=0.9):
    m = np.max(np.abs(x)) or 1
    return x / m * peak



def reson(x, f, bw):
    """2-pole resonator (formant) at f Hz, bandwidth bw Hz; f may be an array (moving formant)."""
    f = np.broadcast_to(np.asarray(f, float), x.shape)
    r = np.exp(-np.pi * bw / SR)
    y = np.zeros_like(x); y1 = y2 = 0.0
    c2 = -r * r
    for i in range(len(x)):
        c1 = 2 * r * np.cos(2 * np.pi * f[i] / SR)
        v = x[i] + c1 * y1 + c2 * y2
        y[i] = v; y2 = y1; y1 = v
    return y


def _moo(d, f0s, f1s, form, breath=0.12):
    """Bovine call: low glottal buzz with a pitch arc, nasal 'mm' opening into 'ooo' then closing."""
    n = int(d * SR); u = np.linspace(0, 1, n)
    f0 = np.interp(u, np.linspace(0, 1, len(f0s)), f0s) * (1 + 0.012 * np.sin(2 * np.pi * 5.5 * u * d))
    ph = np.cumsum(f0) / SR
    src = (2 * (ph % 1) - 1) ** 3 + 0.5 * (2 * (ph % 1) - 1)
    src += breath * noise(d)[:n]
    o = np.interp(u, [0, .18, .7, 1], [0, 1, 1, .3])            # mouth opening
    F1 = np.interp(u, np.linspace(0, 1, len(f1s)), f1s)
    y = (reson(src, F1 * (0.6 + 0.4 * o), 90) + 0.5 * reson(src, form[0] * (0.7 + 0.3 * o), 140)
         + 0.25 * reson(src, form[1], 220))
    y += 0.6 * reson(src, 250, 60) * (1 - o)                   # nasal hum at start/end
    return norm(y * env(n, 0.12, 0.45))


def make(kind):
    if kind == 'clink':                      # spoon / ladle tapping a ceramic bowl: two bright inharmonic pings
        d = 0.7; n = int(d * SR); y = np.zeros(n); t = np.arange(int(0.4 * SR)) / SR
        for st, a in ((0.0, 1.0), (0.22, 0.6)):
            p = sum(np.sin(2 * np.pi * f * t) * w for f, w in ((2450, 1), (3920, 0.5), (5310, 0.3))) * np.exp(-t * 18)
            i = int(st * SR); y[i:i + len(p)] += a * p[:n - i]
        return norm(y)
    if kind == 'ladle':                      # metal ladle scrape on the pot rim + pour splash
        d = 1.2; n = int(d * SR); t = np.arange(n) / SR
        scr = lp(noise(d), 0.5) * np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 6) * 0.5
        sp = lp(noise(d), 0.12) * np.interp(t, [0, .45, .55, .9, 1.2], [0, 0, 1, .6, 0])
        return norm(scr + sp)
    if kind == 'slurp':                      # sipping hot broth: airy rising noise + liquid bubbles
        d = 0.9; n = int(d * SR); t = np.arange(n) / SR
        y = bp_sweep(d, 500, 2400, 0.08) * np.interp(t, [0, .1, .6, .9], [0, 1, .8, 0]) * 0.6
        for k in range(8):
            m = int(0.03 * SR); tt = np.arange(m) / SR; i = int(rng.uniform(0.1, 0.7) * SR)
            y[i:i + m] += np.sin(2 * np.pi * rng.uniform(300, 600) * (1 + 6 * tt) * tt) * np.exp(-tt * 90) * 0.5
        return norm(y)
    if kind == 'sizzle':                     # oil sizzle bed (2.5 s)
        d = 2.5; n = int(d * SR)
        y = (noise(d) - lp(noise(d), 0.3)) * 0.5
        for k in range(120):
            i = int(rng.uniform(0, d - 0.01) * SR); y[i:i + 60] += rng.standard_normal(60) * rng.uniform(0.5, 1.5)
        return norm(y * env(n, 0.3, 0.6))
    if kind == 'coo':                        # rock pigeon: soft low "hoo-roo-coo"
        y = []
        for f0, d in ((520, 0.22), (470, 0.3), (430, 0.45)):
            n = int(d * SR); t = np.arange(n) / SR
            fm = f0 * (1 + 0.08 * np.sin(np.pi * t / d)) + 25 * np.sin(2 * np.pi * 28 * t)
            y.append(np.sin(2 * np.pi * np.cumsum(fm) / SR) * np.sin(np.pi * t / d) ** 1.5); y.append(np.zeros(int(0.05 * SR)))
        return norm(lp(np.concatenate(y), 0.25))
    if kind == 'flap':                       # wings taking off: rapid noisy flutters
        d = 1.0; n = int(d * SR); y = np.zeros(n)
        for k in range(12):
            m = int(0.05 * SR); tt = np.arange(m) / SR; i = int(k * 0.07 * SR)
            y[i:i + m] += lp(rng.standard_normal(m), 0.35) * np.sin(np.pi * tt / 0.05) * (1 - k / 14)
        return norm(y)
    if kind == 'hooves':                     # horse trotting on asphalt: clip-clop pairs (3 s)
        d = 3.0; n = int(d * SR); y = np.zeros(n)
        for k in range(14):
            for off, f in ((0.0, 900), (0.07, 700)):
                m = int(0.05 * SR); tt = np.arange(m) / SR; i = int((k * 0.21 + off) * SR)
                if i + m < n:
                    y[i:i + m] += (np.sin(2 * np.pi * f * tt) + 0.6 * rng.standard_normal(m)) * np.exp(-tt * 80)
        return norm(y * np.interp(np.arange(n) / SR, [0, .5, 2.5, 3], [.3, 1, 1, .3]))
    if kind == 'neigh':                      # short horse snort (nostril flutter), not a loud whinny
        d = 0.8; n = int(d * SR); t = np.arange(n) / SR
        y = lp(noise(d), 0.25) * (1 + np.sin(2 * np.pi * 38 * t)) * np.interp(t, [0, .05, .5, .8], [0, 1, .6, 0])
        return norm(y)
    if kind == 'rooster':                    # tilaok: "ko-ko-ro-KOOO" with a pitch rise and fall
        segs = ((520, 560, 0.12), (560, 600, 0.12), (600, 680, 0.16), (700, 820, 0.7))
        y = []
        for f0, f1, d in segs:
            n = int(d * SR); u = np.linspace(0, 1, n)
            f = f0 + (f1 - f0) * np.sin(np.pi * u * 0.8)
            ph = np.cumsum(f) / SR; src = (2 * (ph % 1) - 1) + 0.15 * rng.standard_normal(n)
            v = reson(src, 1400, 300) + 0.6 * reson(src, 2600, 400)
            y.append(v * np.sin(np.pi * u) ** 0.6); y.append(np.zeros(int(0.03 * SR)))
        return norm(np.concatenate(y))
    if kind == 'cluck':                      # hens: a few short "buk-buk" clucks
        d = 1.4; n = int(d * SR); y = np.zeros(n)
        for st in (0.0, 0.18, 0.5, 0.66, 1.0):
            m = int(0.09 * SR); u = np.linspace(0, 1, m); f = 380 + 160 * u
            src = 2 * ((np.cumsum(f) / SR) % 1) - 1
            v = reson(src, 1100, 260) * np.sin(np.pi * u) ** 0.5
            i = int(st * SR); y[i:i + m] += v
        return norm(y)
    if kind == 'meow':                       # cat "mi-aw": formant glide i -> a -> u
        d = 0.75; n = int(d * SR); u = np.linspace(0, 1, n)
        f0 = 560 + 180 * np.sin(np.pi * u)
        src = 2 * ((np.cumsum(f0) / SR) % 1) - 1
        y = reson(src, np.interp(u, [0, .4, 1], [2400, 1100, 700]), 200) + 0.5 * reson(src, 3200, 300)
        return norm(y * np.sin(np.pi * u) ** 0.7)
    if kind == 'bark':                       # aspin: two short "arf" barks, far away
        d = 0.9; n = int(d * SR); y = np.zeros(n)
        for st in (0.0, 0.3):
            m = int(0.16 * SR); u = np.linspace(0, 1, m); f0 = 420 - 140 * u
            src = 2 * ((np.cumsum(f0) / SR) % 1) - 1 + 0.4 * rng.standard_normal(m)
            v = reson(src, 900, 250) + 0.6 * reson(src, 1700, 300)
            i = int(st * SR); y[i:i + m] += v * np.exp(-u * 3)
        return norm(lp(y, 0.5))
    if kind == 'neon_hum':                   # neon transformer hum + buzz (4 s bed)
        d = 4.0; n = int(d * SR); t = np.arange(n) / SR
        y = np.sin(2 * np.pi * 120 * t) * 0.6 + 0.3 * np.sign(np.sin(2 * np.pi * 120 * t)) * 0.3 + 0.05 * noise(d)
        y *= 1 - 0.6 * (rng.uniform(size=n) < 0.0) ; return norm(y * env(n, 0.4, 0.6))
    if kind == 'jeep_idle':                  # diesel jeepney passing: chug + rumble
        d = 3.0; n = int(d * SR); t = np.arange(n) / SR
        ch = np.sin(2 * np.pi * 26 * t) ** 8 * lp(noise(d), 0.15) * 3
        return norm((ch + lp(noise(d), 0.03) * 2) * np.sin(np.pi * t / d) ** 2)
    if kind == 'moo':                        # domestic cow: mid "mmm-OOO-oh"
        return _moo(1.7, [118, 150, 158, 140, 112], [420, 520, 560, 480], (900, 2300))
    if kind == 'carabao':                    # water buffalo: deeper, longer, groaning low call
        return _moo(2.4, [78, 92, 96, 88, 70], [330, 400, 420, 360], (720, 2000), breath=0.2)
    if kind == 'boil':                       # pot simmering: random bubble blips over a soft hiss (4 s)
        d = 4.0; n = int(d * SR); y = lp(noise(d), 0.02) * 0.25
        t = np.arange(int(0.05 * SR)) / SR
        for k in range(55):
            i = int(rng.uniform(0, d - 0.06) * SR); f = rng.uniform(250, 700)
            b = np.sin(2 * np.pi * (f + 900 * t) * t) * np.exp(-t * 70)
            y[i:i + len(b)] += b * rng.uniform(0.3, 1)
        return norm(y * env(n, 0.3, 0.6))
    if kind == 'tick':                       # clock ticking (3 s)
        d = 3.0; y = np.zeros(int(d * SR)); t = np.arange(int(0.015 * SR)) / SR
        for k in range(6):
            f = 3200 if k % 2 == 0 else 2600
            b = np.sin(2 * np.pi * f * t) * np.exp(-t * 400); i = int(k * 0.5 * SR); y[i:i + len(b)] += b
        return norm(y)
    if kind == 'rewind':
        # tape rewind: fast warbling pitch rising squeal + chattering noise + tape stop click
        d = 1.1
        n = int(d * SR); t = np.arange(n) / SR
        f = 300 * np.exp(np.linspace(0, 2.2, n)) * (1 + 0.08 * np.sin(2 * np.pi * 23 * t))
        sq = np.sin(2 * np.pi * np.cumsum(f) / SR)
        chat = lp(noise(d), 0.3) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 38 * t)))
        x = 0.55 * sq + 0.45 * chat
        x *= env(n, 0.05, 0.08)
        click = np.zeros(n); click[-int(0.02 * SR):] = rng.standard_normal(int(0.02 * SR)) * np.linspace(1, 0, int(0.02 * SR))
        return norm(x + click)
    if kind == 'tape_stop':
        d = 0.7; n = int(d * SR)
        f = np.linspace(220, 20, n)
        return norm(chirp(d, 220, 25, 'saw') * env(n, 0.005, 0.2))
    if kind == 'whoosh':
        d = 0.6; n = int(d * SR)
        x = bp_sweep(d, 300, 3000, 0.08)
        e = np.sin(np.linspace(0, np.pi, n)) ** 2
        return norm(x * e)
    if kind == 'riser':
        d = 1.4; n = int(d * SR)
        x = bp_sweep(d, 200, 5000, 0.1) + 0.3 * chirp(d, 120, 900, 'sine')
        return norm(x * np.linspace(0, 1, n) ** 2 * env(n, 0.01, 0.05))
    if kind == 'siren':
        d = 2.4; n = int(d * SR); t = np.arange(n) / SR
        f = 700 + 400 * np.sign(np.sin(2 * np.pi * 1.6 * t))  # hi-lo
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
        return norm(x * env(n, 0.15, 0.6))
    if kind in ('crowd', 'cheer'):
        d = 2.5 if kind == 'crowd' else 1.8; n = int(d * SR)
        x = lp(noise(d), 0.25) + 0.5 * lp(noise(d), 0.6)
        mod = 0.6 + 0.4 * lp(np.abs(noise(d)), 0.0008) * 6
        if kind == 'cheer':
            x += 0.15 * sum(np.sin(2 * np.pi * (f + 30 * np.sin(np.arange(n) / SR * 5 + f)) * np.arange(n) / SR)
                            for f in (420, 510, 640, 760))
        return norm(x * np.clip(mod, 0, 1.5) * env(n, 0.3, 0.8))
    if kind == 'flash':
        d = 0.45; n = int(d * SR)
        x = np.zeros(n)
        k = int(0.012 * SR); x[:k] = rng.standard_normal(k) * np.linspace(1, 0, k)
        whine = chirp(0.4, 2000, 6000, 'sine') * np.linspace(0.3, 0, int(0.4 * SR))
        x[int(0.05 * SR):int(0.05 * SR) + len(whine)] += whine[:n - int(0.05 * SR)]
        return norm(x)
    if kind == 'scratch':
        d = 0.5; n = int(d * SR); t = np.arange(n) / SR
        rate = np.sin(2 * np.pi * 3 * t) * 900 + 1000
        x = lp(noise(d), 0.5) * np.sin(2 * np.pi * np.cumsum(np.abs(rate)) / SR)
        return norm(x * env(n, 0.01, 0.1))
    if kind == 'gavel':
        x = np.zeros(int(0.9 * SR))
        for st in (0.0, 0.32):
            d = 0.25; n = int(d * SR)
            hit = (np.sin(2 * np.pi * 180 * np.arange(n) / SR) + 0.6 * np.sin(2 * np.pi * 410 * np.arange(n) / SR)
                   + 0.5 * lp(noise(d), 0.7)) * np.exp(-np.arange(n) / SR * 28)
            i = int(st * SR); x[i:i + n] += hit
        return norm(x)
    if kind == 'phone':
        x = np.zeros(int(2.0 * SR))
        for st in (0.0, 1.0):
            d = 0.6; n = int(d * SR); t = np.arange(n) / SR
            r = (np.sin(2 * np.pi * 440 * t) + np.sin(2 * np.pi * 480 * t)) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 20 * t)))
            i = int(st * SR); x[i:i + n] += r * env(n, 0.01, 0.05)
        return norm(x)
    if kind == 'boom':
        d = 1.6; n = int(d * SR); t = np.arange(n) / SR
        crack = rng.standard_normal(n) * np.exp(-t * 35)
        body = np.sin(2 * np.pi * (55 + 60 * np.exp(-t * 12)) * t) * np.exp(-t * 3.5)
        tail = lp(noise(d), 0.05) * np.exp(-t * 2.5) * 3
        return norm(0.6 * crack + body + tail)
    if kind == 'bang':
        d = 0.5; n = int(d * SR); t = np.arange(n) / SR
        x = rng.standard_normal(n) * np.exp(-t * 40) + 0.5 * lp(noise(d), 0.1) * np.exp(-t * 8) * 4
        return norm(x)
    if kind == 'typewriter':
        x = np.zeros(int(1.4 * SR))
        for k in range(11):
            i = int((k * 0.11 + rng.uniform(0, 0.03)) * SR); n = int(0.03 * SR)
            x[i:i + n] += rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 180)
        i = int(1.25 * SR); n = int(0.12 * SR)
        x[i:i + n] += np.sin(2 * np.pi * 1800 * np.arange(n) / SR) * np.exp(-np.arange(n) / SR * 25)
        return norm(x)
    if kind == 'cash':
        x = np.zeros(int(1.0 * SR))
        n = int(0.05 * SR); x[:n] += rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 90)
        n2 = int(0.9 * SR); t = np.arange(n2) / SR
        bell = (np.sin(2 * np.pi * 2600 * t) + 0.6 * np.sin(2 * np.pi * 3900 * t)) * np.exp(-t * 6)
        x[int(0.08 * SR):int(0.08 * SR) + n2] += bell[:len(x) - int(0.08 * SR)]
        return norm(x)
    if kind == 'heartbeat':
        x = np.zeros(int(1.6 * SR))
        for st in (0.0, 0.22, 0.8, 1.02):
            d = 0.15; n = int(d * SR); t = np.arange(n) / SR
            i = int(st * SR); x[i:i + n] += np.sin(2 * np.pi * 55 * t) * np.exp(-t * 30)
        return norm(x)
    if kind == 'impact':
        d = 1.2; n = int(d * SR); t = np.arange(n) / SR
        x = np.sin(2 * np.pi * (45 + 40 * np.exp(-t * 15)) * t) * np.exp(-t * 3) + 0.4 * rng.standard_normal(n) * np.exp(-t * 25)
        return norm(x)
    if kind == 'ding':
        d = 1.0; t = np.arange(int(d * SR)) / SR
        return norm((np.sin(2 * np.pi * 1320 * t) + 0.4 * np.sin(2 * np.pi * 2640 * t)) * np.exp(-t * 4))
    if kind == 'paper':
        d = 0.5; n = int(d * SR)
        return norm(lp(noise(d), 0.6) * (0.4 + 0.6 * np.abs(np.sin(np.arange(n) / SR * 40))) * env(n, 0.02, 0.2))
    if kind == 'door':
        d = 0.6; n = int(d * SR); t = np.arange(n) / SR
        return norm(np.sin(2 * np.pi * 90 * t) * np.exp(-t * 12) + 0.4 * lp(noise(d), 0.2) * np.exp(-t * 10) * 3)
    if kind == 'plane':
        d = 3.0; n = int(d * SR)
        return norm((lp(noise(d), 0.05) * 4 + 0.2 * tone(d, 120, 'saw')) * np.sin(np.linspace(0, np.pi, n)))
    if kind == 'hydraulic':
        d = 0.6; n = int(d * SR); t = np.arange(n) / SR
        hiss = lp(noise(d), 0.5) * np.exp(-t * 6) * 0.6
        thump = np.sin(2 * np.pi * (60 + 40 * np.exp(-t * 20)) * t) * np.exp(-t * 9)
        return norm(hiss + thump)
    if kind == 'beep':
        d = 0.5; return norm(tone(d, 1000) * env(int(d * SR), 0.005, 0.01))
    # ---------------- skit kit additions (all synthesized) ----------------
    if kind == 'thunder':
        d = 3.2; n = int(d * SR); t = np.arange(n) / SR
        crack = rng.standard_normal(n) * np.exp(-t * 18) * 0.7
        roll = lp(noise(d), 0.02) * 8 * (0.6 + 0.4 * np.sin(2 * np.pi * 1.3 * t + 1)) * np.exp(-t * 1.1)
        return norm((crack + roll) * env(n, 0.005, 0.8))
    if kind == 'rain':                       # 6 s ambience bed (loop by cueing it again)
        d = 6.0; n = int(d * SR)
        hiss = lp(noise(d), 0.35) * 0.6 + lp(noise(d), 0.8) * 0.25
        drops = np.zeros(n)
        for k in range(260):
            i = int(rng.uniform(0, d - 0.01) * SR); m = int(0.006 * SR)
            drops[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / SR * 600) * rng.uniform(0.3, 1)
        return norm((hiss + drops) * env(n, 0.6, 0.6))
    if kind in ('moto', 'moto_rev'):
        d = 2.6 if kind == 'moto' else 1.6; n = int(d * SR); t = np.arange(n) / SR
        rpm = (38 + 22 * np.clip(np.sin(np.pi * t / d * (2 if kind == 'moto_rev' else 1)), 0, 1)) 
        ph = 2 * np.pi * np.cumsum(rpm) / SR
        x = np.sign(np.sin(ph)) * 0.5 + 0.35 * np.sin(2 * ph) + 0.25 * lp(noise(d), 0.15) * 3
        return norm(lp(x, 0.25) * env(n, 0.05, 0.5))
    if kind in ('car', 'car_pass'):
        d = 3.0; n = int(d * SR); t = np.arange(n) / SR
        f = 32 + 6 * np.sin(2 * np.pi * 0.4 * t)
        x = lp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) + 0.4 * lp(noise(d), 0.1) * 4, 0.12)
        e = np.sin(np.linspace(0, np.pi, n)) ** 2 if kind == 'car_pass' else env(n, 0.3, 0.6)
        return norm(x * e)
    if kind == 'screech':
        d = 1.0; n = int(d * SR); t = np.arange(n) / SR
        f = 1900 + 250 * np.sin(2 * np.pi * 9 * t)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * lp(np.abs(noise(d)), 0.01) * 4) + 0.3 * lp(noise(d), 0.5)
        return norm(x * env(n, 0.03, 0.35))
    if kind == 'horn':
        d = 0.7; n = int(d * SR)
        return norm((tone(d, 420, 'saw') + tone(d, 530, 'saw')) * env(n, 0.01, 0.05) * 0.5)
    if kind == 'car_door':
        d = 0.5; n = int(d * SR); t = np.arange(n) / SR
        return norm(np.sin(2 * np.pi * 70 * t) * np.exp(-t * 14) + rng.standard_normal(n) * np.exp(-t * 60) * 0.5)
    if kind == 'gun_cock':                   # slide rack: two metallic clicks (no shot)
        x = np.zeros(int(0.45 * SR))
        for st, f in ((0.0, 3200), (0.18, 2400)):
            m = int(0.05 * SR); tt = np.arange(m) / SR
            i = int(st * SR)
            x[i:i + m] += (rng.standard_normal(m) * 0.6 + np.sin(2 * np.pi * f * tt)) * np.exp(-tt * 90)
        return norm(x)
    if kind == 'glass':
        d = 1.2; t = np.arange(int(d * SR)) / SR
        return norm(sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, k in ((2350, 5), (3510, 7), (4720, 9))))
    if kind == 'pop':                        # champagne cork
        d = 0.6; n = int(d * SR); t = np.arange(n) / SR
        return norm(rng.standard_normal(n) * np.exp(-t * 70) + lp(noise(d), 0.4) * np.exp(-t * 6) * 0.8)
    if kind == 'footsteps':
        x = np.zeros(int(2.0 * SR))
        for k in range(5):
            m = int(0.08 * SR); tt = np.arange(m) / SR; i = int(k * 0.38 * SR)
            x[i:i + m] += (np.sin(2 * np.pi * 110 * tt) + 0.5 * rng.standard_normal(m)) * np.exp(-tt * 45)
        return norm(x)
    if kind == 'knock':
        x = np.zeros(int(0.9 * SR))
        for st in (0.0, 0.2, 0.4):
            m = int(0.1 * SR); tt = np.arange(m) / SR; i = int(st * SR)
            x[i:i + m] += (np.sin(2 * np.pi * 150 * tt) + 0.5 * lp(rng.standard_normal(m), 0.5)) * np.exp(-tt * 35)
        return norm(x)
    if kind == 'keyboard':
        x = np.zeros(int(1.5 * SR))
        for k in range(16):
            m = int(0.02 * SR); i = int((k * 0.085 + rng.uniform(0, 0.02)) * SR)
            x[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / SR * 250)
        return norm(x)
    if kind == 'shutter':
        x = np.zeros(int(0.3 * SR))
        for st in (0.0, 0.08):
            m = int(0.03 * SR); i = int(st * SR); x[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / SR * 150)
        return norm(x)
    if kind == 'radio':                      # police radio chirp + static
        d = 1.0; n = int(d * SR)
        x = lp(noise(d), 0.7) * 0.4
        m = int(0.12 * SR); x[:m] += tone(0.12, 1800, 'square') * 0.6
        return norm(x * env(n, 0.01, 0.2))
    if kind == 'heli':
        d = 3.0; n = int(d * SR); t = np.arange(n) / SR
        chop = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 11 * t))
        return norm(lp(noise(d), 0.08) * 4 * chop * env(n, 0.4, 0.6))
    if kind == 'boat':
        d = 3.0; n = int(d * SR); t = np.arange(n) / SR
        eng = lp(np.sign(np.sin(2 * np.pi * 48 * t)), 0.15)
        splash = lp(noise(d), 0.3) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.8 * t))
        return norm((eng + splash) * env(n, 0.3, 0.6))
    if kind == 'skate':
        d = 2.0; n = int(d * SR); t = np.arange(n) / SR
        x = lp(noise(d), 0.2) * 2 * (1 + 0.4 * np.sign(np.sin(2 * np.pi * 3.2 * t)))
        return norm(x * env(n, 0.1, 0.4))
    if kind == 'bike_bell':
        d = 0.8; t = np.arange(int(d * SR)) / SR
        b = (np.sin(2 * np.pi * 2900 * t) + 0.5 * np.sin(2 * np.pi * 4100 * t)) * np.exp(-t * 7)
        x = b.copy(); k = int(0.16 * SR); x[k:] += b[:-k]
        return norm(x)
    if kind == 'murmur':                     # courtroom / crowd chatter bed
        d = 3.0; n = int(d * SR); t = np.arange(n) / SR
        x = sum(lp(noise(d), 0.12) * (0.5 + 0.5 * np.sin(2 * np.pi * rng.uniform(2, 5) * t + rng.uniform(0, 6))) for _ in range(5))
        return norm(lp(x, 0.3) * env(n, 0.5, 0.8))
    if kind == 'gasp':
        d = 0.8; n = int(d * SR)
        return norm(bp_sweep(d, 900, 2600, 0.1) * np.sin(np.linspace(0, np.pi, n)) ** 0.7)
    if kind == 'drumroll':
        d = 1.6; n = int(d * SR); t = np.arange(n) / SR
        x = lp(noise(d), 0.5) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 22 * t))) * np.linspace(0.4, 1, n)
        return norm(x * env(n, 0.02, 0.05))
    if kind == 'stamp':
        d = 0.4; n = int(d * SR); t = np.arange(n) / SR
        return norm(np.sin(2 * np.pi * 95 * t) * np.exp(-t * 25) + rng.standard_normal(n) * np.exp(-t * 80) * 0.4)
    if kind == 'vinyl':                      # crackle bed for album / record moments
        d = 2.5; n = int(d * SR); x = np.zeros(n)
        for k in range(120):
            i = int(rng.uniform(0, d - 0.003) * SR); m = int(0.002 * SR); x[i:i + m] += rng.standard_normal(m)
        return norm(x + lp(noise(d), 0.05) * 0.4)
    if kind == 'chime':
        d = 1.4; t = np.arange(int(d * SR)) / SR
        return norm(sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 3) * (t > dt) for f, dt in ((1047, 0), (1319, 0.12), (1568, 0.24))))
    raise ValueError(kind)


DEFAULT_DB = dict(rewind=-15, tape_stop=-17, whoosh=-20, riser=-20, siren=-21, crowd=-21, cheer=-20, flash=-17, scratch=-17,
                  gavel=-14, phone=-19, boom=-12, bang=-14, typewriter=-18, cash=-17, heartbeat=-15, impact=-14, ding=-19,
                  paper=-20, door=-17, plane=-21, beep=-22, hydraulic=-20,
                  thunder=-13, rain=-27, moto=-19, moto_rev=-18, car=-22, car_pass=-20, screech=-20, horn=-21, car_door=-18,
                  gun_cock=-16, glass=-20, pop=-17, footsteps=-21, knock=-16, keyboard=-22, shutter=-19, radio=-21, heli=-21,
                  boat=-22, skate=-22, bike_bell=-21, murmur=-27, gasp=-21, drumroll=-19, stamp=-16, vinyl=-25, chime=-20, moo=-15, carabao=-14, boil=-24, tick=-20, clink=-24, ladle=-25, slurp=-25, sizzle=-29, coo=-27, flap=-26,
                  hooves=-23, neigh=-26, rooster=-24, cluck=-27, meow=-27, bark=-28, neon_hum=-33, jeep_idle=-23)


def read(fn):
    out = subprocess.run(['ffmpeg', '-v', 'error', '-i', fn, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(out, np.float32).reshape(-1, 2).copy()


if __name__ == '__main__':
    D, IN, CUES, OUT = sys.argv[1:5]
    os.chdir(D)
    mix = read(IN)
    cues = json.load(open(CUES))
    cache = {}
    for c in cues:
        t, kind = c[0], c[1]
        db = c[2] if len(c) > 2 else DEFAULT_DB[kind]
        if kind not in cache:
            cache[kind] = make(kind).astype(np.float32)
        x = cache[kind] * (10 ** (db / 20))
        i = int(t * SR)
        j = min(len(mix), i + len(x))
        if i >= len(mix):
            continue
        mix[i:j, 0] += x[:j - i]
        mix[i:j, 1] += x[:j - i]
    tmp = '_sfx_premix.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', tmp],
                   input=mix.astype(np.float32).tobytes(), check=True)
    p1 = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', tmp, '-af',
                         'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = json.loads(p1[p1.rfind('{'):p1.rfind('}') + 1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', ln + ',aresample=48000', '-ar', '48000', OUT], check=True)
    os.remove(tmp)
    print('ok', OUT, len(cues), 'cues')
