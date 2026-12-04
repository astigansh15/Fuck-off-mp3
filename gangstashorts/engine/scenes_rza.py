"""Scenes for: RZA builds the Wu-Tang Clan (first-person, SHAOLIN WORLD + dog characters).
Facts from the researched wu-kungfu script: born Brooklyn 1969; Staten Island renamed 'Shaolin'; kung fu film obsession
(36th Chamber of Shaolin, Five Deadly Venoms); 1992 clan with cousins GZA and ODB, nine members, new names, RZA = the abbot;
$100 per verse rule to fund 'Protect Ya Neck' (Dec 1992); 'Enter the Wu-Tang (36 Chambers)' Nov 9 1993, tiny cheap studio,
members battled for verses, kung fu dialogue samples; platinum by 1995; Library of Congress National Recording Registry 2022."""
import cows  # must come first
from batch2_common import *
from scenes_nwa import label, stamp
from scenes_wu import (sword, temple, vhs, tv, mini_fight, album_36, MONK, O_MONK, SWORD, O_SWORD,
                       RZA, GZA, ODB, METH, RAE, GHOST, DECK, UGOD, MASTA)

PREFIX = 'gangstashorts_rza_shaolin'
LOOP_BORDER = 'flush'
STYLE_25D = True
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#ffcc00', red='#d62828', black='#0b0b0b')
RED = '#d62828'
GOLD = '#ffcc00'
PURPLE = '#c77dff'
LY = 470


def robe(tag, c, sash='#111111'):
    return O_(shirt=c, pants=sash, shoes='#1b1b1b', sleeves='long', collar=True, tag=tag)


O_RZA = robe('RZA', '#ffcc00')
CLAN = [(GZA, robe('GZA', '#3a3a3a')), (ODB, robe("OL' DIRTY", '#9d0208')), (METH, robe('METHOD MAN', '#1d3557')),
        (RAE, robe('RAEKWON', '#2d6a4f')), (GHOST, robe('GHOSTFACE', '#e85d04')), (DECK, robe('INSPECTAH DECK', '#495057')),
        (UGOD, robe('U-GOD', '#6a040f')), (MASTA, robe('MASTA KILLA', '#3d2b1f'))]


# ---------------------------------------------------------------- Shaolin world backdrops
def mountains(ctx, t, y=1150, sky=('#ffb703', '#fb8500', '#9d0208')):
    vgrad(ctx, 0, 0, W, y, [(0, sky[0]), (0.55, sky[1]), (1, sky[2])])
    ctx.arc(760, 520, 120, 0, 2 * PI); col(ctx, '#fff3c4', 0.85); ctx.fill()
    for k, (c, base, amp, seed) in enumerate((('#6a4c93', 820, 260, 1), ('#4a3470', 950, 200, 2), ('#2e1f47', 1060, 150, 3))):
        rng = random.Random(seed)
        ctx.move_to(0, y)
        x = 0
        ctx.line_to(0, base)
        while x < W + 120:
            x += rng.randint(110, 200)
            ctx.line_to(x - 60, base - amp * rng.uniform(0.5, 1.0))
            ctx.line_to(x, base - amp * rng.uniform(0.0, 0.3))
        ctx.line_to(W, y); ctx.close_path(); col(ctx, c); ctx.fill()
    for k in range(3):   # drifting mist
        x = (t * 18 + k * 400) % (W + 600) - 300
        fill_ellipse(ctx, x, 960 + k * 50, 320, 40, '#ffffff', 0.18)


def blossoms(ctx, t, n=18, seed=7):
    rng = random.Random(seed)
    for _ in range(n):
        x0, sp, ph = rng.uniform(0, W), rng.uniform(40, 90), rng.uniform(0, 10)
        y = (t * sp + ph * 120) % 1500 + 200
        x = x0 + 40 * math.sin(t * 1.3 + ph)
        fill_ellipse(ctx, x, y, 9, 6, '#ffafcc', 0.85)


def lanterns(ctx, t, y=300, xs=(170, 910)):
    for k, x in enumerate(xs):
        sw = 0.06 * math.sin(t * 1.6 + k)
        ctx.save(); ctx.translate(x, y); ctx.rotate(sw)
        line(ctx, 0, 0, 0, 70, 3, '#3d2b1f')
        fill_ellipse(ctx, 0, 130, 56, 66, '#d62828')
        radial_glow(ctx, 0, 130, 110, '#ffb703', 0.35)
        rect(ctx, -30, 62, 60, 12, GOLD); rect(ctx, -30, 186, 60, 12, GOLD)
        ctx.restore()


def courtyard(ctx, t, y=1150):
    mountains(ctx, t, y)
    temple(ctx, 540, y, 1.15)
    rect(ctx, 0, y, W, H - y, '#a68a64')
    for k in range(7):
        rect(ctx, k * 170 - 20, y + 40 + (k % 2) * 160, 150, 120, '#b89b72', 0.6)
    rect(ctx, 0, y, W, 12, '#6f4518')
    lanterns(ctx, t)


def ferry_island(ctx, t):
    mountains(ctx, t, 1150, ('#8ecae6', '#ffb703', '#fb8500'))
    rect(ctx, 0, 1150, W, H - 1150, '#3a6ea5')
    for k in range(5):
        x = (t * 30 + k * 260) % (W + 200) - 100
        rect(ctx, x, 1200 + k * 60, 120, 6, '#cfe8ff', 0.6)
    poly(ctx, [(0, 1150), (420, 1150), (380, 1110), (60, 1080)], '#2d6a4f')
    temple(ctx, 230, 1110, 0.55)


# ---------------------------------------------------------------- scenes
def s_intro(ctx, t, tg):
    if tg < 6.0:
        vgrad(ctx, 0, 0, W, H, [(0, '#1b263b'), (1, '#0b0b0b')])
        for k in range(9):
            hgt = 200 + (k * 73) % 260
            rect(ctx, k * 125 - 10, 1150 - hgt, 110, hgt, '#2b2d42')
            for r in range(hgt // 60):
                rect(ctx, k * 125 + 20, 1150 - hgt + 20 + r * 58, 22, 26, '#ffd166', 0.6)
        rect(ctx, 0, 1150, W, H - 1150, '#2b2b2b')
    else:
        ferry_island(ctx, t)
        blossoms(ctx, t)
    draw_person(ctx, RZA, O_RZA, 560, 1660, 560, 'front', t, 'stand', 'serious' if tg < 6.0 else 'smirk', phase=0.2)
    if tg < 3.5:
        label(ctx, "IT'S THE RZA", 'ROBERT DIGGS', tg, 0.0, y=LY)
    elif tg < 6.0:
        label(ctx, 'BROOKLYN', '1969', tg, 3.5, y=LY)
    else:
        label(ctx, 'STATEN ISLAND', 'A.K.A. SHAOLIN LAND', tg, 6.0, y=LY)


def s_films(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3d0b12'), (1, '#0b0b0b')])
    lanterns(ctx, t, 260)
    rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
    tv(ctx, 330, 860, 440, 330, t, mini_fight)
    if tg > 12.5:
        vhs(ctx, 790, 840, 1.0, 'THE 36TH CHAMBER', '#d62828')
    if tg > 14.6:
        vhs(ctx, 930, 900, 0.9, 'FIVE DEADLY VENOMS', '#2d6a4f')
    draw_person(ctx, RZA, O_RZA, 600, 1680, 560, 'front', t, 'stand', 'happy', phase=0.2)
    if tg < 12.5:
        label(ctx, 'AS A KID', 'OBSESSED WITH KUNG FU FILMS', tg, 8.6, y=LY)
    elif tg < 16.3:
        label(ctx, 'HIS FAVORITES', '36TH CHAMBER · FIVE DEADLY VENOMS', tg, 12.5, y=LY)
    else:
        stamp(ctx, 'OVER AND OVER', tg, 16.3, y=LY, size=80, red=())


def s_clan(ctx, t, tg):
    courtyard(ctx, t)
    blossoms(ctx, t, seed=3)
    n = 2 if tg < 26.2 else 8
    pos = [(160, 1560), (920, 1560), (290, 1500), (790, 1500), (110, 1450), (970, 1450), (400, 1440), (680, 1440)]
    for k in range(n):
        P, O = CLAN[k]
        x, y = pos[k]
        draw_person(ctx, P, O, x, y, 340, 'front', t, 'guard' if k % 2 else 'stand', 'serious', phase=k * 0.3)
    draw_person(ctx, RZA, O_RZA, 540, 1690, 560, 'front', t, 'stand', 'serious' if tg < 31.5 else 'smirk', phase=0.2)
    if tg < 26.2:
        label(ctx, '1992', 'WITH COUSINS GZA + OL\' DIRTY', tg, 19.9, y=LY)
    elif tg < 29.4:
        label(ctx, 'NINE BROTHERS', 'LIKE A KUNG FU SCHOOL', tg, 26.2, y=LY)
    elif tg < 32.4:
        label(ctx, 'EVERYBODY TAKES', 'A NEW NAME', tg, 29.4, y=LY)
    else:
        stamp(ctx, 'RZA = THE ABBOT', tg, 32.4, y=LY, size=76, red=())


def coin_jar(ctx, x, y, n, t):
    fill_rrect(ctx, x - 90, y - 150, 180, 170, 30, '#cfe8ff', 0.45)
    for k in range(n):
        rect(ctx, x - 70 + (k % 3) * 46, y - 10 - (k // 3) * 26, 42, 22, '#2d6a4f')
        text(ctx, '$100', x - 49 + (k % 3) * 46, y + 1 - (k // 3) * 26, 12, '#d8f3dc')
    rrect(ctx, x - 90, y - 150, 180, 170, 30); ctx.set_line_width(4); col(ctx, '#ffffff', 0.7); ctx.stroke()


def s_neck(ctx, t, tg):
    courtyard(ctx, t)
    n = int(clamp((tg - 43.2) / 1.4) * 8)
    coin_jar(ctx, 860, 1060, n, t)
    for k in (0, 1):
        P, O = CLAN[k + 2]
        draw_person(ctx, P, O, 140 + k * 140, 1560, 340, 'r', t, 'stand', 'happy', phase=k)
    draw_person(ctx, RZA, O_RZA, 560, 1690, 560, 'front', t, 'stand', 'serious', phase=0.2)
    if tg < 36.9:
        label(ctx, 'NO CREAM', 'FOR A FIRST RECORD', tg, 33.9, y=LY)
    elif tg < 39.3:
        label(ctx, 'C.R.E.A.M.', 'CASH RULES EVERYTHING AROUND ME', tg, 36.9, y=LY)
    elif tg < 43.2:
        label(ctx, 'THE RULE', 'WANT A VERSE ON THE SINGLE?', tg, 39.3, y=LY)
    elif tg < 44.6:
        stamp(ctx, 'PAY $100', tg, 43.2, y=LY, size=96, red=(-1,))
    else:
        label(ctx, 'DECEMBER 1992', '"PROTECT YA NECK"', tg, 44.6, y=LY)


def s_album(ctx, t, tg):
    mountains(ctx, t, 1150, ('#14213d', '#3d0b12', '#0b0b0b'))
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    if tg > 50.0:
        particles(ctx, t, n=26, seed=4, c='#ff4d6d', a=0.4)
    p = ease_out_back(clamp((tg - 52.3) / 0.5))
    if tg > 52.3:
        album_36(ctx, 540, 860, 0.8 * p, t)
    draw_person(ctx, RZA, O_RZA, 820, 1680, 520, 'l', t, 'stand', 'happy', phase=0.2)
    if tg < 50.0:
        label(ctx, 'NOVEMBER 1993', 'THE ALBUM', tg, 46.5, y=LY)
    elif tg < 52.3:
        stamp(ctx, 'BRING DA RUCKUS', tg, 50.0, y=LY, size=72, red=(-1,))
    else:
        label(ctx, 'ENTER THE WU-TANG', '(36 CHAMBERS)', tg, 52.3, y=LY)


def s_studio(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#2b2d42'), (1, '#0b0b0b')])
    studio_gear(ctx, t)
    lanterns(ctx, t, 260)
    for k in range(5):
        P, O = CLAN[k]
        on = k == (int(tg) % 5)
        draw_person(ctx, P, O, 110 + k * 215, 1500 + (k % 2) * 40, 330, 'front', t, 'mic' if on else 'stand',
                    'angry' if on else 'serious', phase=k * 0.3)
    if tg > 64.2:
        sword(ctx, 900, 1660, 420, -0.6 + 0.15 * math.sin(t * 5), -1, glint=0.9)
    draw_person(ctx, RZA, O_RZA, 540, 1700, 560, 'front', t, 'stand', 'smirk' if tg > 65.7 else 'serious', phase=0.2)
    if tg < 59.5:
        label(ctx, 'A TINY CHEAP STUDIO', 'EIGHT MEMBERS SQUEEZED IN', tg, 55.6, y=LY)
    elif tg < 61.8:
        stamp(ctx, 'BATTLE FOR EVERY VERSE', tg, 59.5, y=LY, size=60, red=(-1,))
    elif tg < 65.7:
        label(ctx, 'KUNG FU MOVIE LINES', '+ SWORDS IN THE BEAT', tg, 61.8, y=LY)
    else:
        stamp(ctx, 'RAW.', tg, 65.7, y=LY, size=110, red=(-1,))


def s_legacy(ctx, t, tg):
    courtyard(ctx, t)
    blossoms(ctx, t, seed=9)
    if tg < 69.4:
        p = ease_out_back(clamp((tg - 67.3) / 0.4))
        ctx.save(); ctx.translate(840, 930); ctx.scale(p, p)
        for r, c in ((120, '#e9ecef'), (80, '#adb5bd')):
            ctx.arc(0, 0, r, 0, 2 * PI); col(ctx, c); ctx.fill()
        ctx.arc(0, 0, 18, 0, 2 * PI); col(ctx, '#111'); ctx.fill()
        ctx.restore()
    draw_person(ctx, RZA, O_RZA, 470, 1690, 560, 'front', t, 'stand', 'happy', phase=0.2)
    if tg < 69.4:
        label(ctx, 'BY 1995', 'PLATINUM', tg, 67.2, y=LY)
    elif tg < 72.0:
        label(ctx, '2022: LIBRARY OF CONGRESS', 'NATIONAL RECORDING REGISTRY', tg, 69.4, y=LY)
    else:
        stamp(ctx, 'PRESERVED FOREVER', tg, 72.0, y=LY, size=72, red=())


def s_styles(ctx, t, tg):
    mountains(ctx, t)
    rect(ctx, 0, 1150, W, H - 1150, '#a68a64')
    blossoms(ctx, t, n=24, seed=12)
    draw_person(ctx, MONK, O_MONK, 170, 1560, 380, 'r', t, 'guard', 'serious', phase=0.1)
    draw_person(ctx, SWORD, O_SWORD, 910, 1560, 380, 'l', t, 'guard', 'serious', phase=0.6)
    sword(ctx, 910, 1560, 380, -0.4, -1, glint=0.6)
    draw_person(ctx, RZA, O_RZA, 540, 1690, 560, 'front', t, 'stand', 'smirk', phase=0.2)
    if tg < 75.4:
        label(ctx, 'SHAOLIN FISTS', '', tg, 73.9, y=LY)
    elif tg < 76.8:
        label(ctx, 'WU-TANG SWORDS', '', tg, 75.4, y=LY)
    else:
        stamp(ctx, 'TWO STYLES. ONE TEAM.', tg, 76.8, y=LY, size=64, red=())


def s_outro(ctx, t, tg):
    mountains(ctx, t, 1150, ('#240046', '#3c096c', '#0b0b0b'))
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    lanterns(ctx, t)
    particles(ctx, t, n=20, seed=53, c=GOLD, a=0.35)
    outro_lines(ctx, t, GOLD, RED)


# Wu-Tang slang cards (word + meaning), shown while he says it
SLANG = [(0.0, 3.4, 'PEACE, GOD', 'a greeting from the Five Percent Nation'),
         (6.0, 8.6, 'SHAOLIN LAND', '= Staten Island'),
         (17.9, 19.9, 'SCIENCE', '= knowledge'),
         (34.4, 36.9, 'CREAM', '= money'),
         (50.0, 52.3, 'BRING DA RUCKUS', '= bring chaos, trouble, noise')]


def slang_card(ctx, tg):
    for s0, s1, w, m in SLANG:
        if s0 <= tg < s1:
            p = ease_out_back(clamp((tg - s0) / 0.3))
            ctx.save(); ctx.translate(540, LY + 190); ctx.scale(p, p)
            fill_rrect(ctx, -330, -62, 660, 124, 18, '#fdf0d5')
            rrect(ctx, -330, -62, 660, 124, 18); ctx.set_line_width(6); col(ctx, RED); ctx.stroke()
            fill_rrect(ctx, -330, -62, 150, 124, 18, RED)
            text(ctx, 'WU', -255, -18, 34, '#ffffff'); text(ctx, 'SLANG', -255, 20, 26, GOLD)
            text(ctx, w, 75, -20, fit_size(ctx, w, 460, 40), '#111111')
            text(ctx, m, 75, 24, fit_size(ctx, m, 460, 24), '#6a040f')
            ctx.restore()


def _with_slang(fn):
    def g(ctx, t, tg):
        fn(ctx, t, tg)
        slang_card(ctx, tg)
    return g


SLIDES = [
    dict(name='01_its_the_rza', title='SHAOLIN', start=0.0, end=8.6, fn=_with_slang(s_intro), trivia=True),
    dict(name='02_kung_fu_films', title='KUNG FU FILMS', start=8.6, end=19.9, fn=_with_slang(s_films)),
    dict(name='03_the_clan', title='THE CLAN', start=19.9, end=33.9, fn=_with_slang(s_clan)),
    dict(name='04_100_dollars', title='$100 A VERSE', start=33.9, end=46.5, fn=_with_slang(s_neck)),
    dict(name='05_36_chambers', title='36 CHAMBERS', start=46.5, end=55.6, fn=_with_slang(s_album)),
    dict(name='06_the_studio', title='THE STUDIO', start=55.6, end=67.2, fn=s_studio),
    dict(name='07_forever', title='FOREVER', start=67.2, end=73.9, fn=s_legacy),
    dict(name='08_two_styles', title='TWO STYLES', start=73.9, end=79.9, fn=s_styles),
    dict(name='09_stay_tuned', title='STAY TUNED', start=79.9, end=86.0, fn=s_outro),
]
