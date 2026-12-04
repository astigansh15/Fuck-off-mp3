"""Wu-Tang Clan tell their own story (HUMAN mode, group: 9 members, equal alternating lines, Shaolin backdrops).
Line timing comes from ../wu-human/lines.json (built from each member's recorded lines)."""
import cows  # first: lip sync / speaker hooks
import json, os
from batch2_common import *
from scenes_nwa import label, stamp
from scenes_wu import (sword, temple, vhs, tv, mini_fight, album_36, RZA, GZA, ODB, METH, RAE, GHOST, DECK, UGOD, MASTA,
                       O_RZA, O_GZA, O_ODB, O_METH, O_RAE, O_GHOST, O_DECK, O_UGOD, O_MASTA)
from scenes_rza import mountains, courtyard, lanterns, blossoms, coin_jar, ferry_island

PREFIX = 'gangstashorts_wu_human'
LOOP_BORDER = 'flush'
STYLE_25D = True
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#ffcc00', red='#d62828', black='#0b0b0b')
RED = '#d62828'
GOLD = '#ffcc00'
LY = 470
ORDER = ['RZA', 'GZA', 'ODB', 'METH', 'RAE', 'GHOST', 'DECK', 'UGOD', 'MASTA']
CAST = {'RZA': (RZA, O_RZA), 'GZA': (GZA, O_GZA), 'ODB': (ODB, O_ODB), 'METH': (METH, O_METH), 'RAE': (RAE, O_RAE),
        'GHOST': (GHOST, O_GHOST), 'DECK': (DECK, O_DECK), 'UGOD': (UGOD, O_UGOD), 'MASTA': (MASTA, O_MASTA)}
LINES = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'wu-human', 'lines.json')))

# (round, who) -> (backdrop, top label, sub label or None for a stamp, prop)
BEATS = {
    (0, 'RZA'): ('theater', "IT'S THE RZA", '42ND STREET KUNG FU FILMS', None),
    (0, 'GZA'): ('courtyard', 'GZA', 'THE GENIUS · RZA\'S COUSIN', None),
    (0, 'ODB'): ('courtyard', "OL' DIRTY BASTARD", '"NO FATHER TO MY STYLE"', None),
    (0, 'METH'): ('films', 'METHOD MAN', 'NAMED AFTER A 1979 KUNG FU FILM', None),
    (0, 'RAE'): ('courtyard', 'RAEKWON', 'THE CHEF · THE SLANG MASTER', None),
    (0, 'GHOST'): ('island', 'GHOSTFACE KILLAH', 'STAPLETON HOUSES', None),
    (0, 'DECK'): ('island', 'INSPECTAH DECK', 'NINE MEMBERS · ONE CLAN', None),
    (0, 'UGOD'): ('courtyard', 'U-GOD', 'LATE 1992: NEW NAMES', None),
    (0, 'MASTA'): ('courtyard', 'MASTA KILLA', 'THE LAST TO JOIN', None),
    (1, 'RZA'): ('courtyard', 'THE RULE', '$100 FOR A VERSE', 'jar'),
    (1, 'GZA'): ('night', 'DECEMBER 1992', '"PROTECT YA NECK"', None),
    (1, 'ODB'): ('night', 'THE VIDEO', 'LOW BUDGET · STREETS LOVED IT', 'cam'),
    (1, 'METH'): ('night', 'NOVEMBER 9, 1993', 'ENTER THE WU-TANG (36 CHAMBERS)', 'album'),
    (1, 'RAE'): ('studio', 'A TINY CHEAP STUDIO', 'UP TO 8 MEMBERS SQUEEZED IN', None),
    (1, 'GHOST'): ('studio', 'BATTLE FOR EVERY SPOT', None, None),
    (1, 'DECK'): ('studio', 'KUNG FU MOVIE LINES', '+ SWORDS IN THE BEAT', 'sword'),
    (1, 'UGOD'): ('courtyard', 'DEBUT: NO. 41 · PLATINUM BY 1995', None, 'disc'),
    (1, 'MASTA'): ('courtyard', '2022: LIBRARY OF CONGRESS', 'PRESERVED FOREVER', None),
}
SLANG = {(0, 'RZA'): ('PEACE, GOD', 'a greeting from the Five Percent Nation'),
         (0, 'RAE'): ('CREAM', '= money (Cash Rules Everything Around Me)'),
         (0, 'DECK'): ('SHAOLIN', '= Staten Island')}


def theater(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#1b263b'), (1, '#0b0b0b')])
    for k in range(5):
        fill_rrect(ctx, k * 230 - 30, 520, 200, 630, 4, '#2b2d42')
        fill_rrect(ctx, k * 230 - 10, 560, 160, 70, 4, '#111')
        text(ctx, ('KUNG FU', 'SHAOLIN', 'DOUBLE BILL', 'KUNG FU', 'TONIGHT')[k], k * 230 + 70, 595, 26, GOLD)
    rect(ctx, 0, 1150, W, H - 1150, '#2b2b2b')


def films(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#3d0b12'), (1, '#0b0b0b')])
    lanterns(ctx, t, 260)
    rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
    tv(ctx, 540, 820, 460, 320, t, mini_fight)


def night(ctx, t):
    mountains(ctx, t, 1150, ('#14213d', '#3d0b12', '#0b0b0b'))
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    lanterns(ctx, t)


def studio(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#2b2d42'), (1, '#0b0b0b')])
    studio_gear(ctx, t)
    lanterns(ctx, t, 260)


BG = {'theater': theater, 'films': films, 'night': night, 'studio': studio,
      'courtyard': lambda ctx, t: (courtyard(ctx, t), blossoms(ctx, t)),
      'island': lambda ctx, t: (ferry_island(ctx, t), blossoms(ctx, t))}


def slang_card(ctx, tg, t0, w, m):
    p = ease_out_back(clamp((tg - t0) / 0.3))
    ctx.save(); ctx.translate(540, LY + 190); ctx.scale(p, p)
    fill_rrect(ctx, -330, -62, 660, 124, 18, '#fdf0d5')
    rrect(ctx, -330, -62, 660, 124, 18); ctx.set_line_width(6); col(ctx, RED); ctx.stroke()
    fill_rrect(ctx, -330, -62, 150, 124, 18, RED)
    text(ctx, 'WU', -255, -18, 34, '#ffffff'); text(ctx, 'SLANG', -255, 20, 26, GOLD)
    text(ctx, w, 75, -20, fit_size(ctx, w, 460, 40), '#111111')
    text(ctx, m, 75, 24, fit_size(ctx, m, 460, 24), '#6a040f')
    ctx.restore()


LAYOUT = {
    'trio': [(250, 1640, 420), (540, 1665, 430), (830, 1640, 420)],
    'quad': [(170, 1620, 380), (400, 1650, 395), (680, 1650, 395), (910, 1620, 380)],
    'five': [(130, 1600, 345), (330, 1630, 360), (540, 1655, 372), (750, 1630, 360), (950, 1600, 345)],
    'all9': [(140, 1470, 290), (340, 1470, 290), (540, 1470, 290), (740, 1470, 290), (940, 1470, 290),
             (240, 1660, 340), (440, 1660, 340), (640, 1660, 340), (840, 1660, 340)],
}
NINE = ['GZA', 'ODB', 'METH', 'RAE', 'GHOST', 'RZA', 'DECK', 'UGOD', 'MASTA']
GROUPS = [
    dict(lines=[0, 1, 2], cast=['GZA', 'RZA', 'ODB'], lay='trio', bg='courtyard'),
    dict(lines=[3, 4, 5], cast=['METH', 'RAE', 'GHOST'], lay='trio', bg='films'),
    dict(lines=[6, 7, 8], cast=NINE, lay='all9', late='MASTA'),
    dict(lines=[9, 10, 11], cast=['RZA', 'GZA', 'ODB', 'METH'], lay='quad'),
    dict(lines=[12, 13, 14], cast=['ODB', 'METH', 'RAE', 'GHOST', 'DECK'], lay='five'),
    dict(lines=[15, 16, 17], cast=NINE, lay='all9', bg='courtyard'),
]
HAND = ['fistbump', 'tap', 'point']


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def make_group(gi, G):
    lines = [LINES[k] for k in G['lines']]
    g0, g1 = lines[0]['start'], lines[-1]['end']
    pos = dict(zip(G['cast'], LAYOUT[G['lay']]))

    def spk(tg):
        for ln in lines:
            if ln['start'] <= tg < ln['end']:
                return ln
        return lines[-1] if tg >= g1 else lines[0]

    def weight(who, tg):
        w = 0.0
        for ln in lines:
            if ln['who'] == who:
                w = max(w, smooth((tg - ln['start'] + 0.25) / 0.5) * smooth((ln['end'] + 0.25 - tg) / 0.5))
        return w

    def body(ctx, t, tg):
        ln = spk(tg)
        _, top, sub, prop = BEATS[(ln['round'], ln['who'])]
        BG[G.get('bg') or BEATS[(lines[0]['round'], lines[0]['who'])][0]](ctx, t)
        ls = tg - ln['start']
        if prop == 'jar':
            coin_jar(ctx, 900, 1000, int(clamp((ls - 2) / 2) * 8), t)
        elif prop == 'album':
            p = ease_out_back(clamp((ls - 1.5) / 0.5))
            if p > 0: album_36(ctx, 540, 830, 0.55 * p, t)
        elif prop == 'cam':
            fill_rrect(ctx, 820, 860, 180, 110, 14, '#111'); fill_ellipse(ctx, 830, 915, 46, 46, '#3a3a3a')
            fill_ellipse(ctx, 830, 915, 26, 26, '#1d3557'); fill_ellipse(ctx, 980, 875, 10, 10, RED if int(t * 2) % 2 else '#400')
        elif prop == 'disc':
            for r, c in ((110, '#e9ecef'), (72, '#adb5bd')):
                ctx.arc(860, 900, r, 0, 2 * PI); col(ctx, c); ctx.fill()
        elif prop == 'sword':
            sword(ctx, 860, 1140, 300, -0.2 + 0.1 * math.sin(t * 5), -1, glint=0.8)
        # handoff between the last speaker and the next one
        hand = None
        for k in range(len(lines) - 1):
            b = lines[k]['end']
            if b - 0.15 <= tg < b + 1.05:
                hand = (lines[k]['who'], lines[k + 1]['who'], HAND[(gi * 2 + k) % 3], math.sin(PI * clamp((tg - b + 0.15) / 1.2)))
        cur = ln['who']
        people = []
        for n in G['cast']:
            x, y, h = pos[n]
            if G.get('late') == n:        # comes in last: walks in from the right during his line
                p = smooth((tg - lines[-1]['start']) / 1.6)
                if p <= 0:
                    continue
                x = lerp(W + 150, x, p)
            wgt = weight(n, tg)
            y2 = y + 45 * wgt
            h2 = h * (1 + 0.28 * wgt)
            act, face, ex = 'stand', 'front', 'happy'
            sx = pos[cur][0]
            if n != cur:
                face = 'r' if sx > x + 5 else ('l' if sx < x - 5 else 'front')
            if hand and n in hand[:2]:
                a, bwho, kind, amp = hand
                other = bwho if n == a else a
                ox = pos[other][0]
                d = ox - x
                face = 'r' if d > 0 else 'l'
                gap = abs(d) - (150 if kind != 'point' else abs(d))
                x = x + math.copysign(max(0.0, gap) * (0.5 if kind == 'fistbump' else (1.0 if n == a else 0.0)), d) * amp * 0.85
                if n == a:
                    act = kind
                elif kind == 'fistbump':
                    act = 'fistbump'
                ex = 'cheer' if kind == 'fistbump' else 'happy'
            if G.get('late') == n and tg < lines[-1]['start'] + 1.6:
                act, face = 'walk', 'l'
            people.append((y2, n, x, h2, act, face, ex))
        for y2, n, x, h2, act, face, ex in sorted(people):
            P, O = CAST[n]
            draw_person(ctx, P, O, x, y2, h2, face, t, act, ex, phase=ORDER.index(n) * 0.37)
        if sub is None:
            stamp(ctx, top, tg, ln['start'], y=LY, size=58, red=())
        else:
            label(ctx, top, sub, tg, ln['start'], y=LY)
        sl = SLANG.get((ln['round'], ln['who']))
        if sl and ls < 4.0:
            slang_card(ctx, tg, ln['start'] + 0.2, *sl)

    def fn(ctx, t, tg):
        # whip-pan transition: slide in from the right, slide out to the left, with speed streaks
        din = 1 - smooth((tg - g0) / 0.38) if gi > 0 else 0.0
        dout = smooth((tg - (g1 - 0.28)) / 0.28)
        dx = W * din - W * dout
        if abs(dx) > 1:
            rect(ctx, 0, 0, W, H, '#0b0b0b')
        ctx.save(); ctx.translate(dx, 0)
        body(ctx, t, tg)
        ctx.restore()
        if abs(dx) > 1:
            a = min(1.0, abs(dx) / (W * 0.3))
            rng = random.Random(int(tg * 30))
            for _ in range(26):
                y = rng.uniform(250, 1750); L = rng.uniform(200, 700)
                rect(ctx, rng.uniform(-200, W), y, L, rng.uniform(3, 10), rng.choice((GOLD, RED, '#ffffff')), 0.55 * a)
    return fn, g0, g1


def s_outro(ctx, t, tg):
    mountains(ctx, t, 1150, ('#240046', '#3c096c', '#0b0b0b'))
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    lanterns(ctx, t)
    particles(ctx, t, n=20, seed=53, c=GOLD, a=0.35)
    outro_lines(ctx, t, GOLD, RED)


SLIDES = []
for gi, G in enumerate(GROUPS):
    fn, g0, g1 = make_group(gi, G)
    SLIDES.append(dict(name=f"{gi + 1:02d}_wu_{gi + 1}", title='WU-TANG CLAN' if gi < 3 else ('THE RECORD' if gi < 5 else 'THE LEGACY'),
                       start=g0, end=g1 + (0.1 if gi == len(GROUPS) - 1 else 0.0), fn=fn, trivia=(gi == 0)))
SLIDES.append(dict(name=f"{len(GROUPS) + 1:02d}_stay_tuned", title='STAY TUNED', start=SLIDES[-1]['end'], end=SLIDES[-1]['end'] + 6.5, fn=s_outro))
