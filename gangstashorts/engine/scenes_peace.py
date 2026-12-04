"""Scenes for: How hip hop saved kids from gangs, guns and drugs (long-form A, ~3:49)."""
from batch2_common import *
from scenes_nwa import label, stamp, night_city
from scenes_eminem import chip

PREFIX = 'gangstashorts_hiphop_peace'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#ffcc00', red='#e63946', black='#0b0b0b')
RED = '#e63946'
GOLD = '#ffcc00'
LY = 470

# approximate looks only, no real likeness
BENJIE = Person('#5a3424', 'afro', '#0d0907', build=1.0, heritage='black')
MELENDEZ = Person('#c68642', 'long', '#1a0f0a', facial='mustache', build=1.0, heritage='latino')
G1 = Person('#8d5524', 'afro', '#0d0907', build=1.1)
G2 = Person('#c68642', 'short', '#1a0f0a', facial='mustache', build=1.05)
G3 = Person('#6b3e26', 'afro', '#0d0907', facial='goatee', build=1.15)
HERC = Person('#4f2c1d', 'afro', '#0d0907', build=1.35, heritage='black')
KIDA = Person('#6b3e26', 'afro', '#0d0907', build=0.85)
KIDB = Person('#c68642', 'curly', '#1a0f0a', female=True, build=0.85)
SCOTT = Person('#6b3e26', 'short', '#0d0907', facial='mustache', build=1.05, heritage='black')
KRS = Person('#5a3424', 'short', '#0d0907', build=1.2, heritage='black')
CHUCK = Person('#5a3424', 'short', '#0d0907', facial='mustache', build=1.1, heritage='black')
LYTE = Person('#6b3e26', 'short', '#0d0907', female=True, earrings='#ffcc00', build=0.9, heritage='black')
HEAVYD = Person('#6b3e26', 'short', '#0d0907', build=1.6, heritage='black')
DRE = Person('#6b3e26', 'short', '#0d0907', facial='goatee', build=1.1, heritage='black')
EAZY = Person('#8d5524', 'curly', '#0d0907', build=0.85, heritage='black')
HAMMER = Person('#6b3e26', 'fade', '#0d0907', build=1.05, heritage='black')
NIPSEY = Person('#6b3e26', 'cornrows', '#0d0907', facial='beard', build=1.05, heritage='black')
GROSS = Person('#f1c27d', 'short', '#3d2b1f', facial='beard', build=1.05)

VEST = dict(jacket='#3d5a80', fit='baggy', tex={'jacket': 'denim', 'pants': 'denim'})
O_BENJIE = O_(shirt='#f1faee', pants='#1d3557', shoes='#111', tag='BLACK BENJIE', **VEST)
O_MELENDEZ = O_(shirt='#f4a261', pants='#1d3557', shoes='#111', tag='BENJAMIN MELENDEZ', **VEST)
O_G1 = O_(shirt='#2b2d42', pants='#1d3557', shoes='#111', **VEST)
O_G2 = O_(shirt='#9d0208', pants='#1d3557', shoes='#111', **VEST)
O_G3 = O_(shirt='#ffbe0b', pants='#1d3557', shoes='#111', **VEST)
O_HERC = O_(shirt='#f1faee', pants='#111', shoes='#fff', tag='KOOL HERC', fit='baggy', chain='gold')
O_KIDA = O_(shirt='#e63946', pants='#1d3557', shoes='#fff', fit='baggy')
O_KIDB = O_(shirt='#ffbe0b', pants='#1d3557', shoes='#fff')
O_SCOTT = O_(shirt='#111111', jacket='#6c757d', pants='#111', shoes='#fff', tag='SCOTT LA ROCK', fit='baggy')
O_KRS = O_(shirt='#2a9d8f', pants='#111', shoes='#111', tag='KRS-ONE', fit='baggy', hat=('cap', '#111'))
O_CHUCK = O_(shirt='#111111', pants='#111', shoes='#111', tag='PUBLIC ENEMY', fit='baggy', hat=('cap', '#111'))
O_LYTE = O_(shirt='#7b2cbf', pants='#111', shoes='#fff', tag='MC LYTE', chain='gold')
O_HEAVYD = O_(shirt='#f1faee', pants='#111', shoes='#fff', tag='HEAVY D', fit='baggy')
O_DRE = O_(shirt='#111111', pants='#111', shoes='#fff', tag='DR. DRE', fit='baggy', hat=('cap', '#111'))
O_EAZY = O_(shirt='#111111', jacket='#111', pants='#111', shoes='#fff', tag='EAZY-E', fit='baggy', hat=('cap', '#111'))
O_HAMMER = O_(shirt='#ffbe0b', pants='#7b2cbf', shoes='#111', tag='MC HAMMER', fit='baggy')
O_NIPSEY = O_(shirt='#1d3557', pants='#111', shoes='#fff', tag='NIPSEY HUSSLE', fit='baggy', chain='gold')
O_GROSS = O_(shirt='#f1faee', jacket='#2b2d42', pants='#2b2d42', shoes='#111', tag='DAVID GROSS', collar=True)


# ------------------------------------------------------------------ helpers
def bronx(ctx, t, burning=False, sky=('#3d405b', '#1b1b1b')):
    vgrad(ctx, 0, 0, W, H, [(0, sky[0]), (1, sky[1])])
    for k in range(5):
        x = 140 + k * 170
        hgt = 380 + (k % 3) * 80
        rect(ctx, x, 1150 - hgt, 150, hgt, ['#9c6644', '#7f5539', '#b08968'][k % 3])
        for r in range(int(hgt / 80)):
            for c in range(2):
                broken = (r + c + k) % 4 == 0
                fill_rrect(ctx, x + 20 + c * 65, 1150 - hgt + 25 + r * 80, 45, 50, 3, '#1b1b1b' if broken else '#ffd166', 0.9)
        if burning and k % 2 == 0:
            for f in range(5):
                fx = x + 30 + f * 22
                fy = 1150 - hgt - 10
                fh = 50 + 30 * abs(math.sin(t * 6 + f + k))
                poly(ctx, [(fx - 14, fy + 20), (fx, fy - fh), (fx + 14, fy + 20)], '#f77f00', 0.85)
            for s in range(4):
                fill_ellipse(ctx, x + 75 + 25 * math.sin(t + s), 1150 - hgt - 120 - s * 60 - (t * 30 % 60), 60 + s * 10, 30, '#6c757d', 0.35)
    rect(ctx, 0, 1150, W, H - 1150, '#343a40')


def treaty(ctx, x, y, s, tg, appear):
    if tg < appear:
        return
    p = ease_out_back(clamp((tg - appear) / 0.35))
    ctx.save(); ctx.translate(x, y); ctx.scale(p * s, p * s)
    fill_rrect(ctx, -160, -200, 320, 400, 8, '#fdfaf2')
    text(ctx, 'PEACE TREATY', 0, -150, 34, '#111')
    for r in range(6):
        line(ctx, -120, -90 + r * 40, 120 - (r % 2) * 40, -90 + r * 40, 3, '#adb5bd')
    for k in range(int(clamp((tg - appear) * 3, 0, 8))):
        line(ctx, -120 + (k % 4) * 65, 120 + (k // 4) * 35, -80 + (k % 4) * 65, 110 + (k // 4) * 35, 4, '#1d3557')
    ctx.restore()


def candle(ctx, x, y, t, s=1.0):
    fill_rrect(ctx, x - 12 * s, y - 60 * s, 24 * s, 60 * s, 4, '#fdfaf2')
    fh = 22 * s + 4 * math.sin(t * 9 + x)
    fill_ellipse(ctx, x, y - 60 * s - fh / 2, 9 * s, fh / 2 + 4, '#ffbe0b')
    radial_glow(ctx, x, y - 70 * s, 60 * s, '#ffbe0b', 0.25)


def record(ctx, x, y, r, t, lab='#e63946', txt=''):
    fill_ellipse(ctx, x, y, r, r, '#111')
    for k in range(1, 5):
        ctx.new_path(); ctx.arc(x, y, r * (0.45 + k * 0.12), 0, 2 * math.pi); ctx.set_line_width(2); col(ctx, '#333'); ctx.stroke()
    fill_ellipse(ctx, x, y, r * 0.38, r * 0.38, lab)
    ctx.save(); ctx.translate(x, y); ctx.rotate(t * 1.5)
    text(ctx, txt, 0, 0, fit_size(ctx, txt, r * 0.62, 26), '#fff')
    ctx.restore()


def street_sign(ctx, x, y, s1, s2=None):
    line(ctx, x, y, x, y + 500, 10, '#6c757d')
    fill_rrect(ctx, x - 230, y - 40, 460, 80, 8, '#2d6a4f')
    rrect(ctx, x - 225, y - 35, 450, 70, 6); ctx.set_line_width(3); col(ctx, '#fff'); ctx.stroke()
    text(ctx, s1, x, y, fit_size(ctx, s1, 420, 40), '#fff')
    if s2:
        fill_rrect(ctx, x - 180, y + 50, 360, 64, 8, '#2d6a4f')
        text(ctx, s2, x, y + 82, fit_size(ctx, s2, 330, 32), '#fff')


# ------------------------------------------------------------------ scenes
def s_hook(ctx, t, tg):
    dark = clamp((tg - 13.5) / 1.5) * (1 - clamp((tg - 20.4) / 1.0))
    bronx(ctx, t, burning=tg > 16)
    if tg < 13.5:
        draw_person(ctx, G1, O_G1, 200, 1580, 430, 'r', t, 'guard', 'angry', phase=0.1)
        draw_person(ctx, G2, O_G2, 880, 1580, 430, 'l', t, 'guard', 'angry', phase=0.5)
        draw_person(ctx, BENJIE, O_BENJIE, 540, 1580, 440, 'front', t, 'waves' if tg < 10 else 'stand', 'serious', phase=0.3)
        if tg < 10.3:
            label(ctx, 'THE BRONX · DECEMBER 1971', 'CORNELL "BLACK BENJIE" BENJAMIN', tg, 0.1, y=620)
        else:
            label(ctx, 'THE PEACEMAKER', 'OF THE GHETTO BROTHERS', tg, 10.4, y=620)
    elif tg < 20.4:
        rect(ctx, 0, 0, W, H, '#000', 0.55 * dark)
        for k in range(5):
            candle(ctx, 340 + k * 100, 1300, t)
        if tg < 16.2:
            stamp(ctx, 'HE NEVER CAME HOME', tg, 13.6, y=720, size=72, red=(-1,))
        else:
            for k, (P, O) in enumerate(((G1, O_G1), (G3, O_G3), (G2, O_G2))):
                draw_person(ctx, P, O, 300 + k * 240, 1580, 420, 'front', t, 'guard', 'angry', phase=k * 0.3)
            stamp(ctx, 'THE BRONX WAITS FOR WAR', tg, 16.3, y=720, size=62, red=(-1,))
    else:
        for k in range(5):
            candle(ctx, 340 + k * 100, 1300, t)
        if tg < 25.1:
            stamp(ctx, 'IT HELPED GIVE BIRTH TO HIP HOP', tg, 20.5, y=720, size=54, red=(-2, -1))
        elif tg < 30.9:
            label(ctx, 'CAN MUSIC SAVE KIDS', 'FROM GANGS, GUNS AND DRUGS?', tg, 25.2, y=620)
        else:
            label(ctx, 'STAY TO THE END', 'THE ANSWER ISN\'T WHAT YOU THINK', tg, 31.0, y=620)


def s_seventies(ctx, t, tg):
    bronx(ctx, t, burning=True, sky=('#9d0208', '#1b1b1b'))
    cars_pass(ctx, t, 1280, n=1, L=260, seed=5, kinds=('sedan',))
    pigeons(ctx, t, 1180, n=3, x0=160, dx=60)
    for k, (P, O) in enumerate(((G1, O_G1), (G3, O_G3), (G2, O_G2))):
        draw_person(ctx, P, O, 250 + k * 280, 1580, 420, 'r' if k < 1 else 'l', t, 'stand' if tg < 41 else 'guard', 'angry', phase=k * 0.3)
    if tg < 38.0:
        label(ctx, 'THE BRONX, EARLY 1970s', None, tg, 34.6, y=LY)
    elif tg < 41.0:
        label(ctx, 'BUILDINGS BURNING · JOBS GONE', None, tg, 38.1, y=LY)
    elif tg < 43.5:
        stamp(ctx, 'GANGS RUN THE BLOCKS', tg, 41.1, y=LY + 40, size=72, red=(-1,))
    else:
        stamp(ctx, 'WRONG COLORS = DANGER', tg, 43.6, y=LY + 40, size=66, red=(-1,))


def s_peace(ctx, t, tg):
    if tg < 61.0:
        bronx(ctx, t)
        fill_rrect(ctx, 300, 800, 480, 350, 6, '#b08968')
        fill_rrect(ctx, 360, 820, 360, 70, 8, '#1d3557')
        text(ctx, 'BOYS CLUB · HOE AVE', 540, 855, 34, '#fff')
        fill_rrect(ctx, 490, 980, 100, 170, 4, '#6d4c41')
        draw_person(ctx, MELENDEZ, O_MELENDEZ, 540, 1580, 470, 'front', t, 'point' if tg > 54.8 else 'stand', 'serious', talk=True, phase=0.2)
        if tg < 54.8:
            label(ctx, 'BENJAMIN MELENDEZ', 'LEADER OF THE GHETTO BROTHERS', tg, 49.6, y=LY)
        elif tg < 56.4:
            stamp(ctx, 'NO REVENGE', tg, 54.9, y=LY + 40, size=96, red=(-1,))
        else:
            label(ctx, 'A PEACE MEETING', 'BOYS CLUB ON HOE AVENUE', tg, 56.5, y=LY)
    elif tg < 73.3:
        vgrad(ctx, 0, 0, W, H, [(0, '#6c584c'), (1, '#3d2b1f')])
        rect(ctx, 0, 1150, W, H - 1150, '#8d6e63')
        fill_rrect(ctx, 260, 1080, 560, 90, 10, '#5c4033')
        treaty(ctx, 540, 880, 0.8, tg, 64.8)
        for k, (P, O) in enumerate(((G1, O_G1), (G2, O_G2), (MELENDEZ, O_MELENDEZ), (G3, O_G3))):
            draw_person(ctx, P, O, 200 + k * 230, 1600, 400, 'front', t, 'clap' if tg > 66 else 'stand', 'happy' if tg > 66 else 'serious', phase=k * 0.3)
        if tg < 64.8:
            label(ctx, 'RIVAL GANGS', 'IN THE SAME ROOM', tg, 61.1, y=LY)
        elif tg < 66.9:
            stamp(ctx, 'THEY SIGN A TRUCE', tg, 64.9, y=LY + 40, size=76, red=(-1,))
        elif tg < 70.9:
            label(ctx, 'NOT THE END OF ALL VIOLENCE', 'BUT SOMETHING CHANGES', tg, 67.0, y=LY)
        else:
            label(ctx, 'KIDS CROSS BLOCKS AGAIN', None, tg, 71.0, y=LY)
    else:
        bronx(ctx, t, sky=('#ffb703', '#e85d04'))
        speaker_stack(ctx, 160, 1150, t, h=380)
        speaker_stack(ctx, 920, 1150, t, h=380)
        crowd_backs(ctx, t, 31, acts=('dance', 'cheer'))
        if tg < 76.8:
            label(ctx, 'PARTIES INSTEAD OF FIGHTS', None, tg, 73.4, y=LY)
        else:
            stamp(ctx, 'THE PARTIES CHANGE THE WORLD', tg, 76.9, y=LY + 40, size=58, red=(-1,))


def s_herc(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3c096c'), (1, '#10002b')])
    moving_beams(ctx, t, n=4, top=240, bottom=1150, a=0.12)
    rect(ctx, 0, 1150, W, H - 1150, '#5a189a')
    if tg < 95.7:
        turntables(ctx, 540, 1080, t, w=460)
        speaker_stack(ctx, 160, 1150, t, h=420)
        speaker_stack(ctx, 920, 1150, t, h=420)
        draw_person(ctx, HERC, O_HERC, 540, 1580, 480, 'front', t, 'dance', 'happy', phase=0.2)
        if tg < 85.6:
            label(ctx, 'AUGUST 1973', '1520 SEDGWICK AVENUE', tg, 81.3, y=LY)
        elif tg < 90.9:
            label(ctx, 'DJ KOOL HERC', 'A BACK-TO-SCHOOL PARTY', tg, 85.7, y=LY)
        else:
            label(ctx, 'HE LOOPS THE BREAKS', 'WHERE EVERYBODY DANCES HARDEST', tg, 91.0, y=LY)
    else:
        draw_person(ctx, KIDA, O_KIDA, 360, 1580, 400, 'r', t, 'dance', 'happy', phase=0.1)
        draw_person(ctx, G2, O_G2, 720, 1580, 430, 'l', t, 'dance', 'happy', phase=0.6)
        crowd_backs(ctx, t, 37, acts=('cheer', 'clap'))
        if tg < 99.7:
            stamp(ctx, 'FIGHTS -> DANCE BATTLES', tg, 95.8, y=LY + 40, size=62, red=(-1,))
        elif tg < 106.9:
            label(ctx, 'MANY PIONEERS SAY:', 'RESPECT = MOVES, RHYMES, TURNTABLES', tg, 99.8, y=LY)
        elif tg < 108.5:
            stamp(ctx, 'NOT YOUR FISTS', tg, 107.0, y=LY + 40, size=86, red=(-1,))
        else:
            label(ctx, 'BUT WHAT HAPPENS', 'WHEN THE GUNS COME BACK?', tg, 108.6, y=LY)


def s_scott(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#03045e'), (1, '#000')])
    night_city(ctx, t, y=1150, seed=9)
    rect(ctx, 0, 1150, W, H - 1150, '#1b1b1b')
    if tg < 122.6:
        turntables(ctx, 540, 1090, t, w=420)
        draw_person(ctx, SCOTT, O_SCOTT, 540, 1580, 460, 'front', t, 'stand' if tg < 116.7 else 'waves', 'serious', phase=0.2)
        if tg < 116.7:
            label(ctx, 'THE BRONX · AUGUST 1987', None, tg, 113.7, y=LY)
        else:
            label(ctx, 'SCOTT LA ROCK', 'BOOGIE DOWN PRODUCTIONS · TRIES TO CALM A FIGHT', tg, 116.8, y=LY)
    else:
        rect(ctx, 0, 0, W, H, '#000', 0.4)
        for k in range(6):
            candle(ctx, 290 + k * 100, 1300, t)
        record(ctx, 540, 1000, 120, t, lab=GOLD, txt='')
        if tg < 125.6:
            label(ctx, 'SHOT AND KILLED', 'HE WAS 25', tg, 122.7, y=LY)
        else:
            draw_person(ctx, KRS, O_KRS, 540, 1600, 450, 'front', t, 'stand', 'sad' if tg < 129 else 'serious', phase=0.2)
            if tg < 131.1:
                label(ctx, 'KRS-ONE', 'CRUSHED... THEN AN IDEA', tg, 125.7, y=LY)
            else:
                stamp(ctx, 'WHAT DOES HE DO?', tg, 131.2, y=LY + 40, size=76, red=(-1,))


def s_selfdestruct(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#2b2d42'), (1, '#0b0b0b')])
    studio_gear(ctx, t, floor=1150)
    cast = [(KRS, O_KRS), (CHUCK, O_CHUCK), (LYTE, O_LYTE), (HEAVYD, O_HEAVYD)]
    for k, (P, O) in enumerate(cast):
        if tg > 135.0 + k * 2.2:
            draw_person(ctx, P, O, 210 + k * 220, 1580, 420, 'front', t, 'mic' if tg > 148 else 'stand', 'happy', talk=tg > 148, phase=k * 0.3)
    if tg < 139.5:
        label(ctx, 'JANUARY 1989', 'KRS-ONE CALLS NEW YORK\'S BIGGEST RAPPERS', tg, 133.8, y=LY)
    elif tg < 144.5:
        for k, (nm, ap) in enumerate((('PUBLIC ENEMY', 139.5), ('KOOL MOE DEE', 140.7), ('MC LYTE', 141.5), ('DOUG E. FRESH', 142.5), ('HEAVY D', 143.5))):
            chip(ctx, nm, 540, 450 + k * 70, tg, ap, bg=[GOLD, '#fff', RED, '#fff', GOLD][k], fg='#111' if k != 2 else '#fff', size=28)
    elif tg < 148.1:
        label(ctx, 'THE STOP THE VIOLENCE MOVEMENT', None, tg, 144.6, y=LY)
    elif tg < 150.6:
        record(ctx, 540, 820, 170, t, lab=RED, txt='SELF DESTRUCTION')
    elif tg < 155.3:
        stamp(ctx, '#1 RAP SONG · 10 WEEKS', tg, 150.7, y=LY + 40, size=66, red=(0,))
    else:
        label(ctx, 'MONEY TO THE NATIONAL URBAN LEAGUE', 'TO HELP YOUNG PEOPLE', tg, 155.4, y=LY)


def s_samegang(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#ffb703'), (1, '#fb8500')])
    fill_ellipse(ctx, 800, 600, 100, 100, '#fff3b0', 0.9)
    for x in (180, 900):
        line(ctx, x, 560, x, 1150, 12, '#6d4c41')
        for a in range(6):
            line(ctx, x, 560, x + 150 * math.cos(a + 0.1 * math.sin(t)), 560 + 60 * math.sin(a), 14, '#2d6a4f')
    rect(ctx, 0, 1150, W, H - 1150, '#3a3a3a')
    lowrider_lane(ctx, t, 1270, n=2, L=280, seed=5)
    for k, (P, O) in enumerate(((DRE, O_DRE), (EAZY, O_EAZY), (HAMMER, O_HAMMER))):
        draw_person(ctx, P, O, 280 + k * 260, 1580, 430, 'front', t, 'mic' if tg > 169 else 'stand', 'serious', talk=tg > 169, phase=k * 0.3)
    if tg < 162.0:
        label(ctx, 'THE WEST COAST ANSWERS', '1990', tg, 159.6, y=LY)
    elif tg < 169.0:
        label(ctx, '"WE\'RE ALL IN THE SAME GANG"', 'DR. DRE · EAZY-E · ICE-T · MC HAMMER & MORE', tg, 162.1, y=LY)
    elif tg < 173.4:
        stamp(ctx, 'PUT THE GUNS DOWN', tg, 171.9, y=LY + 40, size=80, red=(-1,))
    else:
        label(ctx, 'GRAMMY NOMINATED', None, tg, 173.5, y=LY)


def s_vector(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#caf0f8'), (1, '#90e0ef')])
    rect(ctx, 0, 1150, W, H - 1150, '#adb5bd')
    if tg < 182.6:
        bronx(ctx, t, sky=('#1d3557', '#0b0b0b'))
        record(ctx, 540, 820, 150, t, lab=GOLD, txt='RECORDS')
        line(ctx, 420, 700, 660, 940, 12, RED)
        if tg < 180.4:
            stamp(ctx, 'WHAT MOST PEOPLE MISS', tg, 175.9, y=LY + 40, size=66, red=(-1,))
        else:
            stamp(ctx, 'IT HAPPENED ON THE BLOCK', tg, 180.5, y=LY + 40, size=62, red=(-1,))
        return
    fill_rrect(ctx, 180, 560, 720, 560, 10, '#f1faee')
    fill_rrect(ctx, 230, 600, 620, 90, 8, '#1d3557')
    text(ctx, 'VECTOR 90', 540, 645, 50, '#fff')
    for k in range(3):
        fill_rrect(ctx, 230 + k * 210, 760, 180, 120, 8, '#2b2d42')
        for r in range(4):
            rect(ctx, 250 + k * 210, 780 + r * 22, 60 + 60 * abs(math.sin(t * 2 + r + k)), 8, '#90e0ef')
        fill_rrect(ctx, 260 + k * 210, 890, 120, 14, 4, '#495057')
    draw_person(ctx, NIPSEY, O_NIPSEY, 300, 1580, 450, 'r', t, 'point', 'happy', talk=True, phase=0.2)
    draw_person(ctx, GROSS, O_GROSS, 780, 1580, 440, 'l', t, 'clap' if tg > 192 else 'stand', 'happy', phase=0.6)
    draw_person(ctx, KIDA, O_KIDA, 540, 1580, 330, 'back', t, 'write', 'happy', phase=0.4)
    if tg < 185.7:
        label(ctx, 'FEBRUARY 2018', 'CRENSHAW, LOS ANGELES', tg, 182.7, y=LY)
    elif tg < 192.3:
        label(ctx, 'NIPSEY HUSSLE + DAVID GROSS', 'OPEN VECTOR 90', tg, 185.8, y=LY)
    elif tg < 196.7:
        label(ctx, 'CO-WORKING SPACE + STEM CENTER', 'FOR NEIGHBORHOOD KIDS', tg, 192.4, y=LY)
    else:
        stamp(ctx, 'A PATH INTO TECH', tg, 196.8, y=LY + 40, size=80, red=(-1,))


def s_answer(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#ffbe0b'), (1, '#e85d04')])
    if tg < 216.5:
        stage_rig(ctx, t, floor=1150)
        draw_person(ctx, KIDB, O_KIDB, 360, 1400, 380, 'front', t, 'mic', 'happy', talk=True, phase=0.2)
        draw_person(ctx, KIDA, O_KIDA, 720, 1400, 370, 'front', t, 'dance', 'happy', phase=0.6)
        crowd_backs(ctx, t, 43, acts=('cheer', 'clap'))
        if tg < 205.7:
            label(ctx, 'SO DID HIP HOP SAVE KIDS?', None, tg, 201.4, y=LY)
        elif tg < 208.8:
            label(ctx, 'IT DIDN\'T STOP ALL VIOLENCE', 'NOTHING COULD', tg, 205.8, y=LY)
        elif tg < 211.9:
            label(ctx, 'BUT IT GAVE KIDS', 'SOMETHING NO GANG COULD', tg, 208.9, y=LY)
        else:
            stamp(ctx, 'A STAGE. A VOICE.', tg, 212.0, y=LY + 40, size=78, red=(-1,))
    else:
        bronx(ctx, t, sky=('#ffbe0b', '#e85d04'))
        street_sign(ctx, 540, 720, 'CORNELL "BLACK BENJIE"', 'BENJAMIN WAY')
        for k in range(5):
            candle(ctx, 340 + k * 100, 1300, t)
        draw_person(ctx, KIDA, O_KIDA, 300, 1580, 360, 'r', t, 'stand', 'happy', phase=0.2)
        draw_person(ctx, KIDB, O_KIDB, 780, 1580, 350, 'l', t, 'stand', 'happy', phase=0.6)
        if tg < 220.2:
            label(ctx, 'REMEMBER BLACK BENJIE?', 'HIS CORNER IS NAMED AFTER HIM (2023)', tg, 216.6, y=LY)
        else:
            stamp(ctx, 'PEACE STARTED THE MUSIC', tg, 220.3, y=LY + 40, size=64, red=(-1,))


def s_outro(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#111111'), (1, '#0b0b0b')])
    moving_beams(ctx, t, n=3, top=240, bottom=1600, a=0.08)
    particles(ctx, t, n=20, seed=53, c=GOLD, a=0.35)
    record(ctx, 540, 1250, 120, t, lab=GOLD, txt='PEACE')
    outro_lines(ctx, t, GOLD, RED)


SLIDES = [
    dict(name='01_black_benjie', title='BLACK BENJIE', start=0.0, end=34.5, fn=s_hook, trivia=True),
    dict(name='02_the_bronx', title='THE BRONX', start=34.5, end=47.6, fn=s_seventies),
    dict(name='03_the_truce', title='THE TRUCE', start=47.6, end=81.2, fn=s_peace),
    dict(name='04_the_party', title='THE PARTY', start=81.2, end=113.6, fn=s_herc),
    dict(name='05_scott_la_rock', title='SCOTT LA ROCK', start=113.6, end=133.7, fn=s_scott),
    dict(name='06_self_destruction', title='SELF DESTRUCTION', start=133.7, end=159.5, fn=s_selfdestruct),
    dict(name='07_same_gang', title='THE SAME GANG', start=159.5, end=175.8, fn=s_samegang),
    dict(name='08_vector_90', title='ON THE BLOCK', start=175.8, end=201.3, fn=s_vector),
    dict(name='09_the_answer', title='THE ANSWER', start=201.3, end=225.5, fn=s_answer),
    dict(name='10_stay_tuned', title='STAY TUNED', start=225.5, end=229.37, fn=s_outro),
]
