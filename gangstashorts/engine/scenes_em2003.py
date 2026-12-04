"""Scenes for: Eminem's 2003, a ticking clock (structure E variation, ~2:32)."""
from batch2_common import *
from scenes_nwa import label, stamp, night_city, police_lights
from scenes_emsam import (EM, FIFTY, JA, BUSTA, SUGE, YAYO, BREAL, ROSEN, GUNJAH, SHADOW, O_EM, O_FIFTY, O_JA, O_BUSTA,
                          O_SUGE, O_YAYO, O_BREAL, O_ROSEN, O_GUNJAH, O_SHADOW, O_NYPD, bros_line, oscar, shadows, phone,
                          cd_back, studio_room, video_set)

PREFIX = 'gangstashorts_em_2003'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#f2c14e', red='#e63946', black='#0b0b0b')
RED = '#e63946'
GOLD = '#f2c14e'
LY = 470
MONTHS = 'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()


# ------------------------------------------------------------------ ticking clock props
def calendar(ctx, x, y, s, month, tg, flip_at, t):
    """tear-off calendar page; flips in at flip_at."""
    p = ease_out_back(clamp((tg - flip_at) / 0.4))
    ctx.save(); ctx.translate(x, y); ctx.scale(s * p, s * p)
    fill_rrect(ctx, -130, -150, 260, 300, 14, '#000', 0.4)
    fill_rrect(ctx, -136, -158, 260, 300, 14, '#fdfaf2')
    fill_rrect(ctx, -136, -158, 260, 80, 14, RED)
    rect(ctx, -136, -100, 260, 22, RED)
    for k in (-70, 70):
        fill_ellipse(ctx, k - 6, -158, 10, 10, '#333')
    text(ctx, month, -6, -118, 46, '#fff')
    text(ctx, '2003', -6, 20, 70, '#111')
    ctx.restore()


def year_bar(ctx, tg, active):
    """12-month strip at the bottom-left, lit up to the current month."""
    for k, m in enumerate(MONTHS):
        x = 165 + k * 64
        on = k <= active
        fill_rrect(ctx, x, 1180, 56, 46, 8, RED if k == active else ('#f2c14e' if on else '#2b2b2b'), 0.95)
        text(ctx, m[0], x + 28, 1203, 26, '#111' if on else '#777')


def clock(ctx, x, y, r, t):
    fill_ellipse(ctx, x, y, r, r, '#f1faee')
    fill_ellipse(ctx, x, y, r * 0.9, r * 0.9, '#111')
    a = t * 4
    line(ctx, x, y, x + math.cos(a) * r * 0.75, y + math.sin(a) * r * 0.75, 6, RED)
    line(ctx, x, y, x + math.cos(a / 12) * r * 0.5, y + math.sin(a / 12) * r * 0.5, 8, '#fff')


def dark(ctx, t, c1='#212529'):
    vgrad(ctx, 0, 0, W, H, [(0, c1), (1, '#000000')])
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')


# ------------------------------------------------------------------ scenes
def s_intro(ctx, t, tg):
    dark(ctx, t, '#3d0b12')
    clock(ctx, 540, 880, 170, t)
    draw_person(ctx, EM, O_EM, 540, 1560, 460, 'front', t, 'stand', 'serious', phase=0.2)
    if tg < 2.6:
        stamp(ctx, '12 MONTHS. 1 RAPPER.', tg, 0.0, y=620, size=62, red=(-1,))
    elif tg < 6.7:
        label(ctx, "EMINEM'S BIGGEST YEAR", 'AND HIS MOST DANGEROUS', tg, 2.7, y=620)
    else:
        stamp(ctx, 'WATCH THE CALENDAR', tg, 6.7, y=620, size=62, red=(-1,))


def s_jan(ctx, t, tg):
    year_bar(ctx, tg, 0)
    if tg < 18.7:
        studio_room(ctx, t); year_bar(ctx, tg, 0)
        calendar(ctx, 820, 700, 0.8, 'JAN', tg, 9.0, t)
        draw_person(ctx, EM, O_EM, 330, 1560, 500, 'r', t, 'cheer_one', 'happy', phase=0.2)
        draw_person(ctx, FIFTY, O_FIFTY, 640, 1560, 520, 'l', t, 'clap', 'happy', phase=0.5)
        label(ctx, 'JANUARY 2003', 'ON TOP OF THE WORLD · JUST SIGNED 50 CENT', tg, 9.0, y=LY)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#0b132b'), (1, '#000000')])
        night_city(ctx, t, 1150, seed=8)
        rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
        police_lights(ctx, t, a=0.2)
        year_bar(ctx, tg, 0)
        fill_rrect(ctx, 600, 820, 300, 200, 6, '#495057')
        text(ctx, 'LABEL OFFICE', 750, 920, 30, '#fff')
        draw_person(ctx, Person('#f1c27d', 'short', '#4a3a2a', build=1.1),
                    O_(shirt='#f1faee', jacket='#1d3557', pants='#1d3557', shoes='#111', tag='FBI', acc=('fbi',)),
                    300, 1560, 480, 'r', t, 'point', 'serious', phase=0.2)
        draw_person(ctx, Person('#c68642', 'short', '#141010', build=1.15), O_NYPD, 520, 1560, 480, 'r', t, 'walk', 'serious', phase=0.5)
        if tg < 29.5:
            label(ctx, 'SAME MONTH', 'RAID ON MURDER INC. · JA RULE\'S LABEL', tg, 18.8, y=LY)
        else:
            clock(ctx, 820, 620, 90, t)
            stamp(ctx, 'THE CLOCK STARTS', tg, 29.5, y=LY, size=70, red=(-1,))


def s_mar(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3d2b1f'), (1, '#0b0b0b')])
    spots(ctx, [540], 1150, 320, t)
    rect(ctx, 0, 1150, W, H - 1150, '#7a1f2b')
    year_bar(ctx, tg, 2)
    calendar(ctx, 830, 650, 0.7, 'MAR', tg, 31.8, t)
    if tg < 38.4:
        oscar(ctx, 540, 900, 1.0, t)
        label(ctx, 'MARCH 2003', '"LOSE YOURSELF" WINS THE OSCAR', tg, 31.8, y=LY)
    else:
        fill_rrect(ctx, 180, 760, 300, 220, 12, '#111')
        fill_rrect(ctx, 195, 775, 270, 190, 6, '#4cc9f0')
        draw_person(ctx, EM, O_EM, 640, 1560, 440, 'front', t, 'slump', 'neutral', phase=0.2)
        for k in range(3):
            text(ctx, 'z', 720 + k * 30, 1060 - k * 40 - 10 * math.sin(t * 2 + k), 40 + k * 8, '#fff')
        label(ctx, 'AND EMINEM?', 'ASLEEP AT HOME · CARTOONS ON', tg, 38.4, y=LY)


def s_apr(ctx, t, tg):
    studio_room(ctx, t)
    year_bar(ctx, tg, 3)
    calendar(ctx, 830, 650, 0.7, 'APR', tg, 43.4, t)
    if tg < 52.4:
        draw_person(ctx, JA, O_JA, 400, 1560, 520, 'r', t, 'mic', 'angry', talk=True, phase=0.2)
        label(ctx, 'APRIL 2003', 'JA RULE DISSES 50, DRE + EMINEM', tg, 43.4, y=LY)
    elif tg < 54.8:
        draw_person(ctx, EM, O_EM, 400, 1560, 520, 'r', t, 'mic', 'angry', talk=True, phase=0.2)
        stamp(ctx, 'EMINEM HITS BACK', tg, 52.4, y=LY, size=70, red=(-1,))
    else:
        for k, (P, O) in enumerate(((EM, O_EM), (FIFTY, O_FIFTY), (BUSTA, O_BUSTA))):
            draw_person(ctx, P, O, 260 + k * 250, 1560, 470, 'front', t, 'mic', 'angry', talk=True, phase=k * 0.3)
        if tg < 61.2:
            label(ctx, 'SOON AFTER', '"HAIL MARY 2003"', tg, 54.8, y=LY)
        else:
            stamp(ctx, "IT'S A WAR", tg, 61.2, y=LY, size=96, red=(-1,))


def s_shoot(ctx, t, tg):
    video_set(ctx, t)
    if tg < 73.0:
        draw_person(ctx, FIFTY, O_FIFTY, 540, 1560, 520, 'front', t, 'mic', 'happy', talk=True, phase=0.2)
        if tg < 69.3:
            label(ctx, 'THAT SAME YEAR', 'THE "IN DA CLUB" VIDEO SHOOT', tg, 65.2, y=LY)
        else:
            stamp(ctx, 'SUGE IS COMING', tg, 69.3, y=LY, size=80, red=(-1,))
    else:
        draw_person(ctx, YAYO, O_YAYO, 280, 1560, 460, 'r', t, 'flinch', 'shock', phase=0.2)
        draw_person(ctx, EM, O_EM, 560, 1560, 500, 'front', t, 'stand', 'serious', phase=0.4)
        draw_person(ctx, SUGE, O_SUGE, 850, 1560, 560, 'l', t, 'stand', 'serious', phase=0.6, alpha=0.75)
        if tg < 76.4:
            label(ctx, 'TONY YAYO:', 'THE WHOLE SET PANICS', tg, 73.0, y=LY)
        elif tg < 79.0:
            stamp(ctx, "EMINEM DOESN'T BACK DOWN", tg, 76.4, y=LY, size=48, red=(-1,))
        else:
            label(ctx, 'NO FIGHT EVER CONFIRMED', 'ENEMIES ON BOTH COASTS', tg, 79.0, y=LY)


def s_brothers(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#ffb703'), (1, '#9d0208')])
    rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
    if tg < 98.8:
        clock(ctx, 540, 800, 160, t * 3)
        draw_person(ctx, GUNJAH, O_GUNJAH, 300, 1560, 480, 'r', t, 'idle_talk', 'serious', talk=True, phase=0.2)
        if tg < 91.3:
            stamp(ctx, 'TIME ALMOST RUNS OUT', tg, 85.3, y=LY, size=56, red=(-1,))
        else:
            label(ctx, 'YEARS LATER, A BOO-YAA NEPHEW SAID', "EMINEM'S MANAGER CALLED HIS UNCLES", tg, 91.3, y=LY)
    else:
        shadows(ctx, t, y=1560, n=3, x0=220, h=460)
        bros_line(ctx, t, n=7, y=1560, h=440)
        if tg < 103.6:
            label(ctx, 'ALLEGEDLY', 'L.A. CRIPS TRYING TO EXTORT EMINEM', tg, 98.8, y=LY)
        elif tg < 110.9:
            label(ctx, 'SEVEN SAMOAN BROTHERS', 'NAMED AFTER A SHOTGUN BLAST', tg, 103.6, y=LY)
        else:
            stamp(ctx, 'NEVER CONFIRMED BY EMINEM', tg, 110.9, y=LY, size=44, red=(-1,))


def s_oct(ctx, t, tg):
    studio_room(ctx, t)
    year_bar(ctx, tg, 9)
    calendar(ctx, 830, 620, 0.6, 'OCT', tg, 113.8, t)
    cd_back(ctx, 330, 760, 0.7, t, hl=3)
    draw_person(ctx, EM, O_EM, 600, 1560, 460, 'front', t, 'mic', 'happy', talk=True, phase=0.2)
    draw_person(ctx, BREAL, O_BREAL, 860, 1560, 450, 'l', t, 'mic', 'happy', talk=True, phase=0.5)
    if tg < 122.2:
        label(ctx, 'OCTOBER 2003', 'BOO-YAA T.R.I.B.E. · TRACK 4: "911"', tg, 113.8, y=LY)
    elif tg < 124.8:
        label(ctx, 'FEATURING', 'EMINEM + B-REAL', tg, 122.2, y=LY)
    else:
        stamp(ctx, 'EMINEM PRODUCED IT', tg, 124.8, y=LY, size=64, red=(-1,))


def s_dec(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1d3557'), (1, '#000000')])
    particles(ctx, t, n=30, seed=3, c='#ffffff', a=0.6)
    rect(ctx, 0, 1150, W, H - 1150, '#e9ecef')
    year_bar(ctx, tg, 11)
    calendar(ctx, 830, 620, 0.6, 'DEC', tg, 127.0, t)
    if tg < 138.4:
        draw_person(ctx, EM, O_EM, 380, 1560, 480, 'r', t, 'stand', 'neutral', phase=0.2)
        draw_person(ctx, FIFTY, O_FIFTY, 680, 1560, 500, 'l', t, 'cheer_one', 'happy', phase=0.5)
        if tg < 130.7:
            stamp(ctx, 'THE YEAR ENDS', tg, 127.0, y=LY, size=86, red=(-1,))
        else:
            label(ctx, 'NO PUBLIC REPORT OF ANY ATTACK', 'THE WAR FADES · 50 BECOMES A SUPERSTAR', tg, 130.7, y=LY)
    else:
        oscar(ctx, 300, 900, 0.7, t)
        bros_line(ctx, t, n=7, y=1560, h=400)
        if tg < 145.1:
            label(ctx, '12 MONTHS', 'AN OSCAR · A WAR · 7 BROTHERS (ALLEGEDLY)', tg, 138.4, y=LY)
        else:
            stamp(ctx, 'CRAZIEST MONTH?', tg, 145.1, y=LY, size=76, red=(-1,))


def s_outro(ctx, t, tg):
    stage_rig(ctx, t)
    outro_lines(ctx, t, GOLD, RED)
    lowrider_hop(ctx, 540, 1600, 320, '#111111', t, facing=1, period=1.4)


SLIDES = [
    dict(name='01_twelve_months', title='2003', start=0.0, end=8.8, fn=s_intro, trivia=True),
    dict(name='02_january', title='JANUARY', start=8.8, end=31.5, fn=s_jan),
    dict(name='03_march', title='MARCH', start=31.5, end=43.0, fn=s_mar),
    dict(name='04_april', title='APRIL', start=43.0, end=64.9, fn=s_apr),
    dict(name='05_the_shoot', title='THE SHOOT', start=64.9, end=85.0, fn=s_shoot),
    dict(name='06_the_brothers', title='THE BROTHERS', start=85.0, end=113.5, fn=s_brothers),
    dict(name='07_october', title='OCTOBER', start=113.5, end=126.7, fn=s_oct),
    dict(name='08_december', title='DECEMBER', start=126.7, end=148.0, fn=s_dec),
    dict(name='09_stay_tuned', title='STAY TUNED', start=148.0, end=151.82, fn=s_outro),
]
