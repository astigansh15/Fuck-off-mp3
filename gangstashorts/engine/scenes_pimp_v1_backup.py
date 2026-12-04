"""Scenes for: The rise and fall of Pimp My Ride (long-form A, ~2:19)."""
from batch2_common import *
from scenes_nwa import label, stamp, night_city
from scenes_eminem import chip

PREFIX = 'gangstashorts_pimp_my_ride'
LOOP_BORDER = 'flush'
STYLE_25D = True
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#ffcc00', red='#e63946', black='#0b0b0b')
RED = '#e63946'
GOLD = '#ffcc00'
LY = 470

# approximate looks only, no real likeness, no logos
X2 = Person('#6b3e26', 'bald', '#0d0907', facial='goatee', build=1.3)
OWNER = Person('#f1c27d', 'curly', '#5a3825', build=0.95)
CREW = Person('#c68642', 'short', '#1a1a1a', facial='beard', build=1.1)
MECH = Person('#8d5524', 'short', '#0d0907', build=1.15)

O_X2 = O_(shirt='#111111', pants='#1f2a44', shoes='#fff', tag='XZIBIT', fit='baggy', chain='gold', hat=('cap', '#111'))
O_OWNER = O_(shirt='#2a9d8f', pants='#6c757d', shoes='#fff', tag='CAR OWNER', fit='baggy')
O_CREW = O_(shirt='#495057', pants='#111', shoes='#111', tag='CAMERA CREW', hat=('cap', '#e63946'))
O_MECH = O_(shirt='#1d3557', jacket='#1d3557', pants='#1d3557', shoes='#111', tag='CUSTOM SHOP', sleeves='long')


# ------------------------------------------------------------------ helpers
def big_text(ctx, s, x, y, size, tg, appear, c=None):
    if tg < appear:
        return
    p = ease_out_back(clamp((tg - appear) / 0.35))
    ctx.save(); ctx.identity_matrix(); ctx.translate(x, y); ctx.scale(p, p)
    text(ctx, s, 0, 0, size, c or GOLD, outline='#000', ow=10, shadow=True)
    ctx.restore()


def rusty_car(ctx, x, y, L, t):
    draw_car(ctx, x, y, L, '#8d6e63', 1, t, kind='sedan')
    for k in range(6):
        fill_ellipse(ctx, x - L * 0.35 + k * L * 0.13, y - L * 0.12 + (k % 2) * 10, 16, 10, '#5d4037', 0.8)
    rect(ctx, x + L * 0.36, y - 6, 40, 14, '#adb5bd')          # taped bumper
    line(ctx, x + L * 0.38, y - 6, x + L * 0.45, y + 8, 3, '#6c757d')
    line(ctx, x - L * 0.1, y - L * 0.25, x + L * 0.05, y - L * 0.18, 3, '#fff', 0.8)   # crack


def shiny_car(ctx, x, y, L, t):
    draw_car(ctx, x, y, L, '#7b2cbf', 1, t, kind='cadillac')
    for k in range(5):
        sparkle(ctx, x - L * 0.3 + k * L * 0.15, y - L * 0.25 + 8 * math.sin(t * 4 + k), 12, '#fff', 0.9)


def house(ctx, x, y, s=1.0):
    fill_rrect(ctx, x - 200 * s, y - 300 * s, 400 * s, 300 * s, 6, '#f4a261')
    poly(ctx, [(x - 230 * s, y - 300 * s), (x, y - 450 * s), (x + 230 * s, y - 300 * s)], '#6d4c41')
    fill_rrect(ctx, x - 45 * s, y - 170 * s, 90 * s, 170 * s, 4, '#6d4c41')
    fill_ellipse(ctx, x + 25 * s, y - 85 * s, 6 * s, 6 * s, GOLD)


def garage(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#495057'), (1, '#212529')])
    for k in range(5):
        rect(ctx, 150 + k * 170, 480, 130, 18, '#adb5bd')
    for k in range(3):
        fill_rrect(ctx, 180 + k * 250, 560, 200, 260, 6, '#343a40')
        for r in range(6):
            fill_rrect(ctx, 195 + k * 250, 580 + r * 40, 170, 24, 3, ['#e63946', '#ffbe0b', '#3a86ff'][(r + k) % 3], 0.8)
    rect(ctx, 0, 1150, W, H - 1150, '#6c757d')
    for k in range(10):
        if (int(t * 8) + k) % 6 == 0:
            star(ctx, 300 + k * 50, 1080, 12, 4, 6, t, '#ffbe0b', 0.9)   # welding sparks


def tv_box(ctx, x, y, w, h, t, inner='#1d3557'):
    fill_rrect(ctx, x - 14, y - 14, w + 28, h + 28, 16, '#222')
    rect(ctx, x, y, w, h, inner)
    for k in range(6):
        rect(ctx, x, y + ((t * 60 + k * h / 6) % h), w, 3, '#fff', 0.05)


def fish_tank(ctx, x, y, s, t):
    fill_rrect(ctx, x - 110 * s, y - 70 * s, 220 * s, 140 * s, 10, '#48cae4', 0.85)
    for k in range(3):
        fx = x - 70 * s + ((t * 40 + k * 60) % (140 * s))
        fill_ellipse(ctx, fx, y - 20 * s + k * 20 * s, 18 * s, 9 * s, '#f77f00')
        poly(ctx, [(fx - 18 * s, y - 20 * s + k * 20 * s), (fx - 30 * s, y - 30 * s + k * 20 * s), (fx - 30 * s, y - 10 * s + k * 20 * s)], '#f77f00')


def fountain(ctx, x, y, s, t):
    for k in range(3):
        fill_ellipse(ctx, x, y - k * 50 * s, (90 - k * 25) * s, 16 * s, '#adb5bd')
        fill_ellipse(ctx, x, y - k * 50 * s - 6, (80 - k * 25) * s, 10 * s, '#6f4518')
    for k in range(6):
        line(ctx, x - 70 * s + k * 28 * s, y - 40 * s, x - 70 * s + k * 28 * s, y - 40 * s + 20 * abs(math.sin(t * 5 + k)) * s, 6, '#6f4518')


# ------------------------------------------------------------------ scenes
def s_hook(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#caf0f8'), (1, '#90e0ef')])
    house(ctx, 700, 1150, 0.9)
    rect(ctx, 0, 1150, W, H - 1150, '#6c757d')
    rusty_car(ctx, 330, 1250, 420, t)
    birds(ctx, t, n=3, y0=520, seed=7, c='#495057')
    if tg > 6.2:
        draw_person(ctx, X2, O_X2, 640, 1620, 470, 'r', t, 'point' if tg > 8 else 'walk', 'happy', talk=True, phase=0.2)
        draw_person(ctx, CREW, O_CREW, 880, 1620, 420, 'l', t, 'stand', 'happy', phase=0.6)
        fill_rrect(ctx, 790, 1340, 90, 60, 8, '#111')
    if tg < 6.2:
        label(ctx, 'THE WORST CAR IN TOWN', 'RUST · BROKEN DOOR · TAPED BUMPER', tg, 0.2, y=620)
    elif tg < 10.0:
        label(ctx, 'THEN A RAPPER KNOCKS', 'WITH A CAMERA CREW', tg, 6.3, y=620)
    elif tg < 15.0:
        label(ctx, 'THE BEST SHOW ON TV', 'FOR MILLIONS OF KIDS IN THE 2000s', tg, 10.1, y=620)
    elif tg < 19.6:
        stamp(ctx, 'A DIFFERENT STORY...', tg, 15.1, y=720, size=74, red=(-1,))
    else:
        stamp(ctx, 'PIMP MY RIDE', tg, 19.7, y=720, size=100, red=(-1,))


def s_show(ctx, t, tg):
    if tg < 35.8:
        vgrad(ctx, 0, 0, W, H, [(0, '#1b263b'), (1, '#0b0b0b')])
        rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
        tv_box(ctx, 190, 560, 700, 440, t, inner='#7b2cbf')
        text(ctx, 'NEW SHOW', 540, 700, 70, GOLD, outline='#000', ow=6)
        rusty_car(ctx, 540, 900, 300, t)
        draw_person(ctx, X2, O_X2, 540, 1620, 470, 'front', t, 'idle_talk', 'happy', talk=True, phase=0.2)
        if tg < 27.5:
            label(ctx, 'MARCH 2004', 'MTV LAUNCHES A NEW SHOW', tg, 23.3, y=LY)
        elif tg < 31.2:
            label(ctx, 'THE HOST', 'WEST COAST RAPPER XZIBIT', tg, 27.6, y=LY)
        else:
            label(ctx, 'FIND THE WORST CAR IN TOWN', 'MAKE IT UNRECOGNIZABLE', tg, 31.3, y=LY)
    elif tg < 48.9:
        garage(ctx, t)
        shiny_car(ctx, 540, 1250, 460, t) if tg > 44.8 else rusty_car(ctx, 540, 1250, 460, t)
        draw_person(ctx, MECH, O_MECH, 220, 1620, 450, 'r', t, 'point', 'happy', phase=0.2)
        if tg < 40.3:
            label(ctx, 'TO A CUSTOM SHOP', None, tg, 35.9, y=LY)
        elif tg < 44.8:
            label(ctx, 'SEASONS 1-4', 'WEST COAST CUSTOMS, CALIFORNIA', tg, 40.4, y=LY)
        else:
            for k, (nm, ap) in enumerate((('CANDY PAINT', 44.8), ('GIANT RIMS', 45.9), ('TV SCREENS', 47.2))):
                chip(ctx, nm, 540, 450 + k * 70, tg, ap, bg=[GOLD, RED, '#fff'][k], fg='#111' if k != 1 else '#fff', size=32)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#3c096c'), (1, '#10002b')])
        rect(ctx, 0, 1150, W, H - 1150, '#240046')
        shiny_car(ctx, 540, 1270, 440, t)
        if tg > 53.9:
            fish_tank(ctx, 320, 980, 1.0, t)
        if tg > 55.0:
            fountain(ctx, 760, 1040, 1.0, t)
        if tg < 53.9:
            stamp(ctx, 'THINGS NO CAR NEEDS', tg, 49.0, y=LY + 40, size=70, red=(-1,))
        elif tg < 59.3:
            label(ctx, 'A FISH TANK. A CHOCOLATE FOUNTAIN.', 'IN A CAR', tg, 54.0, y=LY)
        else:
            label(ctx, 'HOW MANY SEASONS?', 'GUESS BEFORE I SAY IT', tg, 59.4, y=LY)
            n = 3 - int(clamp(tg - 59.6, 0, 2.99))
            fill_ellipse(ctx, 870, 700, 60, 60, RED)
            text(ctx, str(n), 870, 700, 70, '#fff')


def s_seasons(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#03045e'), (1, '#000')])
    rect(ctx, 0, 1150, W, H - 1150, '#1b263b')
    if tg < 74.2:
        big_text(ctx, '6 SEASONS', 540, 700, 130, tg, 61.9)
        chip(ctx, '2004 - 2007', 540, 820, tg, 62.5, bg=RED, fg='#fff', size=36)
        fill_ellipse(ctx, 540, 1000, 120, 120, '#3a86ff')
        for k in range(5):
            fill_ellipse(ctx, 480 + (k * 37 + t * 30) % 120, 950 + (k % 3) * 40, 30, 18, '#2d6a4f')
        draw_person(ctx, X2, O_X2, 540, 1620, 460, 'front', t, 'cheer_one' if tg > 66.9 else 'stand', 'happy', phase=0.2)
        if tg > 66.9 and tg < 70.5:
            label(ctx, 'XZIBIT', 'ONE OF THE MOST FAMOUS FACES ON MTV', tg, 67.0, y=LY)
        elif tg > 70.5:
            label(ctx, 'THE SHOW GOES WORLDWIDE', 'VERSIONS IN OTHER COUNTRIES', tg, 70.6, y=LY)
    else:
        garage(ctx, t)
        rusty_car(ctx, 540, 1250, 420, t) if tg > 79.5 else shiny_car(ctx, 540, 1250, 420, t)
        if tg < 79.5:
            label(ctx, 'SEASONS 5-6', 'GALPIN AUTO SPORTS', tg, 74.3, y=LY)
        elif tg < 82.5:
            stamp(ctx, '2007: THE END', tg, 79.6, y=LY + 40, size=84, red=(-1,))
        else:
            label(ctx, 'WHAT HAPPENED', 'TO ALL THOSE CARS?', tg, 82.6, y=LY)


def s_behind(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000')])
    rect(ctx, 0, 1150, W, H - 1150, '#343a40')
    if tg < 98.0:
        shiny_car(ctx, 680, 1260, 400, t)
        draw_person(ctx, CREW, O_CREW, 240, 1620, 440, 'r', t, 'point', 'serious', phase=0.2)
        draw_person(ctx, OWNER, O_OWNER, 620, 1620, 420, 'front', t, 'cheer' if int(t) % 2 else 'stand', 'shock', phase=0.4)
        fill_rrect(ctx, 330, 1330, 110, 70, 8, '#111')
        if tg < 87.1:
            stamp(ctx, 'WHAT FANS NEVER KNEW', tg, 84.8, y=LY + 40, size=70, red=(-1,))
        elif tg < 93.5:
            label(ctx, '2015', 'FORMER CONTESTANTS TALK TO REPORTERS', tg, 87.2, y=LY)
        else:
            label(ctx, 'ACCORDING TO THEM:', 'SOME REACTIONS FILMED AGAIN AND AGAIN', tg, 93.6, y=LY)
            chip(ctx, 'TAKE 3', 540, LY + 120, tg, 94.5, bg=RED, fg='#fff', size=34)
    elif tg < 108.3:
        vgrad(ctx, 0, 0, W, H, [(0, '#caf0f8'), (1, '#90e0ef')])
        house(ctx, 540, 1150, 1.0)
        rect(ctx, 0, 1150, W, H - 1150, '#6c757d')
        draw_person(ctx, X2, O_X2, 300, 1620, 450, 'r', t, 'point', 'happy', phase=0.2)
        if tg > 102.3:
            draw_person(ctx, MECH, O_MECH, 780, 1620, 430, 'l', t, 'walk', 'serious', phase=0.6)
            fill_rrect(ctx, 830, 1330, 70, 50, 6, '#adb5bd')
        if tg < 102.3:
            label(ctx, 'SOME SAY:', 'THE SURPRISE AT THE DOOR WASN\'T REAL', tg, 98.1, y=LY)
        else:
            label(ctx, 'SOME SAY:', 'PARTS REMOVED · PROBLEMS UNDER THE HOOD', tg, 102.4, y=LY)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#ffb703'), (1, '#fb8500')])
        rect(ctx, 0, 1150, W, H - 1150, '#6c757d')
        shiny_car(ctx, 540, 1260, 440, t)
        draw_person(ctx, OWNER, O_OWNER, 240, 1620, 420, 'r', t, 'clap', 'happy', phase=0.2)
        if tg < 111.0:
            label(ctx, 'SEVERAL STILL LOVED IT', None, tg, 108.4, y=LY)
        else:
            fill_rrect(ctx, 640, 960, 220, 110, 8, '#fff')
            text(ctx, 'FOR SALE', 750, 1015, 44, RED)
            label(ctx, 'MANY CARS WERE SOLD', 'SOON AFTER', tg, 111.1, y=LY)


def s_verdict(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3c096c'), (1, '#10002b')])
    moving_beams(ctx, t, n=4, top=240, bottom=1300, a=0.1)
    rect(ctx, 0, 1150, W, H - 1150, '#240046')
    if tg < 124.7:
        shiny_car(ctx, 540, 1260, 460, t)
        if tg < 117.0:
            label(ctx, 'SO WAS IT FAKE?', None, tg, 114.7, y=LY)
        elif tg < 121.3:
            label(ctx, 'NOT ALL OF IT', 'PAINT, RIMS AND SCREENS WERE REAL', tg, 117.1, y=LY)
        else:
            stamp(ctx, 'TV ADDED THE MAGIC', tg, 121.4, y=LY + 40, size=74, red=(-1,))
    elif tg < 131.5:
        if tg < 127.7:
            rusty_car(ctx, 540, 1260, 460, t)
            label(ctx, 'REMEMBER THAT RUSTY CAR?', None, tg, 124.8, y=LY)
        else:
            shiny_car(ctx, 540, 1260, 460, t)
            stamp(ctx, 'COOLEST CAR IN AMERICA', tg, 127.8, y=LY + 40, size=64, red=(-1,))
    else:
        draw_person(ctx, X2, O_X2, 540, 1620, 520, 'front', t, 'cheer_one', 'happy', phase=0.2)
        label(ctx, 'XZIBIT', 'ONE OF THE INTERNET\'S FAVORITE MEMES', tg, 131.6, y=LY)


def s_outro(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#111111'), (1, '#0b0b0b')])
    moving_beams(ctx, t, n=3, top=240, bottom=1600, a=0.08)
    particles(ctx, t, n=20, seed=53, c=GOLD, a=0.35)
    shiny_car(ctx, 540, 1300, 320, t)
    outro_lines(ctx, t, GOLD, RED)


SLIDES = [
    dict(name='01_worst_car', title='THE WORST CAR', start=0.0, end=23.2, fn=s_hook, trivia=True),
    dict(name='02_the_show', title='THE SHOW', start=23.2, end=61.8, fn=s_show),
    dict(name='03_six_seasons', title='SIX SEASONS', start=61.8, end=84.7, fn=s_seasons),
    dict(name='04_behind_the_cameras', title='BEHIND THE CAMERAS', start=84.7, end=114.6, fn=s_behind),
    dict(name='05_was_it_fake', title='WAS IT FAKE?', start=114.6, end=135.2, fn=s_verdict),
    dict(name='06_stay_tuned', title='STAY TUNED', start=135.2, end=139.1, fn=s_outro),
]
