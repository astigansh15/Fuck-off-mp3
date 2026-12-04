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


def make_scene(ln):
    who, rnd = ln['who'], ln['round']
    bg, top, sub, prop = BEATS[(rnd, who)]
    i = ORDER.index(who)
    nb = [ORDER[(i - 1) % 9], ORDER[(i + 1) % 9]]

    def fn(ctx, t, tg):
        BG[bg](ctx, t)
        if prop == 'jar':
            coin_jar(ctx, 900, 1060, int(clamp((tg - ln['start'] - 2) / 2) * 8), t)
        elif prop == 'album':
            p = ease_out_back(clamp((tg - ln['start'] - 1.5) / 0.5))
            if p > 0: album_36(ctx, 540, 880, 0.62 * p, t)
        elif prop == 'cam':
            fill_rrect(ctx, 820, 900, 180, 110, 14, '#111'); fill_ellipse(ctx, 830, 955, 46, 46, '#3a3a3a')
            fill_ellipse(ctx, 830, 955, 26, 26, '#1d3557'); fill_ellipse(ctx, 980, 915, 10, 10, RED if int(t * 2) % 2 else '#400')
        elif prop == 'disc':
            for r, c in ((110, '#e9ecef'), (72, '#adb5bd')):
                ctx.arc(860, 930, r, 0, 2 * PI); col(ctx, c); ctx.fill()
        # listeners (smaller, behind), then the speaker
        for k, n in enumerate(nb):
            P, O = CAST[n]
            draw_person(ctx, P, O, (140, 940)[k], 1520, 340, 'r' if k == 0 else 'l', t, 'stand', 'happy', phase=k * 0.5)
        if prop == 'sword':
            sword(ctx, 860, 1180, 300, -0.2 + 0.1 * math.sin(t * 5), -1, glint=0.8)
        P, O = CAST[who]
        draw_person(ctx, P, O, 540, 1690, 520, 'front', t, 'stand', 'serious', phase=0.2)
        if sub is None:
            stamp(ctx, top, tg, ln['start'], y=LY, size=58, red=())
        else:
            label(ctx, top, sub, tg, ln['start'], y=LY)
        sl = SLANG.get((rnd, who))
        if sl:
            slang_card(ctx, tg, ln['start'] + 0.2, *sl)
    return fn


def s_outro(ctx, t, tg):
    mountains(ctx, t, 1150, ('#240046', '#3c096c', '#0b0b0b'))
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    lanterns(ctx, t)
    particles(ctx, t, n=20, seed=53, c=GOLD, a=0.35)
    outro_lines(ctx, t, GOLD, RED)


SLIDES = []
for j, ln in enumerate(LINES):
    SLIDES.append(dict(name=f"{j + 1:02d}_{ln['who'].lower()}_{ln['round'] + 1}", title='WU-TANG CLAN' if ln['round'] == 0 else ('THE RECORD' if j < 16 else 'THE LEGACY'),
                       start=ln['start'], end=ln['end'], fn=make_scene(ln), trivia=(j == 0)))
SLIDES[-1]['end'] = LINES[-1]['end'] + 0.1
SLIDES.append(dict(name=f"{len(LINES) + 1:02d}_stay_tuned", title='STAY TUNED', start=SLIDES[-1]['end'], end=SLIDES[-1]['end'] + 6.5, fn=s_outro))
