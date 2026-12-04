"""Scenes for: How Diddy got busted (under 1 minute, 57.45 s narration). COW WORLD sample:
every character is a cute chibi cow; fur follows the person's documented background (darker skin -> darker fur);
the featured artist (Diddy, Black) is a deep glowing purple cow. Court-record facts only, non-graphic."""
import cows  # must come first: patches heads / crowds / glow before helpers import engine names
from cows import cow_from_skin
from batch2_common import *
from scenes_nwa import label, stamp, night_city, courtroom_bg, bench, police_lights
import props3d as P3

PREFIX = 'gangstashorts_diddy_cow'
LOOP_BORDER = 'flush'
STYLE_25D = True
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#f2c14e', red='#e63946', black='#0b0b0b')
RED = '#e63946'
GOLD = '#f2c14e'
PURPLE = '#c77dff'
LY = 470

# cast (cow world). Diddy: publicly documented Black -> darker shade of glowing purple
DIDDY = cow_from_skin('#4f2c1d', hue=('#c99bff', '#3c096c'), glow=PURPLE, seed=4, horn='#ffe8a3',
                      hair='bald', facial='goatee', hair_color='#0d0907')
O_DIDDY = O_(shirt='#f1faee', jacket='#111111', pants='#111111', shoes='#111111', tag='DIDDY', acc=('shades',), chain='gold')
O_DIDDY_INMATE = O_(shirt='#c8b88a', pants='#c8b88a', shoes='#f1faee', tag='INMATE', sleeves='long')
AGENT1 = cow_from_skin('#f1c27d', seed=7, hair='short', hair_color='#4a3a2a')
AGENT2 = cow_from_skin('#8d5524', seed=11, hair='fade', hair_color='#111111', facial='mustache')
O_AGENT = fbi_agent()
JUDGE = cow_from_skin('#e0ac69', seed=3, horn='#e9ecef', hair='gray_short', hair_color='#9a9a9a', glasses=True, age=1)
O_JUDGE = judge_robe('JUDGE')


def hotel(ctx, t):
    P3.sky(ctx, t, 'night', 1150)
    night_city(ctx, t, 1150, seed=11)
    fill_rrect(ctx, 250, 520, 580, 640, 6, '#2b2d42')
    for r in range(6):
        for c in range(5):
            lit = (r * 5 + c) % 3 != 0
            rect(ctx, 290 + c * 105, 560 + r * 80, 60, 50, '#ffd166' if lit else '#1b263b', 0.95)
    fill_rrect(ctx, 380, 470, 320, 70, 10, '#111')
    text(ctx, 'HOTEL', 540, 505, 44, GOLD)
    rect(ctx, 470, 1010, 140, 150, '#ffe8a3', 0.9)
    poly(ctx, [(420, 1000), (660, 1000), (640, 960), (440, 960)], RED)
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    rect(ctx, 0, 1150, W, 12, '#343a40')


def s_hook(ctx, t, tg):
    hotel(ctx, t)
    if tg > 3.86:
        police_lights(ctx, t, 0.3)
    p = ease(clamp((tg - 3.86) / 1.6))
    draw_person(ctx, DIDDY, O_DIDDY, 540, 1640, 580, 'front', t, 'stand', 'worried' if tg > 3.86 else 'neutral', phase=0.2)
    if tg > 3.86:
        draw_person(ctx, AGENT1, O_AGENT, lerp(-120, 250, p), 1650, 460, 'r', t, 'walk' if p < 1 else 'point', 'serious', phase=0.1)
        draw_person(ctx, AGENT2, O_AGENT, lerp(1200, 830, p), 1650, 460, 'l', t, 'walk' if p < 1 else 'stand', 'serious', phase=0.5)
    if tg < 3.86:
        label(ctx, 'SEPTEMBER 2024', 'A HOTEL IN MANHATTAN', tg, 0.0, y=LY)
    elif tg < 8.77:
        label(ctx, 'FEDERAL AGENTS', 'ARREST SEAN "DIDDY" COMBS', tg, 3.86, y=LY)
    else:
        stamp(ctx, 'HOW DID IT COME TO THIS?', tg, 8.77, y=LY + 120, size=56, red=(-1,))


def document(ctx, x, y, s, title, t, k=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.04 * math.sin(k * 1.7)); ctx.scale(s, s)
    fill_rrect(ctx, -170, -220, 340, 440, 8, '#000000', 0.35)
    fill_rrect(ctx, -180, -230, 340, 440, 8, '#fdfcf7')
    rect(ctx, -180, -230, 340, 70, '#1d3557')
    text(ctx, title, -10, -195, 34, '#ffffff')
    for r in range(8):
        rect(ctx, -150, -130 + r * 40, 280 - (r % 3) * 60, 12, '#adb5bd')
    ctx.restore()


def s_lawsuit(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#22223b'), (1, '#0b0b0b')])
    particles(ctx, t, n=16, seed=5, c='#ffffff', a=0.18)
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    n = 1 + (int((tg - 16.33) / 0.35) if tg > 16.33 else 0)
    for k in range(min(n, 6) - 1, -1, -1):
        document(ctx, 360 + k * 26, 860 - k * 18, 0.95, 'LAWSUIT', t, k)
    if 14.89 < tg < 16.33:
        p = ease_out_back(clamp((tg - 14.89) / 0.3))
        ctx.save(); ctx.translate(380, 900); ctx.rotate(-0.15); ctx.scale(p, p)
        rrect(ctx, -170, -50, 340, 100, 12); ctx.set_line_width(8); col(ctx, '#2d6a4f'); ctx.stroke()
        text(ctx, 'SETTLED', 0, 0, 58, '#2d6a4f')
        ctx.restore()
    draw_person(ctx, DIDDY, O_DIDDY, 790, 1660, 540, 'l', t, 'phone' if tg > 12.5 else 'stand',
                'serious' if 13.85 < tg < 14.89 else 'worried', phase=0.3, talk=13.85 < tg < 14.6)
    if tg < 13.85:
        label(ctx, 'NOVEMBER 2023', 'SINGER CASSIE SUES HIM', tg, 10.42, y=LY)
    elif tg < 14.89:
        stamp(ctx, 'HE DENIES IT', tg, 13.85, y=LY, size=72, red=(-1,))
    elif tg < 16.33:
        label(ctx, 'THEY SETTLE', 'IN ONE DAY', tg, 14.89, y=LY)
    else:
        label(ctx, 'MORE LAWSUITS', 'FOLLOW', tg, 16.33, y=LY)


def s_raid(ctx, t, tg):
    P3.sky(ctx, t, 'day', 1150)
    rect(ctx, 0, 1150, W, H - 1150, '#8ac926')
    rect(ctx, 0, 1150, W, 10, '#6a994e')
    P3.house3d(ctx, 300, 1150, 300, 18, t, wall='#fefae0', roof='#bc6c25', porch_light=False)
    P3.house3d(ctx, 790, 1150, 300, -18, t, wall='#ffd6e0', roof='#577590', porch_light=False)
    for x, s in ((300, 'LOS ANGELES'), (790, 'MIAMI')):
        fill_rrect(ctx, x - 140, 1185, 280, 60, 30, '#111', 0.9)
        text(ctx, s, x, 1215, 30, GOLD)
    p = clamp((tg - 19.97) / 2.6)
    for k in range(3):
        A = (AGENT1, AGENT2, AGENT1)[k]
        draw_person(ctx, A, O_AGENT, lerp(-150, 760, p) - k * 210, 1700, 400, 'r', t, 'walk', 'serious', phase=k * 0.4)
    if tg < 19.97:
        label(ctx, 'MARCH 2024', 'FEDERAL AGENTS', tg, 18.26, y=LY)
    else:
        label(ctx, 'HIS HOMES SEARCHED', 'LOS ANGELES · MIAMI', tg, 19.97, y=LY)


def pop_card(ctx, s, y, tg, at, c, w=760, size=40):
    if tg < at:
        return
    p = ease_out_back(clamp((tg - at) / 0.3))
    ctx.save(); ctx.translate(540, y); ctx.scale(p, p)
    fill_rrect(ctx, -w / 2, -44, w, 88, 14, c)
    rrect(ctx, -w / 2, -44, w, 88, 14); ctx.set_line_width(4); col(ctx, '#ffffff', 0.7); ctx.stroke()
    text(ctx, s, 0, 0, fit_size(ctx, s, w - 60, size), '#ffffff')
    ctx.restore()


def s_charges(ctx, t, tg):
    courtroom_bg(ctx, t)
    draw_person(ctx, DIDDY, O_DIDDY, 540, 1660, 560, 'front', t, 'stand', 'sad' if tg > 30.97 else 'serious', phase=0.2,
                talk=29.32 < tg < 30.3)
    pop_card(ctx, 'RACKETEERING CONSPIRACY', 700, tg, 26.79, '#9d0208')
    pop_card(ctx, 'SEX TRAFFICKING', 810, tg, 27.83, '#9d0208')
    if tg < 29.32:
        label(ctx, 'SEPTEMBER 2024', 'ARRESTED · THE CHARGES:', tg, 23.26, y=LY)
    elif tg < 30.97:
        label(ctx, 'HE PLEADS', 'NOT GUILTY', tg, 29.32, y=LY)
    else:
        stamp(ctx, 'BAIL DENIED', tg, 30.97, y=LY + 450, size=92, red=(-1,))


def jury(ctx, t, x=540, y=960):
    fill_rrect(ctx, x - 300, y + 120, 600, 120, 8, '#6f4518')
    for r in range(2):
        for c in range(5):
            P, O = crowd_person(random.Random(r * 5 + c + 30))
            draw_person(ctx, P, O, x - 240 + c * 120, y + 60 + r * 70, 170, 'front', t, 'stand', 'serious',
                        phase=r + c, upper_only=True)


def s_verdict(ctx, t, tg):
    courtroom_bg(ctx, t)
    jury(ctx, t)
    happy = 35.68 < tg < 39.6
    draw_person(ctx, DIDDY, O_DIDDY, 540, 1680, 480, 'front', t, 'cheer_one' if happy else 'stand',
                'happy' if happy else ('sad' if tg > 39.6 else 'worried'), phase=0.2)
    if tg < 39.6:
        pop_card(ctx, 'RACKETEERING: NOT GUILTY', 680, tg, 35.68, '#2d6a4f')
        pop_card(ctx, 'SEX TRAFFICKING: NOT GUILTY', 790, tg, 37.57, '#2d6a4f')
    else:
        pop_card(ctx, 'GUILTY ON 2 COUNTS', 680, tg, 39.6, '#9d0208', size=46)
        pop_card(ctx, 'TRANSPORTATION TO ENGAGE IN PROSTITUTION', 790, tg, 41.96, '#6a040f', w=760, size=30)
    label(ctx, 'JULY 2025', 'THE JURY DECIDES', tg, 32.62, y=LY)


def s_sentence(ctx, t, tg):
    if tg < 50.52:
        courtroom_bg(ctx, t)
        draw_person(ctx, JUDGE, O_JUDGE, 540, 1420, 520, 'front', t, 'gavel' if tg > 46.62 else 'stand', 'serious', phase=0.2)
        bench(ctx, 540, 1180, 620)
        if tg < 46.62:
            stamp(ctx, 'THE SENTENCE?', tg, 45.19, y=LY, size=80, red=(-1,))
        elif tg < 48.25:
            label(ctx, 'OCTOBER 2025', '50 MONTHS IN PRISON', tg, 46.62, y=LY)
        else:
            label(ctx, '+ A $500,000', 'FINE', tg, 48.25, y=LY)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#495057'), (1, '#212529')])
        rect(ctx, 0, 1150, W, H - 1150, '#343a40')
        draw_person(ctx, DIDDY, O_DIDDY_INMATE, 540, 1660, 580, 'front', t, 'stand', 'sad', phase=0.2)
        for k in range(8):
            rect(ctx, 175 + k * 105, 250, 16, 1420, '#adb5bd', 0.9)
        if tg < 51.54:
            stamp(ctx, 'FROM BAD BOY KING...', tg, 50.52, y=620, size=62, red=())
        else:
            stamp(ctx, '...TO INMATE', tg, 51.54, y=620, size=92, red=(-1,))


def s_outro(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#240046'), (1, '#0b0b0b')])
    moving_beams(ctx, t, n=3, top=240, bottom=1600, a=0.08)
    particles(ctx, t, n=20, seed=53, c=PURPLE, a=0.35)
    rng = random.Random(3)
    for k, x in enumerate((300, 780)):
        P, O = crowd_person(random.Random(60 + k))
        draw_person(ctx, P, O, x, 1250, 380, 'front', t, 'clap' if k else 'cheer_one', 'happy', phase=k * 0.4)
    outro_lines(ctx, t, GOLD, RED)


SLIDES = [
    dict(name='01_busted', title='BUSTED', start=0.0, end=10.3, fn=s_hook, trivia=True),
    dict(name='02_the_lawsuit', title='THE LAWSUIT', start=10.3, end=18.0, fn=s_lawsuit),
    dict(name='03_the_raids', title='THE RAIDS', start=18.0, end=23.0, fn=s_raid),
    dict(name='04_the_charges', title='THE CHARGES', start=23.0, end=32.4, fn=s_charges),
    dict(name='05_the_verdict', title='THE VERDICT', start=32.4, end=45.0, fn=s_verdict),
    dict(name='06_the_sentence', title='THE SENTENCE', start=45.0, end=53.2, fn=s_sentence),
    dict(name='07_stay_tuned', title='STAY TUNED', start=53.2, end=57.45, fn=s_outro),
]
