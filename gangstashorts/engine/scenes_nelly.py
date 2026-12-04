"""Scenes for: How Nelly got discovered (first-person, DOG WORLD).
Nelly (publicly documented Black, St. Louis) = glowing purple dog with his signature band-aid.
Facts: born Austin TX, raised St. Louis; St. Lunatics formed in University City; local hit 'Gimme What U Got';
labels didn't bite, the group agreed Nelly would go solo first; signed by Universal A&R Kevin Law (1999), who said
label feedback was negative at first; Country Grammar (June 27, 2000) hit No. 1 and sold over 10 million (Diamond);
the St. Lunatics followed him to Universal."""
import cows  # must come first
from cows import cow_from_skin
from batch2_common import *
from scenes_nwa import label, stamp, night_city
import props3d as P3

PREFIX = 'gangstashorts_nelly_dog'
LOOP_BORDER = 'flush'
STYLE_25D = True
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#f2c14e', red='#e63946', black='#0b0b0b')
RED = '#e63946'
GOLD = '#f2c14e'
PURPLE = '#c77dff'
LY = 470

NELLY = Person('#5a3825', 'cornrows', '#0d0907', facial=None, build=1.0)
NELLY.bandaid = True
O_NELLY = O_(shirt='#f1faee', pants='#7aa6d6', shoes='#f1faee', tag='NELLY', chain='gold', jersey='1')
O_NELLY_JERSEY = O_(shirt='#c1121f', pants='#f1faee', shoes='#f1faee', tag='NELLY', chain='gold', jersey='01')
CREW = [Person('#6b4423', 'fade', '#111111', build=1.0), Person('#8d5524', 'cornrows', '#111111', build=1.05),
        Person('#4a2c1a', 'short', '#111111', build=1.1), Person('#a0673f', 'waves', '#111111', build=0.95),
        Person('#5c3a21', 'bald', '#111111', facial='goatee', build=1.1)]
O_CREW = [O_(shirt=c, pants='#1d1d1d', shoes='#f1faee', tag='ST. LUNATICS') for c in
          ('#ffbe0b', '#3a86ff', '#2d6a4f', '#ff006e', '#8338ec')]
EXEC = Person('#f1c27d', 'short', '#4a3a2a', glasses=True, build=1.05)
O_EXEC = O_(shirt='#ffffff', jacket='#1d3557', pants='#1d3557', shoes='#111111', tie='#e63946', tag='A&R')
EXEC2 = Person('#e0ac69', 'gray_short', '#9a9a9a', build=1.1, age=1)
O_EXEC2 = O_(shirt='#ffffff', jacket='#343a40', pants='#343a40', shoes='#111111', tie='#495057', tag='LABEL')


def arch(ctx, x, y, s, c='#dfe6ee'):
    """the Gateway Arch (St. Louis)"""
    ctx.save(); ctx.translate(x, y)
    for w, cc in ((s * 0.11, shade(c, 0.75)), (s * 0.07, c)):
        ctx.move_to(-s * 0.5, 0)
        ctx.curve_to(-s * 0.42, -s * 1.25, s * 0.42, -s * 1.25, s * 0.5, 0)
        ctx.set_line_width(w); col(ctx, cc); ctx.stroke()
    ctx.restore()


def stl_skyline(ctx, t, y=1150, night=False):
    P3.sky(ctx, t, 'night' if night else 'sunset', y)
    arch(ctx, 540, y - 20, 760, '#f8f9fa' if not night else '#adb5bd')
    rng = random.Random(4)
    x = -20
    while x < W:
        w = rng.randint(70, 140); h = rng.randint(120, 330)
        if 330 < x < 700:
            h = int(h * 0.6)
        rect(ctx, x, y - h, w, h, '#2b2d42' if not night else '#1b263b', 0.92)
        for r in range(h // 50):
            for c in range(w // 40):
                if rng.random() < 0.5:
                    rect(ctx, x + 12 + c * 38, y - h + 18 + r * 48, 16, 22, '#ffd166', 0.7)
        x += w + 8


def street_floor(ctx, y=1150):
    rect(ctx, 0, y, W, H - y, '#3a3a3a')
    rect(ctx, 0, y, W, 14, '#6c757d')
    for k in range(6):
        rect(ctx, 40 + k * 190, y + 330, 110, 12, '#f2c14e', 0.8)


def s_intro(ctx, t, tg):
    stl_skyline(ctx, t)
    street_floor(ctx)
    draw_person(ctx, NELLY, O_NELLY, 540, 1660, 560, 'front', t, 'stand', 'happy', phase=0.2)
    if tg < 4.5:
        label(ctx, "IT'S NELLY", 'CORNELL HAYNES JR.', tg, 0.0, y=LY)
    else:
        label(ctx, 'BORN IN AUSTIN, TEXAS', 'RAISED IN ST. LOUIS', tg, 4.5, y=LY)


def school(ctx, t):
    P3.sky(ctx, t, 'day', 1150)
    fill_rrect(ctx, 120, 560, 840, 590, 6, '#bc6c25')
    for r in range(3):
        for c in range(6):
            rect(ctx, 170 + c * 132, 640 + r * 150, 80, 100, '#cfe8ff', 0.95)
    fill_rrect(ctx, 250, 590, 580, 60, 10, '#111')
    text(ctx, 'UNIVERSITY CITY', 540, 620, 38, GOLD)
    rect(ctx, 0, 1150, W, H - 1150, '#8ac926'); rect(ctx, 0, 1150, W, 10, '#6a994e')


def s_group(ctx, t, tg):
    school(ctx, t)
    xs = (130, 290, 790, 950, 210)
    for k in range(4):
        draw_person(ctx, CREW[k], O_CREW[k], xs[k], 1560 + (k % 2) * 30, 380, 'front', t, 'clap' if tg > 12.6 else 'stand',
                    'happy', phase=k * 0.4)
    draw_person(ctx, NELLY, O_NELLY, 540, 1680, 560, 'front', t, 'stand', 'happy', phase=0.2)
    if tg < 12.9:
        label(ctx, 'THE 1990s', 'NELLY + HIS CHILDHOOD FRIENDS', tg, 8.9, y=LY)
    else:
        stamp(ctx, 'THE ST. LUNATICS', tg, 12.9, y=LY, size=80, red=())


def radio_tower(ctx, x, y, h, t):
    for k in (-1, 1):
        ctx.move_to(x, y - h); ctx.line_to(x + k * h * 0.18, y)
        ctx.set_line_width(8); col(ctx, '#e63946'); ctx.stroke()
    for j in range(1, 6):
        yy = y - h * j / 6; dx = h * 0.18 * (1 - j / 6)
        ctx.move_to(x - dx, yy); ctx.line_to(x + dx, yy); ctx.set_line_width(5); col(ctx, '#f8f9fa'); ctx.stroke()
    for j in range(3):
        r = ((t * 120 + j * 70) % 210)
        ctx.arc(x, y - h, 20 + r, -2.4, -0.7); ctx.set_line_width(6); col(ctx, GOLD, 1 - r / 210); ctx.stroke()


def s_record(ctx, t, tg):
    stl_skyline(ctx, t, night=True)
    street_floor(ctx)
    radio_tower(ctx, 900, 1150, 520, t)
    if tg > 17.3:
        crowd_backs(ctx, t, 7, y0=1760, rows=1, n=5, h=420)
    draw_person(ctx, NELLY, O_NELLY, 520, 1640, 560, 'front', t, 'mic', 'cheer' if tg > 17.3 else 'happy', phase=0.2)
    if tg < 17.3:
        label(ctx, 'THEIR LOCAL RECORD', '"GIMME WHAT U GOT"', tg, 14.6, y=LY)
    else:
        label(ctx, 'ST. LOUIS RADIO', 'PLAYS IT EVERYWHERE', tg, 17.3, y=LY)


def phone(ctx, x, y, s, t, ring=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    fill_rrect(ctx, -60, -110, 120, 220, 18, '#111')
    fill_rrect(ctx, -50, -95, 100, 180, 8, '#1b263b')
    text(ctx, '0', 0, -20, 70, '#adb5bd')
    text(ctx, 'CALLS', 0, 40, 24, '#adb5bd')
    ctx.restore()


def s_nocall(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#2b2d42'), (1, '#0b0b0b')])
    particles(ctx, t, n=14, seed=5, c='#ffffff', a=0.15)
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    fill_rrect(ctx, 640, 1080, 360, 26, 6, '#6f4518')
    phone(ctx, 820, 960, 0.9, t)
    draw_person(ctx, NELLY, O_NELLY, 400, 1660, 560, 'r', t, 'stand', 'sad' if tg > 22.5 else 'worried', phase=0.2)
    if tg < 22.5:
        label(ctx, 'THE BIG LABELS?', '', tg, 20.9, y=LY)
    else:
        stamp(ctx, 'NOBODY CALLED', tg, 22.5, y=LY, size=86, red=(-1,))


def s_solo(ctx, t, tg):
    school(ctx, t)
    xs = (150, 300, 780, 930)
    for k in range(4):
        act = 'point' if (k in (1, 2) and tg > 26.5) else 'stand'
        draw_person(ctx, CREW[k], O_CREW[k], xs[k], 1580 + (k % 2) * 30, 400, 'r' if k < 2 else 'l', t, act,
                    'happy' if tg > 28.6 else 'serious', phase=k * 0.4, talk=26.3 < tg < 28.4)
    draw_person(ctx, NELLY, O_NELLY, 540, 1690, 560, 'front', t, 'stand', 'serious' if tg < 28.6 else 'happy', phase=0.2)
    if tg < 28.6:
        label(ctx, 'THE CREW DECIDES', '"NELL, YOU GO FIRST"', tg, 24.6, y=LY)
    else:
        label(ctx, 'GO SOLO...', '...THEN COME BACK FOR US', tg, 28.6, y=LY)


def office(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#e9ecef'), (1, '#ced4da')])
    for k in range(3):
        fill_rrect(ctx, 90 + k * 320, 560, 260, 380, 6, '#a8dadc')
        rect(ctx, 90 + k * 320 + 128, 560, 6, 380, '#f8f9fa')
    for k in range(2):
        ctx.arc(250 + k * 580, 1000, 52, 0, 2 * PI); col(ctx, GOLD); ctx.fill()
        ctx.arc(250 + k * 580, 1000, 18, 0, 2 * PI); col(ctx, '#111'); ctx.fill()
    rect(ctx, 0, 1150, W, H - 1150, '#6d4c41')
    rect(ctx, 0, 1150, W, 10, '#4e342e')


def s_universal(ctx, t, tg):
    office(ctx, t)
    neg = tg > 37.1
    draw_person(ctx, EXEC, O_EXEC, 170, 1600, 470, 'r', t, 'point' if tg < 37.1 else 'stand', 'happy', phase=0.3,
                talk=33.5 < tg < 36.4)
    if neg:
        draw_person(ctx, EXEC2, O_EXEC2, 920, 1600, 470, 'l', t, 'shrug' if tg > 40 else 'stand', 'serious', phase=0.6)
    draw_person(ctx, NELLY, O_NELLY, 560, 1680, 560, 'front', t, 'stand', 'worried' if neg else 'happy', phase=0.2)
    if tg < 33.5:
        label(ctx, '1999', 'A LABEL TAKES A SHOT', tg, 31.5, y=LY)
    elif tg < 37.1:
        label(ctx, 'UNIVERSAL A&R', 'KEVIN LAW SIGNS HIM', tg, 33.5, y=LY)
    elif tg < 41.4:
        label(ctx, 'LAW LATER SAID', 'THE LABEL WAS UNSURE AT FIRST', tg, 37.1, y=LY)
    else:
        stamp(ctx, '"REAL NEGATIVE"', tg, 41.4, y=LY, size=80, red=(-1,))


def plaque(ctx, x, y, s, t, title):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    fill_rrect(ctx, -150, -190, 300, 380, 12, '#111')
    fill_rrect(ctx, -135, -175, 270, 350, 8, '#1b1b1b')
    for r, c in ((95, '#e9ecef'), (60, '#adb5bd')):
        ctx.arc(0, -40, r, 0, 2 * PI); col(ctx, c); ctx.fill()
    ctx.arc(0, -40, 16, 0, 2 * PI); col(ctx, '#111'); ctx.fill()
    text(ctx, title, 0, 110, 30, '#e9ecef')
    text(ctx, 'DIAMOND', 0, 148, 24, GOLD)
    ctx.restore()
    sparkle(ctx, x + 100 * s, y - 150 * s, 26 * s, '#ffffff', 0.5 + 0.5 * math.sin(t * 6))


def s_grammar(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3c096c'), (1, '#0b0b0b')])
    moving_beams(ctx, t, n=4, top=240, bottom=1500, a=0.1)
    particles(ctx, t, n=22, seed=11, c=GOLD, a=0.4)
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    if tg > 49.2:
        plaque(ctx, 860, 930, 0.75, t, 'COUNTRY GRAMMAR')
    draw_person(ctx, NELLY, O_NELLY_JERSEY, 470, 1660, 560, 'front', t, 'cheer' if tg > 47.3 else 'stand',
                'cheer' if tg > 47.3 else 'happy', phase=0.2)
    if tg < 45.5:
        label(ctx, 'JUNE 2000', 'THE DEBUT DROPS', tg, 42.9, y=LY)
    elif tg < 47.3:
        stamp(ctx, 'COUNTRY GRAMMAR', tg, 45.5, y=LY, size=76, red=())
    elif tg < 49.2:
        label(ctx, 'NO. 1', 'ON THE BILLBOARD 200', tg, 47.3, y=LY)
    else:
        label(ctx, '10 MILLION+', 'SOLD', tg, 49.2, y=LY)


def s_back(ctx, t, tg):
    stl_skyline(ctx, t)
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    stage_rig(ctx, t)
    xs = (120, 280, 800, 960)
    for k in range(4):
        draw_person(ctx, CREW[k], O_CREW[k], xs[k], 1570 + (k % 2) * 30, 400, 'front', t, 'cheer_one', 'cheer', phase=k * 0.4)
    draw_person(ctx, NELLY, O_NELLY_JERSEY, 540, 1690, 560, 'front', t, 'stand', 'cheer', phase=0.2)
    if tg < 54.2:
        label(ctx, 'HE KEPT HIS WORD', 'THE ST. LUNATICS FOLLOW', tg, 50.9, y=LY)
    else:
        stamp(ctx, 'ST. LOUIS ON THE MAP', tg, 54.2, y=LY, size=72, red=())


def s_outro(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#240046'), (1, '#0b0b0b')])
    moving_beams(ctx, t, n=3, top=240, bottom=1600, a=0.08)
    particles(ctx, t, n=20, seed=53, c=PURPLE, a=0.35)
    outro_lines(ctx, t, GOLD, RED)


SLIDES = [
    dict(name='01_its_nelly', title='MEET NELLY', start=0.0, end=8.9, fn=s_intro, trivia=True),
    dict(name='02_the_crew', title='THE CREW', start=8.9, end=14.6, fn=s_group),
    dict(name='03_local_hit', title='LOCAL HIT', start=14.6, end=20.9, fn=s_record),
    dict(name='04_no_calls', title='NO CALLS', start=20.9, end=24.6, fn=s_nocall),
    dict(name='05_go_solo', title='GO SOLO', start=24.6, end=31.5, fn=s_solo),
    dict(name='06_the_deal', title='THE DEAL', start=31.5, end=42.9, fn=s_universal),
    dict(name='07_country_grammar', title='COUNTRY GRAMMAR', start=42.9, end=50.9, fn=s_grammar),
    dict(name='08_kept_his_word', title='KEPT HIS WORD', start=50.9, end=56.5, fn=s_back),
    dict(name='09_stay_tuned', title='STAY TUNED', start=56.5, end=62.0, fn=s_outro),
]
