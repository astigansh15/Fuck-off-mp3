"""Scenes for: Did Ghostface Killah and Raekwon almost kill each other before Wu-Tang? (long-form A, ~5:19)."""
from batch2_common import *
from scenes_nwa import label, stamp, night_city, police_lights
from scenes_eminem import chip
from scenes_wu import (RZA, GZA, ODB, METH, RAE, GHOST, DECK, UGOD, MASTA, O_RZA, O_RAE, O_GHOST, CLAN,
                       album_36, clan_line, tv)

PREFIX = 'gangstashorts_ghost_rae'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#ffcc00', red='#d62828', black='#0b0b0b')
RED = '#d62828'
GOLD = '#ffcc00'
PURPLE = '#7b2cbf'
LY = 470

# approximate looks only, no real likeness
TGHOST = Person('#3d2314', 'short', '#0d0907', build=1.05, heritage='black')          # teen Dennis Coles
TRAE = Person('#6b3e26', 'short', '#0d0907', build=0.95, heritage='black')            # teen Corey Woods
SOPHIA = Person('#6b3e26', 'long', '#0d0907', female=True, earrings='#ffcc00', build=0.95)
DIVINE = Person('#6b3e26', 'short', '#0d0907', facial='goatee', build=1.15, heritage='black')
FAN1 = Person('#c68642', 'short', '#1a1a1a', build=1.0)
FAN2 = Person('#8d5524', 'curly', '#0d0907', female=True, build=0.95)
KIDA = Person('#5a3424', 'fade', '#0d0907', build=0.9)
KIDB = Person('#8d5524', 'waves', '#0d0907', build=0.9)

O_TGHOST = O_(shirt='#ffcc00', pants='#1f2a44', shoes='#fff', tag='DENNIS COLES', fit='baggy',
              hat=('cap', '#111'), tex={'pants': 'denim'})
O_TRAE = O_(shirt='#3a3a3a', jacket='#264653', pants='#1f2a44', shoes='#fff', tag='COREY WOODS', fit='baggy',
            tex={'pants': 'denim'})
O_SOPHIA = O_(shirt='#e9c46a', pants='#1f2a44', shoes='#111', tag='SOPHIA DIGGS', tex={'pants': 'denim'})
O_DIVINE = O_(shirt='#f1faee', jacket='#2b2d42', pants='#2b2d42', shoes='#111', tag='DIVINE', collar=True)
O_GHOST_MIC = O_(shirt='#111111', jacket='#7b2cbf', pants='#111', shoes='#fff', tag='GHOSTFACE', chain='gold',
                 fit='baggy', tex={'jacket': 'satin'})
O_RAE_MIC = O_(shirt='#f1faee', jacket='#3a3a3a', pants='#111', shoes='#fff', tag='RAEKWON', chain='gold',
               fit='baggy', hat=('cap', '#3a3a3a'))
O_FAN1 = O_(shirt='#457b9d', pants='#111', shoes='#fff', fit='baggy')
O_FAN2 = O_(shirt='#e76f51', pants='#1f2a44', shoes='#fff', tex={'pants': 'denim'})
O_KIDA = O_(shirt='#2a9d8f', pants='#1f2a44', shoes='#fff', fit='baggy', hat=('cap', '#e63946'))
O_KIDB = O_(shirt='#e9c46a', pants='#264653', shoes='#fff', fit='baggy', hat=('beanie', '#111'))


# ------------------------------------------------------------------ helpers
def projects(ctx, x, y, w, h, c, sign, t, seed=1):
    """Brick housing-project tower with lit windows and a name sign."""
    rect(ctx, x, y, w, h, c)
    rect(ctx, x, y, w, 14, shade(c, 0.7))
    cols = max(3, int(w / 55))
    rows = max(4, int(h / 70))
    for r in range(rows):
        for k in range(cols):
            on = ((r * 7 + k * 3 + seed + int(t * 0.5)) % 5) != 0
            fill_rrect(ctx, x + 14 + k * (w - 28) / cols, y + 30 + r * (h - 60) / rows, (w - 28) / cols - 14,
                       (h - 60) / rows - 22, 3, '#ffd166' if on else '#1b263b', 0.95)
    fill_rrect(ctx, x + w / 2 - 120, y + h - 40, 240, 52, 8, '#2d6a4f')
    text(ctx, sign, x + w / 2, y + h - 14, fit_size(ctx, sign, 220, 26), '#fff')


def street(ctx, t, y=1150, c='#2b2b2b'):
    rect(ctx, 0, y, W, H - y, c)
    for k in range(6):
        rect(ctx, ((k * 190 - t * 80) % 1200) - 100, y + 90, 90, 10, '#e9c46a', 0.7)


def island_sky(ctx, t, top='#0b132b', bot='#3a0ca3'):
    vgrad(ctx, 0, 0, W, H, [(0, top), (1, bot)])
    for k in range(30):
        sparkle(ctx, (k * 137) % 1000 + 40, 260 + (k * 71) % 380, 3, '#fff', 0.3 + 0.3 * math.sin(t * 2 + k))


def sampler(ctx, x, y, s, t, lit=True):
    fill_rrect(ctx, x - 150 * s, y - 70 * s, 300 * s, 150 * s, 14 * s, '#3d3d3d')
    fill_rrect(ctx, x - 130 * s, y - 55 * s, 120 * s, 40 * s, 4 * s, '#90e0ef' if lit else '#1b263b')
    for r in range(4):
        for k in range(4):
            on = lit and (int(t * 4) + r + k) % 5 == 0
            fill_rrect(ctx, x + 10 * s + k * 32 * s, y - 55 * s + r * 30 * s, 26 * s, 24 * s, 4 * s,
                       RED if on else '#adb5bd')


def cassette(ctx, x, y, s, t, c=PURPLE, title='PURPLE TAPE'):
    fill_rrect(ctx, x - 190 * s, y - 120 * s, 380 * s, 240 * s, 18 * s, c)
    fill_rrect(ctx, x - 150 * s, y - 95 * s, 300 * s, 70 * s, 6 * s, '#f1faee')
    text(ctx, title, x, y - 60 * s, fit_size(ctx, title, 270 * s, 34 * s), '#111')
    fill_rrect(ctx, x - 120 * s, y - 5 * s, 240 * s, 80 * s, 30 * s, '#111')
    for dx in (-70, 70):
        ctx.save(); ctx.translate(x + dx * s, y + 35 * s); ctx.rotate(t * 3)
        fill_ellipse(ctx, 0, 0, 26 * s, 26 * s, '#f1faee')
        for a in range(6):
            line(ctx, 0, 0, 20 * s * math.cos(a), 20 * s * math.sin(a), 3 * s, '#111')
        ctx.restore()


def notebook(ctx, x, y, s, t, k=0):
    fill_rrect(ctx, x - 70 * s, y - 50 * s, 140 * s, 100 * s, 6 * s, '#fdfaf2')
    for r in range(5):
        w = 100 * s * (0.4 + 0.6 * clamp((t * 1.5 + k - r * 0.4) % 4))
        line(ctx, x - 55 * s, y - 32 * s + r * 17 * s, x - 55 * s + w, y - 32 * s + r * 17 * s, 3, '#264653', 0.8)


def verdict_card(ctx, y, claim, verdict, c, tg, appear):
    if tg < appear:
        return
    p = ease_out_back(clamp((tg - appear) / 0.35))
    ctx.save(); ctx.translate(540, y); ctx.scale(p, p)
    fill_rrect(ctx, -380, -55, 760, 110, 12, '#0b0b0b', 0.92)
    rect(ctx, -380, -55, 10, 110, c)
    text(ctx, claim, -360, -14, fit_size(ctx, claim, 440, 30), '#fff', align='left')
    fill_rrect(ctx, 100, -32, 260, 64, 10, c)
    text(ctx, verdict, 230, 0, fit_size(ctx, verdict, 240, 30), '#fff' if c != GOLD else '#111')
    ctx.restore()


def couch_room(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#1b263b'), (1, '#0b0b0b')])
    rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
    fill_rrect(ctx, 220, 1330, 640, 120, 30, '#6d597a')
    fill_rrect(ctx, 200, 1280, 680, 80, 30, '#7d6a8a')


# ------------------------------------------------------------------ scenes
def s_hook(ctx, t, tg):
    couch_room(ctx, t)
    tv(ctx, 190, 470, 700, 440, t)
    # the TV drama: two silhouettes, muzzle flashes (no injuries)
    for x, f in ((380, 'r'), (700, 'l')):
        fill_ellipse(ctx, x, 640, 34, 40, '#111')
        fill_rrect(ctx, x - 40, 680, 80, 160, 20, '#111')
    if int(t * 6) % 3 == 0 and tg < 13:
        star(ctx, 450, 720, 30, 10, 8, t, '#ffd166', 0.9)
        star(ctx, 630, 720, 30, 10, 8, t + 1, '#ffd166', 0.9)
    text(ctx, 'THE TV VERSION', 540, 870, 26, '#fff')
    particles(ctx, t, n=12, seed=4, c='#ffffff', a=0.2)
    draw_person(ctx, FAN1, O_FAN1, 360, 1560, 420, 'back', t, 'shrug' if tg > 8 else 'stand', 'shock', phase=0.2)
    draw_person(ctx, FAN2, O_FAN2, 720, 1560, 400, 'back', t, 'point' if tg > 5.5 else 'stand', 'shock', phase=0.6)
    if tg < 8.0:
        label(ctx, 'A SHOOTOUT ON TV', 'GHOSTFACE VS RAEKWON', tg, 5.5, y=1000)
    elif tg < 13.0:
        label(ctx, 'GHOSTFACE: "NEVER HAPPENED"', 'RAEKWON: A DIFFERENT STORY', tg, 8.1, y=1000)
    elif tg < 19.0:
        stamp(ctx, "WHO'S TELLING THE TRUTH?", tg, 13.1, y=1010, size=66, red=(-1,))
    else:
        label(ctx, 'STATEN ISLAND', 'THE 1980s', tg, 19.1, y=1000)


def s_island(ctx, t, tg):
    island_sky(ctx, t)
    projects(ctx, 170, 640, 330, 510, '#9c6644', 'STAPLETON HOUSES', t, seed=1)
    projects(ctx, 580, 600, 330, 550, '#7f5539', 'PARK HILL', t, seed=4)
    street(ctx, t)
    birds(ctx, t, n=4, y0=480, seed=7, c='#e0e1dd')
    cars_pass(ctx, t, 1260, n=2, L=240, seed=9)
    if tg < 30.9:
        label(ctx, 'STATEN ISLAND, NYC', '"THE FORGOTTEN BOROUGH"', tg, 23.8, y=LY)
        if tg > 27.3:
            chip(ctx, '~5 MINUTES APART', 540, 560, tg, 27.3, bg=RED, fg='#fff', size=30)
    if 31.0 < tg < 39.3:
        draw_person(ctx, TGHOST, O_TGHOST, 330, 1580, 470, 'r', t, 'walk' if tg < 34 else 'stand', 'serious', phase=0.2)
        label(ctx, 'DENNIS COLES', 'STAPLETON HOUSES · LATER GHOSTFACE KILLAH', tg, 32.2, y=LY)
    if 39.3 < tg < 46.6:
        draw_person(ctx, TRAE, O_TRAE, 750, 1580, 460, 'l', t, 'walk' if tg < 42 else 'stand', 'serious', phase=0.5)
        label(ctx, 'COREY WOODS', 'PARK HILL · LATER RAEKWON THE CHEF', tg, 40.9, y=LY)
    if tg > 46.6:
        draw_person(ctx, TGHOST, O_TGHOST, 300, 1580, 440, 'r', t, 'guard', 'angry', phase=0.2)
        draw_person(ctx, TRAE, O_TRAE, 780, 1580, 440, 'l', t, 'guard', 'angry', phase=0.5)
        line(ctx, 540, 1180, 540, 1600, 8, RED, 0.8)
        if tg < 50.9:
            label(ctx, 'TWO PROJECTS · TWO CREWS', 'AND ONE RULE', tg, 46.7, y=LY)
        else:
            stamp(ctx, "STAY OFF THEIR BLOCK", tg, 50.9, y=560, size=72, red=(-1,))


def s_school(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#fefae0'), (1, '#dda15e')])
    for k in range(9):
        fill_rrect(ctx, 160 + k * 86, 620, 76, 520, 6, '#457b9d')
        fill_ellipse(ctx, 220 + k * 86, 880, 6, 6, '#e9ecef')
        for r in range(3):
            rect(ctx, 175 + k * 86, 650 + r * 14, 46, 5, '#1d3557')
    rect(ctx, 0, 1140, W, H - 1140, '#b08968')
    fill_rrect(ctx, 380, 470, 320, 90, 10, '#2d6a4f')
    text(ctx, 'JR. HIGH', 540, 515, 44, '#fff')
    fill_ellipse(ctx, 870, 560, 44, 44, '#fff'); fill_ellipse(ctx, 870, 560, 38, 38, '#f1faee')
    line(ctx, 870, 560, 870 + 26 * math.cos(t), 560 + 26 * math.sin(t), 3, '#111')
    x1 = lerp(260, 470, clamp((tg - 53) / 4)); x2 = lerp(820, 610, clamp((tg - 53) / 4))
    draw_person(ctx, TGHOST, O_TGHOST, x1, 1560, 430, 'r', t, 'walk' if tg < 57 else 'stand', 'serious', phase=0.1)
    draw_person(ctx, TRAE, O_TRAE, x2, 1560, 420, 'l', t, 'walk' if tg < 57 else 'stand', 'serious', phase=0.6)
    draw_person(ctx, KIDA, O_KIDA, 150, 1520, 330, 'r', t, 'idle_talk', 'happy', talk=True, phase=0.3)
    draw_person(ctx, KIDB, O_KIDB, 940, 1520, 320, 'l', t, 'write', 'neutral', phase=0.8)
    if tg < 59.4:
        label(ctx, 'NOT STRANGERS', 'THE SAME JUNIOR HIGH', tg, 55.9, y=LY)
    else:
        stamp(ctx, "THEY DIDN'T CROSS THE LINE", tg, 59.5, y=1000, size=60, red=(-1,))


def s_badblood(ctx, t, tg):
    island_sky(ctx, t, '#2b2d42', '#6a040f')
    projects(ctx, 150, 700, 250, 450, '#9c6644', 'STAPLETON', t, seed=2)
    projects(ctx, 680, 700, 250, 450, '#7f5539', 'PARK HILL', t, seed=5)
    street(ctx, t)
    dog_walk(ctx, t, 1250, speed=90, scale=0.8)
    for k, (P, O) in enumerate(((TGHOST, O_TGHOST), (KIDA, O_KIDA))):
        draw_person(ctx, P, O, 220 + k * 120, 1580 - k * 30, 430 - k * 50, 'r', t, 'point' if k == 0 else 'guard', 'angry', phase=k * 0.4)
    for k, (P, O) in enumerate(((TRAE, O_TRAE), (KIDB, O_KIDB))):
        draw_person(ctx, P, O, 860 - k * 120, 1580 - k * 30, 430 - k * 50, 'l', t, 'point' if k == 0 else 'guard', 'angry', phase=k * 0.4 + 0.2)
    if tg < 69.6:
        label(ctx, 'RAEKWON, 2013', '"BAD BLOOD" · RIVAL NEIGHBORHOODS', tg, 63.4, y=LY)
    elif tg < 75.0:
        label(ctx, 'GHOSTFACE, 2005', '"WE USED TO GO TO WAR"', tg, 69.7, y=LY)
    else:
        stamp(ctx, "NOT JUST TALK", tg, 75.1, y=600, size=80, red=(-1,))


def s_feud(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#03045e'), (1, '#000000')])
    night_city(ctx, t, y=1150)
    # Ghost's home: a lit window
    fill_rrect(ctx, 330, 640, 420, 510, 6, '#5c4033')
    for k in range(2):
        fill_rrect(ctx, 380 + k * 190, 720, 130, 160, 4, '#ffd166' if not (84.2 < tg < 86.5) else '#ffffff')
    fill_rrect(ctx, 490, 970, 100, 180, 4, '#3d2b1f')
    rect(ctx, 0, 1150, W, H - 1150, '#1b1b1b')
    if tg > 84.2:
        police_lights(ctx, t, 0.28)
        cars_pass(ctx, t, 1290, n=1, L=300, seed=13, kinds=('police',))
    if tg < 81.0:
        label(ctx, "RAEKWON'S ACCOUNT", 'GHOST WAS FEUDING WITH ONE OF HIS FRIENDS', tg, 77.5, y=LY)
        draw_person(ctx, TRAE, O_TRAE, 260, 1580, 430, 'r', t, 'idle_talk', 'serious', talk=True, phase=0.3)
    elif tg < 86.9:
        stamp(ctx, "SHOTS FIRED AT GHOST'S HOME", tg, 81.1, y=LY + 40, size=58, red=(-2, -1))
        chip(ctx, "RAEKWON'S CLAIM", 540, LY + 130, tg, 82.0, bg='#111', fg=GOLD, size=28)
    elif tg < 91.2:
        label(ctx, 'NO ONE SAYS RAEKWON FIRED', 'IT WAS ABOUT A FRIEND\'S FEUD', tg, 87.0, y=LY)
    else:
        stamp(ctx, 'FUTURE PARTNERS. STREET WAR.', tg, 91.3, y=LY + 40, size=60, red=(-2, -1))
        draw_person(ctx, TGHOST, O_TGHOST, 220, 1580, 420, 'r', t, 'stand', 'serious', phase=0.1)
        draw_person(ctx, TRAE, O_TRAE, 860, 1580, 420, 'l', t, 'stand', 'serious', phase=0.5)


def s_how(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#240046'), (1, '#0b0b0b')])
    particles(ctx, t, n=20, seed=17, c=GOLD, a=0.4)
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    if tg < 100.3:
        stamp(ctx, 'RIVALS -> GREATEST DUO?', tg, 95.5, y=LY + 60, size=64, red=(-1,))
        draw_person(ctx, TGHOST, O_TGHOST, 300, 1580, 430, 'r', t, 'shrug', 'neutral', phase=0.1)
        draw_person(ctx, TRAE, O_TRAE, 780, 1580, 430, 'l', t, 'shrug', 'neutral', phase=0.6)
    else:
        radial_glow(ctx, 540, 1050, 300, GOLD, 0.25)
        sampler(ctx, 540, 1100, 1.1, t)
        draw_person(ctx, RZA, O_RZA, 540, 1580, 420, 'front', t, 'stand', 'serious', phase=0.2)
        stamp(ctx, 'ONE MAN WITH A SAMPLER', tg, 100.4, y=LY + 60, size=64, red=(-1,))


def s_plan(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3d0b12'), (1, '#0b0b0b')])
    studio_gear(ctx, t, floor=1150)
    if tg < 116.3:
        sampler(ctx, 540, 1060, 1.0, t)
        draw_person(ctx, RZA, O_RZA, 540, 1580, 470, 'front', t, 'idle_talk' if tg > 107 else 'stand', 'happy', talk=tg > 107, phase=0.3)
        if tg < 107.3:
            label(ctx, 'ROBERT DIGGS', 'THE RZA', tg, 103.6, y=LY)
        elif tg < 110.1:
            label(ctx, 'THE CRAZY PLAN', None, tg, 107.4, y=LY)
        else:
            label(ctx, 'THE BEST MCs FROM EVERY PROJECT', 'ONE GROUP', tg, 110.2, y=LY)
    else:
        appear = [116.3, 117.3, 118.0, 119.7, 126.2, 127.1, 120.5, 121.7, 122.2]
        clan_line(ctx, t, tg, appear, y=1520, h=360)
        if tg < 123.7:
            label(ctx, 'THE CREW', 'COUSINS, FRIENDS... AND RIVALS', tg, 116.4, y=LY)
        else:
            stamp(ctx, 'AND THE TWO RIVALS', tg, 123.7, y=LY + 40, size=70, red=(-1,))


def s_family(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#ffd166'), (1, '#9d0208')])
    for k in range(6):
        fill_rrect(ctx, 170 + k * 125, 520, 100, 130, 6, '#fdfaf2', 0.8)    # family photo wall
        fill_ellipse(ctx, 220 + k * 125, 575, 22, 26, '#6b3e26', 0.8)
    rect(ctx, 0, 1150, W, H - 1150, '#7f5539')
    draw_person(ctx, GHOST, O_GHOST, 260, 1580, 460, 'r', t, 'stand', 'happy', phase=0.1)
    if tg > 131.2:
        draw_person(ctx, SOPHIA, O_SOPHIA, 440, 1580, 420, 'l', t, 'stand', 'happy', phase=0.4)
    draw_person(ctx, RZA, O_RZA, 660, 1580, 450, 'l', t, 'stand', 'neutral', phase=0.6)
    if tg > 135.5:
        draw_person(ctx, DIVINE, O_DIVINE, 860, 1580, 460, 'l', t, 'stand', 'serious', phase=0.8)
    if tg < 131.2:
        stamp(ctx, 'CLOSER THAN YOU THINK', tg, 128.0, y=LY + 230, size=66, red=(-1,))
    elif tg < 138.6:
        label(ctx, 'SOPHIA DIGGS', "SISTER OF THE RZA AND DIVINE (WU-TANG'S BUSINESS MAN)", tg, 131.3, y=LY)
    elif tg < 141.7:
        label(ctx, 'GHOST: "RZA\'S BROTHER-IN-LAW"', 'IN HIS OWN WORDS', tg, 138.7, y=LY)
    else:
        label(ctx, 'MARRIED?', 'REPORTS DIFFER', tg, 141.8, y=LY)


def s_meeting(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#2b2d42'), (1, '#111111')])
    fill_rrect(ctx, 380, 480, 320, 220, 10, '#1b263b')       # window
    line(ctx, 540, 480, 540, 700, 6, '#2b2d42'); line(ctx, 380, 590, 700, 590, 6, '#2b2d42')
    fill_ellipse(ctx, 610, 540, 24, 24, '#f1faee', 0.8)
    rect(ctx, 0, 1150, W, H - 1150, '#5c4033')
    fill_ellipse(ctx, 540, 900, 70, 12, '#ffd166', 0.6)       # hanging lamp
    line(ctx, 540, 700, 540, 890, 3, '#111')
    sway = 4 * math.sin(t * 2)
    draw_person(ctx, GHOST, O_GHOST, 230 + sway, 1580, 430, 'r', t, 'guard', 'angry', phase=0.1)
    draw_person(ctx, KIDA, O_KIDA, 360, 1560, 380, 'r', t, 'stand', 'serious', phase=0.3)
    draw_person(ctx, KIDB, O_KIDB, 720, 1560, 380, 'l', t, 'stand', 'serious', phase=0.7)
    draw_person(ctx, RAE, O_RAE, 850 - sway, 1580, 430, 'l', t, 'guard', 'angry', phase=0.5)
    if tg < 151.4:
        label(ctx, "THE FIRST MEETING", "AT THE RZA'S HOUSE", tg, 145.4, y=LY)
    elif tg < 156.4:
        label(ctx, 'ACCORDING TO THE RZA', 'BOTH SHOWED UP CARRYING GUNS', tg, 151.5, y=LY)
    else:
        stamp(ctx, 'ONE WRONG WORD...', tg, 156.5, y=LY + 40, size=76, red=(-1,))


def s_pitch(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3c096c'), (1, '#0b0b0b')])
    studio_gear(ctx, t, floor=1150)
    sampler(ctx, 540, 1080, 0.9, t)
    for k in range(30):
        hgt = 10 + 50 * abs(math.sin(t * 7 + k * 0.6))
        rect(ctx, 200 + k * 23, 960 - hgt / 2, 12, hgt, GOLD, 0.55)
    draw_person(ctx, RZA, O_RZA, 540, 1580, 440, 'front', t, 'idle_talk' if 163 < tg < 168 else 'dance', 'happy', talk=163 < tg < 168, phase=0.2)
    happy = tg > 171.1
    draw_person(ctx, GHOST, O_GHOST, 230, 1580, 420, 'r', t, 'clap' if happy else 'stand', 'happy' if happy else 'serious', phase=0.1)
    draw_person(ctx, RAE, O_RAE, 850, 1580, 420, 'l', t, 'clap' if happy else 'stand', 'happy' if happy else 'serious', phase=0.6)
    if tg < 163.6:
        label(ctx, 'THE BEATS', 'AND THE PITCH', tg, 159.4, y=LY)
    elif tg < 168.0:
        stamp(ctx, 'FORGET THE BEEF', tg, 163.6, y=LY + 40, size=78, red=(-1,))
    elif tg < 172.2:
        label(ctx, 'RAEKWON', '"RZA BROUGHT ALL THE FAMILIES TOGETHER"', tg, 168.1, y=LY)
    elif tg < 179.2:
        label(ctx, 'GHOSTFACE', '"BROTHERS WAS ALWAYS COOL"', tg, 172.3, y=LY)
    else:
        stamp(ctx, 'THE RHYMES CAME OUT', tg, 179.3, y=LY + 40, size=72, red=(-1,))


def s_chambers(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000000')])
    if tg < 193.9:
        moving_beams(ctx, t, n=4, top=240, bottom=1400, a=0.1)
        album_36(ctx, 540, 800, 0.9, t)
        label(ctx, 'NOVEMBER 1993', 'ENTER THE WU-TANG (36 CHAMBERS)', tg, 183.5, y=LY)
        crowd_backs(ctx, t, 21, acts=('hands_up', 'cheer'))
    else:
        studio_gear(ctx, t, floor=1150)
        draw_person(ctx, RAE, O_RAE, 300, 1580, 440, 'r', t, 'write', 'happy', phase=0.2)
        draw_person(ctx, GHOST, O_GHOST, 780, 1580, 450, 'l', t, 'write' if tg < 202 else 'idle_talk', 'happy', talk=tg > 202, phase=0.6)
        notebook(ctx, 400, 1150, 1.0, t, 0)
        notebook(ctx, 680, 1150, 1.0, t, 1)
        if tg < 200.6:
            stamp(ctx, 'THE RIVALS WRITE TOGETHER', tg, 193.9, y=LY + 40, size=62, red=(-1,))
        elif tg < 204.3:
            label(ctx, "RAE'S SLANG + GHOST'S STORIES", None, tg, 200.7, y=LY)
        else:
            stamp(ctx, 'LOCK + KEY', tg, 204.4, y=LY + 40, size=86, red=(-1,))


def s_guess(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, PURPLE), (1, '#10002b')])
    particles(ctx, t, n=24, seed=29, c='#e0aaff', a=0.5)
    p = 1 + 0.06 * math.sin(t * 5)
    ctx.save(); ctx.translate(540, 820); ctx.scale(p, p)
    text(ctx, '?', 0, 0, 340, GOLD, outline='#000', ow=10, shadow=True)
    ctx.restore()
    rect(ctx, 0, 1150, W, H - 1150, '#240046')
    draw_person(ctx, GHOST, O_GHOST, 540, 1580, 430, 'front', t, 'shrug', 'happy', phase=0.3)
    label(ctx, 'HOW MANY SONGS IS GHOST ON?', "RAEKWON'S FIRST SOLO ALBUM", tg, 206.9, y=LY)
    n = 3 - int(clamp(tg - 209.0, 0, 2.99))
    if tg > 209.0:
        fill_ellipse(ctx, 870, 1080, 70, 70, RED)
        text(ctx, str(n), 870, 1080, 80, '#fff')


def s_purple(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#5a189a'), (1, '#10002b')])
    particles(ctx, t, n=18, seed=31, c='#e0aaff', a=0.4)
    rect(ctx, 0, 1150, W, H - 1150, '#240046')
    if tg < 233.9:
        cassette(ctx, 540, 820, 1.1, t)
        if tg < 220.6:
            label(ctx, 'AUGUST 1, 1995', 'ONLY BUILT 4 CUBAN LINX...', tg, 212.3, y=LY)
        elif tg < 224.3:
            label(ctx, 'ON THE COVER', '"GUEST STARRING TONY STARKS" = GHOSTFACE', tg, 220.7, y=LY)
        elif tg < 226.9:
            pp = ease_out_back(clamp((tg - 224.4) / 0.3))
            ctx.save(); ctx.translate(540, 560); ctx.scale(pp, pp)
            text(ctx, '14 / 18', 0, 0, 150, GOLD, outline='#000', ow=10, shadow=True)
            text(ctx, 'TRACKS WITH GHOST', 0, 100, 44, '#fff', outline='#000', ow=6)
            ctx.restore()
        elif tg < 229.4:
            label(ctx, 'NICKNAME', '"THE PURPLE TAPE"', tg, 227.0, y=LY)
        else:
            stamp(ctx, 'A MOVIE, NOT A SOLO', tg, 229.4, y=LY + 40, size=70, red=(-1,))
        draw_person(ctx, RAE, O_RAE_MIC, 260, 1580, 420, 'r', t, 'mic', 'happy', talk=True, phase=0.2)
        draw_person(ctx, GHOST, O_GHOST_MIC, 820, 1580, 430, 'l', t, 'mic', 'happy', talk=True, phase=0.6)
    else:
        fill_rrect(ctx, 340, 640, 400, 400, 14, '#6c757d')
        fill_rrect(ctx, 370, 670, 340, 340, 10, '#adb5bd')
        text(ctx, 'IRONMAN', 540, 840, 64, '#111')
        draw_person(ctx, GHOST, O_GHOST_MIC, 330, 1580, 440, 'r', t, 'mic', 'happy', talk=True, phase=0.2)
        draw_person(ctx, RAE, O_RAE_MIC, 750, 1580, 430, 'l', t, 'cheer_one' if tg > 240.9 else 'stand', 'happy', phase=0.6)
        if tg < 240.9:
            label(ctx, '1996', "GHOSTFACE'S IRONMAN", tg, 234.0, y=LY)
        else:
            label(ctx, 'ALL OVER IT: RAEKWON', 'THE RIVALS SHARE EVERY RECORD', tg, 241.0, y=LY)


def s_show(ctx, t, tg):
    if tg < 262.4:
        couch_room(ctx, t)
        tv(ctx, 190, 600, 700, 420, t)
        fill_ellipse(ctx, 400, 760, 30, 36, '#111'); fill_rrect(ctx, 365, 795, 70, 150, 18, '#111')
        fill_ellipse(ctx, 680, 760, 30, 36, '#111'); fill_rrect(ctx, 645, 795, 70, 150, 18, '#111')
        if 257.0 < tg < 259.5 and int(t * 6) % 2:
            star(ctx, 460, 830, 28, 10, 8, t, '#ffd166', 0.9)
        text(ctx, 'THE DRAMA (2019)', 540, 990, 24, '#fff')
        draw_person(ctx, FAN1, O_FAN1, 360, 1560, 420, 'back', t, 'shrug' if tg > 259.6 else 'stand', 'shock', phase=0.2)
        draw_person(ctx, FAN2, O_FAN2, 720, 1560, 400, 'back', t, 'point' if tg > 259.6 else 'stand', 'shock', phase=0.6)
        if tg < 253.4:
            label(ctx, '2019 · HULU', 'WU-TANG: AN AMERICAN SAGA', tg, 246.7, y=LY)
        elif tg < 259.6:
            label(ctx, 'ON THE SHOW', 'GHOST + RAE = DEADLY ENEMIES', tg, 253.5, y=LY)
        else:
            stamp(ctx, 'WAIT... REAL?', tg, 259.7, y=LY + 40, size=80, red=(-1,))
    else:
        from scenes_podcasts import pod_set, pod_table
        pod_set(ctx, t, neon='#7b2cbf', sign='PODCAST')
        pod_table(ctx, t, seats=2)
        draw_person(ctx, GHOST, O_GHOST, 300, 1560, 430, 'r', t, 'idle_talk', 'serious', talk=True, phase=0.2)
        draw_person(ctx, Person('#5a3424', 'bald', '#0d0907', facial='beard', build=1.2),
                    O_(shirt='#2b2d42', pants='#111', shoes='#fff', tag='HOST', fit='baggy'),
                    780, 1560, 420, 'l', t, 'clap', 'happy', phase=0.6)
        if tg < 266.8:
            stamp(ctx, '"ME AND RAE NEVER HAD BEEF"', tg, 262.5, y=LY + 40, size=56, red=(-1,))
        elif tg < 269.4:
            label(ctx, 'GHOSTFACE', '"THE CHARACTERS GOT SWITCHED AROUND"', tg, 266.9, y=LY)
        else:
            stamp(ctx, 'SO WHAT IS TRUE?', tg, 269.5, y=LY + 40, size=78, red=(-1,))


def s_verdict(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1d3557'), (1, '#0b0b0b')])
    particles(ctx, t, n=14, seed=37, c='#ffffff', a=0.25)
    rect(ctx, 0, 1220, W, H - 1220, '#14213d')
    label(ctx, "WHAT'S ON THE RECORD", None, tg, 271.2, y=LY)
    verdict_card(ctx, 600, 'RIVAL PROJECTS', 'REAL', '#2a9d8f', tg, 273.4)
    verdict_card(ctx, 730, 'A WAR BETWEEN PROJECTS', "GHOST'S WORDS", GOLD, tg, 277.7)
    verdict_card(ctx, 860, "SHOTS AT GHOST'S HOME", "RAE'S ACCOUNT", GOLD, tg, 281.7)
    verdict_card(ctx, 990, 'GHOST VS RAE, FACE TO FACE', 'NO RECORD', RED, tg, 286.2)
    if tg > 291.7:
        chip(ctx, 'THAT PART = THE TV SHOW', 540, 1120, tg, 291.7, bg=RED, fg='#fff', size=30)
    draw_person(ctx, Person('#8d5524', 'short', '#0d0907', glasses=True, build=1.0),
                O_(shirt='#f1faee', jacket='#2b2d42', pants='#2b2d42', shoes='#111', tie='#d62828', collar=True,
                   tag='FACT CHECK'), 540, 1600, 360, 'front', t, 'point', 'serious', phase=0.3)


def s_verzuz(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#10002b'), (1, '#000000')])
    stage_rig(ctx, t, floor=1150)
    moving_beams(ctx, t, n=5, top=240, bottom=1500, a=0.12)
    fill_rrect(ctx, 300, 470, 480, 110, 14, '#111')
    on = int(t * 2) % 2
    text(ctx, 'VERZUZ', 540, 525, 70, GOLD if on else '#e0aaff')
    battle = 'mic' if tg > 299 else 'stand'
    draw_person(ctx, RAE, O_RAE_MIC, 300, 1200, 380, 'front', t, battle, 'happy', talk=tg > 299, phase=0.2)
    draw_person(ctx, GHOST, O_GHOST_MIC, 780, 1200, 390, 'front', t, 'cheer' if tg > 310 else battle, 'happy',
                talk=tg > 299, phase=0.6)
    crowd_backs(ctx, t, 41, acts=('hands_up', 'cheer'))
    if tg < 299.1:
        label(ctx, 'MARCH 20, 2021', 'VERZUZ BATTLE', tg, 296.5, y=650)
    elif tg < 303.7:
        label(ctx, 'RAEKWON VS GHOSTFACE', '20 ROUNDS · LIVE ONLINE', tg, 299.2, y=650)
    elif tg < 307.4:
        stamp(ctx, 'FINALLY AT WAR', tg, 303.8, y=680, size=78, red=(-1,))
    elif tg < 310.1:
        stamp(ctx, 'NOT GUNS. SONGS.', tg, 307.5, y=680, size=78, red=(-1,))
    else:
        stamp(ctx, 'BROTHERHOOD > BEEF', tg, 310.2, y=680, size=78, red=(-1,))


def s_outro(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#111111'), (1, '#0b0b0b')])
    moving_beams(ctx, t, n=3, top=240, bottom=1600, a=0.08)
    particles(ctx, t, n=20, seed=53, c=GOLD, a=0.35)
    cassette(ctx, 540, 1250, 0.6, t)
    outro_lines(ctx, t, GOLD, RED)


SLIDES = [
    dict(name='01_the_question', title='THE QUESTION', start=0.0, end=23.5, fn=s_hook, trivia=True),
    dict(name='02_staten_island', title='STATEN ISLAND', start=23.5, end=53.0, fn=s_island),
    dict(name='03_junior_high', title='JUNIOR HIGH', start=53.0, end=63.1, fn=s_school),
    dict(name='04_bad_blood', title='BAD BLOOD', start=63.1, end=77.3, fn=s_badblood),
    dict(name='05_the_feud', title='THE FEUD', start=77.3, end=95.3, fn=s_feud),
    dict(name='06_the_answer', title='THE ANSWER', start=95.3, end=103.5, fn=s_how),
    dict(name='07_the_plan', title="THE RZA'S PLAN", start=103.5, end=127.9, fn=s_plan),
    dict(name='08_family_ties', title='FAMILY TIES', start=127.9, end=145.2, fn=s_family),
    dict(name='09_first_meeting', title='THE FIRST MEETING', start=145.2, end=159.3, fn=s_meeting),
    dict(name='10_the_pitch', title='THE PITCH', start=159.3, end=183.3, fn=s_pitch),
    dict(name='11_36_chambers', title='36 CHAMBERS', start=183.3, end=206.8, fn=s_chambers),
    dict(name='12_guess_it', title='GUESS IT', start=206.8, end=212.2, fn=s_guess),
    dict(name='13_purple_tape', title='THE PURPLE TAPE', start=212.2, end=246.4, fn=s_purple),
    dict(name='14_the_tv_show', title='THE TV SHOW', start=246.4, end=271.0, fn=s_show),
    dict(name='15_the_verdict', title='THE VERDICT', start=271.0, end=293.3, fn=s_verdict),
    dict(name='16_verzuz', title='VERZUZ', start=293.3, end=315.1, fn=s_verzuz),
    dict(name='17_stay_tuned', title='STAY TUNED', start=315.1, end=318.98, fn=s_outro),
]
