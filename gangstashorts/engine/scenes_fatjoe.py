"""Scenes for: Fat Joe, from rags to riches (long-form, YouTube split into Part 1 / Part 2).
Master timeline (narration.wav): A 0-134.4 | LINK 134.4-141.4 (Part 1 only) | RECAP 141.4-147.15 (Part 2 only) | D 147.15-273.96.
"""
from batch2_common import *
from scenes_nwa import label, stamp, night_city, courtroom_bg, police_lights
from scenes_eminem import chip
import props3d as P3
import streetscape as SS
import crowds as CR
from props import trophy_cup, arena_crowd
from scenes_snoop import album_square
from scenes_podcasts import waveform
from scenes_sports import confetti, sneaker
from scenes_peace import candle
from scenes_wuslang import book, money_rain
from scenes_pacprison import cash_stack

PREFIX = 'gangstashorts_fat_joe'
LOOP_BORDER = 'flush'
STYLE_25D = True
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#ffcc00', red='#e63946', black='#0b0b0b')
RED = '#e63946'
GOLD = '#ffcc00'
LY = 470

# approximate looks only, no real likeness, no logos
JOE = Person('#d9a066', 'short', '#120c0a', facial='goatee', build=1.5, heritage='latino')
JOE_KID = Person('#d9a066', 'short', '#120c0a', build=1.05, heritage='latino')
JOE_NOW = Person('#d9a066', 'short', '#120c0a', facial='goatee', build=1.22, heritage='latino')
PUN = Person('#c68642', 'short', '#0d0907', facial='goatee', build=1.85, heritage='latino')
REMY = Person('#a0673d', 'long', '#120c0a', female=True, build=0.95, earrings='#ffcc00', heritage='latino')
ASH = Person('#8d5524', 'long_sidepart', '#1a0f0a', female=True, build=0.9, earrings='#ffcc00')
JA = Person('#6b3e26', 'bald', '#0d0907', facial='goatee', build=1.0)
DAD = Person('#e0ac69', 'short', '#2b2118', facial='mustache', build=1.05, age=1, heritage='latino')
MOM = Person('#d9a066', 'curly', '#1a0f0a', female=True, build=1.0, age=1, heritage='latino')
JUDGE = Person('#f1c27d', 'gray_short', '#9a9a9a', glasses=True, build=1.15, age=1)
COP = Person('#8d5524', 'short', '#111', build=1.1)
DIG = [Person('#6b3e26', 'short', '#111', facial='goatee', build=1.0, heritage='black'), Person('#a0673d', 'fade', '#111', build=1.1, heritage='black'),
       Person('#8d5524', 'waves', '#111', build=0.95, heritage='black')]

O_KID = O_(shirt='#e63946', pants='#1d3557', shoes='#fff', tag='LITTLE JOE', fit='baggy', tex={'pants': 'denim'})
O_TEEN = O_(shirt='#111111', jacket='#2b2d42', pants='#1d3557', shoes='#fff', tag='JOE', fit='baggy', hood=True,
            tex={'pants': 'denim'})
O_JOE90 = O_(shirt='#f1faee', jacket='#1d3557', pants='#14213d', shoes='#fff', tag='FAT JOE', fit='baggy', chain='gold',
             hat=('cap', '#111'), tex={'pants': 'denim'})
O_JOE00 = O_(shirt='#111111', jacket='#e63946', pants='#111', shoes='#fff', tag='FAT JOE', fit='baggy', chain='gold',
             tex={'jacket': 'leather'})
O_JOE_SUIT = O_(shirt='#f1faee', jacket='#2b2d42', pants='#2b2d42', shoes='#111', tag='JOSEPH CARTAGENA', collar=True, tie='#6c757d')
O_JOE_INMATE = O_(shirt='#f77f00', pants='#f77f00', shoes='#fff', tag='INMATE', sleeves='long')
O_JOE16 = O_(shirt='#111111', jacket='#ffcc00', pants='#111', shoes='#fff', tag='FAT JOE', chain='gold')
O_JOE16['graphic'] = 'crown'
O_JOE_NOW = O_(shirt='#f1faee', jacket='#1d3557', pants='#111', shoes='#ffcc00', tag='FAT JOE', chain='gold')
O_JOE_NOW['graphic'] = 'sneaker'
O_PUN = O_(shirt='#2a9d8f', pants='#111', shoes='#fff', tag='BIG PUN', fit='baggy', chain='gold')
O_PUN['graphic'] = 'mic'
O_REMY04 = O_(shirt='#f72585', jacket='#111', pants='#1d3557', shoes='#fff', tag='REMY MA', tex={'pants': 'denim'})
O_REMY16 = O_(shirt='#ffffff', jacket='#e63946', pants='#111', shoes='#111', tag='REMY MA', chain='gold')
O_ASH = O_(shirt='#ffafcc', pants='#f1faee', shoes='#fff', tag='ASHANTI')
O_JA = O_(shirt='#111111', pants='#14213d', shoes='#fff', tag='JA RULE', fit='baggy', chain='gold', tex={'pants': 'denim'})
O_DAD = O_(shirt='#e9c46a', pants='#6c584c', shoes='#3d2b1f', tag='ERNESTO (DAD)', collar=True)
O_MOM = O_(shirt='#f4a261', pants='#1d3557', shoes='#111', tag='MOM')
O_JUDGE = judge_robe('JUDGE')
O_COP = police_uniform(tag='POLICE')
O_DIG = [O_(shirt=c, pants='#111', shoes='#fff', fit='baggy', hat=h) for c, h in
         (('#2a9d8f', ('cap', '#111')), ('#e9c46a', None), ('#e76f51', ('cap', '#1d3557')))]


# ------------------------------------------------------------------ helpers
def big_text(ctx, s, x, y, size, tg, appear, c=None):
    if tg < appear:
        return
    p = ease_out_back(clamp((tg - appear) / 0.35))
    ctx.save(); ctx.identity_matrix(); ctx.translate(x, y); ctx.scale(p, p)
    text(ctx, s, 0, 0, size, c or GOLD, outline='#000', ow=10, shadow=True)
    ctx.restore()


def flames(ctx, x, y, w, t, s=1.0):
    """Cartoon fire: bright yellow/orange/red tongues + layered rounded charcoal smoke."""
    for k in range(5):
        ph = (t * 0.35 + k * 0.2) % 1.0
        fill_ellipse(ctx, x + w / 2 + 30 * math.sin(t + k) * s, y - 60 * s - ph * 260 * s, (40 + ph * 70) * s, (30 + ph * 50) * s,
                     '#495057', 0.55 * (1 - ph))
    n = max(3, int(w / 28))
    for layer, (c, k_) in enumerate((('#d00000', 1.0), ('#f77f00', 0.75), ('#ffd60a', 0.45))):
        for f in range(n):
            fx = x + (f + 0.5) * w / n
            fh = (70 + 40 * abs(math.sin(t * 6 + f * 1.7 + layer))) * k_ * s
            fw = w / n * 0.75 * (1.15 - layer * 0.2)
            ctx.new_path(); ctx.move_to(fx - fw, y)
            ctx.curve_to(fx - fw, y - fh * 0.5, fx - fw * 0.2, y - fh * 0.7, fx + 6 * math.sin(t * 9 + f), y - fh)
            ctx.curve_to(fx + fw * 0.2, y - fh * 0.7, fx + fw, y - fh * 0.5, fx + fw, y)
            ctx.close_path(); col(ctx, c, 0.95); ctx.fill()
    radial_glow(ctx, x + w / 2, y - 40 * s, w * 0.9, '#ff9e00', 0.35)


def chart_rows(ctx, x, y, title, rows, tg, appear, hi=0):
    if tg < appear:
        return
    fill_rrect(ctx, x - 300, y - 60, 600, 90 + 78 * len(rows), 14, '#0b0b0b', 0.93)
    rect(ctx, x - 300, y - 60, 10, 90 + 78 * len(rows), RED)
    text(ctx, title, x, y - 16, 34, GOLD)
    for k, (n_, nm) in enumerate(rows):
        yy = y + 50 + k * 78
        p = ease_out_back(clamp((tg - appear - k * 0.15) / 0.4))
        if p <= 0:
            continue
        fill_rrect(ctx, x - 270, yy - 30, 540 * p, 60, 8, '#3c096c' if k == hi else '#222')
        text(ctx, n_, x - 215, yy, 32, GOLD if k == hi else '#adb5bd')
        text(ctx, nm, x + 40, yy, fit_size(ctx, nm, 380, 30), GOLD if k == hi else '#adb5bd')


def plaque(ctx, x, y, s, title, t, disc='#d9d9d9', frame='#111'):
    """Generic platinum record plaque: frame, mat, spinning disc, engraved plate."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    radial_glow(ctx, 0, 0, 260, '#e9ecef', 0.25)
    fill_rrect(ctx, -170, -210, 340, 420, 10, frame)
    fill_rrect(ctx, -150, -190, 300, 380, 6, '#1b263b')
    fill_ellipse(ctx, 0, -40, 115, 115, disc)
    for k in range(1, 5):
        ctx.new_path(); ctx.arc(0, -40, 115 - k * 18, 0, 2 * math.pi); ctx.set_line_width(1.5); col(ctx, '#adb5bd', 0.7); ctx.stroke()
    fill_ellipse(ctx, 0, -40, 36, 36, RED)
    ctx.new_path(); ctx.arc(0, -40, 110, t * 2, t * 2 + 0.6); ctx.set_line_width(10); col(ctx, '#ffffff', 0.45); ctx.stroke()
    fill_rrect(ctx, -120, 105, 240, 64, 6, GOLD)
    text(ctx, title, 0, 128, fit_size(ctx, title, 220, 24), '#111')
    text(ctx, 'PLATINUM', 0, 154, 18, '#111')
    ctx.restore()


def bronx_street(ctx, t, sky='sunset', burning=False, rain=0.0, signs=('E 163 ST', 'TRINITY AVE'), yaw=32, night=False):
    """South Bronx block (streetscape: buildings on their own ground line, sidewalk, road, parked cars)."""
    sk = {'storm': 'overcast'}.get(sky, sky)
    SS.block_row(ctx, t, sk, night=night or sky == 'night', burning=(230, 900) if burning else (), signs=signs,
                 seed=2 if yaw > 0 else 5)
    if rain:
        P3.rain(ctx, t, amount=rain)


def apartment(ctx, t, night=False):
    """Small 1970s project apartment: wall, window with fire escape view, table, door."""
    vgrad(ctx, 0, 0, W, H, [(0, '#d4a373'), (1, '#a98467')])
    for k in range(9):
        rect(ctx, 160 + k * 90, 260, 4, 900, '#000', 0.05)
    fill_rrect(ctx, 600, 420, 300, 360, 8, '#fdfaf2')
    vgrad(ctx, 615, 435, 270, 330, [(0, '#0b132b' if night else '#8ecae6'), (1, '#1c2541' if night else '#caf0f8')])
    for k in range(5):
        line(ctx, 615, 470 + k * 60, 885, 470 + k * 60, 4, '#343a40', 0.8)
    line(ctx, 750, 435, 750, 765, 8, '#fdfaf2')
    fill_rrect(ctx, 200, 520, 190, 580, 6, '#6d4c41')
    fill_ellipse(ctx, 360, 820, 10, 10, GOLD)
    rect(ctx, 0, 1150, W, H - 1150, '#6c584c')
    for k in range(10):
        line(ctx, k * 120, 1150, k * 120 - 200, H, 3, '#000', 0.12)
    fill_rrect(ctx, 460, 1060, 360, 26, 6, '#9c6644')
    line(ctx, 490, 1086, 490, 1210, 10, '#6d4c41'); line(ctx, 790, 1086, 790, 1210, 10, '#6d4c41')
    fill_ellipse(ctx, 640, 1048, 60, 14, '#f8f9fa')


def record_store(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#3d2b1f'), (1, '#1b1b1b')])
    for r in range(3):
        rect(ctx, 160, 520 + r * 180, 760, 14, '#6d4c41')
        for k in range(11):
            c = ['#e63946', '#ffbe0b', '#2a9d8f', '#3a86ff', '#f1faee', '#8338ec'][(k * 3 + r) % 6]
            fill_rrect(ctx, 180 + k * 68, 520 + r * 180 - 150, 60, 150, 3, c)
            fill_ellipse(ctx, 210 + k * 68, 520 + r * 180 - 80, 18, 18, '#111', 0.7)
    rect(ctx, 0, 1150, W, H - 1150, '#5c4033')
    for k in range(3):
        bx = 260 + k * 280
        fill_rrect(ctx, bx - 110, 1120, 220, 130, 6, '#8b5e3c')
        for j in range(6):
            fill_rrect(ctx, bx - 95 + j * 32, 1060 + (j % 2) * 8 + 4 * math.sin(t * 2 + j + k), 26, 90, 2,
                       ['#e63946', '#ffbe0b', '#2a9d8f', '#f1faee'][(j + k) % 4])
    particles(ctx, t, n=16, seed=21, c='#fff3c4', a=0.3)


def club(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#240046'), (1, '#0b0b0b')])
    moving_beams(ctx, t, n=5, top=240, bottom=1300, a=0.14)
    for k in range(8):
        for j in range(4):
            c = ['#f72585', '#4cc9f0', '#ffbe0b', '#7209b7'][(k + j + int(t * 3)) % 4]
            fill_rrect(ctx, 200 + k * 88, 1170 + j * 60, 80, 52, 4, c, 0.55)
    speaker_stack(ctx, 210, 1150, t, h=380)
    speaker_stack(ctx, 870, 1150, t, h=380)
    particles(ctx, t, n=26, seed=31, c='#fff', a=0.35)


def tax_desk(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#2b2d42'), (1, '#0b0b0b')])
    rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
    fill_rrect(ctx, 180, 1060, 720, 40, 6, '#6d4c41')
    for k in range(4):
        x = 300 + k * 140
        ctx.save(); ctx.translate(x, 1000); ctx.rotate(-0.1 + k * 0.07)
        fill_rrect(ctx, -60, -80, 120, 150, 4, '#fdfaf2')
        text(ctx, 'TAX', 0, -50, 26, '#111')
        text(ctx, str(2007 + k), 0, -16, 26, RED)
        for r in range(3):
            line(ctx, -45, 12 + r * 18, 45, 12 + r * 18, 3, '#adb5bd')
        ctx.restore()


def sneaker_store(ctx, t):
    SS.corner_store(ctx, t, 'day', store=('UP NYC', '#111111', '#ffcc00'), side_store=('SNEAKERS', '#ffcc00', '#111111'), seed=4)


# ------------------------------------------------------------------ scenes
def s_hook(ctx, t, tg):
    if tg < 3.0:
        stage_rig(ctx, t)
        trophy_cup(ctx, 540, 1110, 1.25, t, plate='#1 IN AMERICA')
        draw_person(ctx, JOE, O_JOE00, 540, 1640, 560, 'front', t, 'cheer_one', 'happy', phase=0.2)
        big_text(ctx, 'FAT JOE', 540, 560, 130, tg, 0.0)
        chip(ctx, 'THE #1 SONG IN AMERICA', 540, 690, tg, 0.4, bg=RED, fg='#fff', size=36)
    elif tg < 10.2:
        courtroom_bg(ctx, t)
        draw_person(ctx, JUDGE, O_JUDGE, 760, 1600, 470, 'l', t, 'gavel' if tg < 7 else 'stand', 'serious', phase=0.5)
        draw_person(ctx, JOE, O_JOE_SUIT, 330, 1640, 520, 'r', t, 'stand', 'worried', phase=0.2)
        big_text(ctx, '9 YEARS LATER', 540, 560, 96, tg, 3.07)
        chip(ctx, 'A FEDERAL JUDGE SENDS HIM TO PRISON', 540, 680, tg, 4.0, bg=RED, fg='#fff', size=30)
        if tg > 6.9:
            chip(ctx, "BUT THE PRISON ISN'T THE WILDEST PART", 540, 760, tg, 6.9, bg='#0b0b0b', fg=GOLD, size=28)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#3c096c'), (1, '#10002b')])
        particles(ctx, t, n=26, seed=5, c=GOLD, a=0.4)
        rect(ctx, 0, 1150, W, H - 1150, '#240046')
        draw_person(ctx, JOE, O_JOE90, 540, 1640, 560, 'front', t, 'point', 'serious', phase=0.2)
        stamp(ctx, 'EVERYTHING IN BETWEEN', tg, 10.3, y=620, size=58, red=(-1,))


def s_bronx(ctx, t, tg):
    if 15.6 <= tg < 22.0:
        SS.projects(ctx, t, 'sunset', seed=2)
    else:
        bronx_street(ctx, t, sky='sunset', burning=tg > 13.4, signs=('E 163 ST', 'TRINITY AVE'))
    pigeons(ctx, t, 1150, n=3, x0=600, dx=70, seed=2)
    if tg < 22.0:
        draw_person(ctx, JOE_KID, O_KID, 540, 1640, 360, 'front', t, 'walk' if tg < 18 else 'stand', 'happy', phase=0.2)
        if tg < 15.6:
            label(ctx, 'THE SOUTH BRONX', 'THE 1970s', tg, 12.31, y=LY)
        else:
            label(ctx, 'JOSEPH ANTONIO CARTAGENA', 'FOREST HOUSES · MORRISANIA, SOUTH BRONX', tg, 15.72, y=LY)
    else:
        draw_person(ctx, MOM, O_MOM, 330, 1640, 470, 'r', t, 'idle_talk', 'happy', talk=tg < 23.1, phase=0.3)
        draw_person(ctx, JOE_KID, O_KID, 540, 1640, 340, 'front', t, 'stand', 'happy', phase=0.2)
        draw_person(ctx, DAD, O_DAD, 760, 1640, 500, 'l', t, 'idle_talk', 'happy', talk=tg > 23.7, phase=0.6)
        if tg < 23.7:
            label(ctx, 'MOM: PUERTO RICAN', 'HIS FAMILY ROOTS', tg, 22.07, y=LY)
        else:
            label(ctx, 'DAD ERNESTO: CUBAN IMMIGRANT', 'A BAKER AND A CARPENTER', tg, 23.75, y=LY)


def s_hustle(ctx, t, tg):
    if tg < 37.3:
        bronx_street(ctx, t, sky='overcast', burning=True, signs=('E 165 ST', 'TINTON AVE'), yaw=-28)
        if tg < 33.4:
            draw_person(ctx, JOE_KID, O_KID, 540, 1640, 360, 'front', t, 'shrug', 'worried', phase=0.2)
            label(ctx, 'MONEY IS TIGHT', 'BUILDINGS BURNING · CRIME EVERYWHERE', tg, 28.41, y=LY)
        else:
            draw_person(ctx, JOE_KID, O_KID, 300 + (tg - 33.4) * 60, 1640, 360, 'r', t, 'walk', 'worried', phase=0.2)
            label(ctx, 'STEALING AS A KID', 'TO HELP HIS FAMILY', tg, 33.43, y=LY)
    elif tg < 41.9:
        apartment(ctx, t, night=True)
        draw_person(ctx, DAD, O_DAD, 760, 1640, 500, 'l', t, 'point', 'angry', talk=True, phase=0.6)
        draw_person(ctx, JOE_KID, O_TEEN, 330, 1640, 470, 'r', t, 'shrug', 'angry', phase=0.2)
        if tg < 38.7:
            stamp(ctx, 'THEN IT GETS WORSE', tg, 37.32, y=620, size=70, red=(-1,))
        else:
            label(ctx, 'A FIGHT WITH HIS FATHER', "HE'S KICKED OUT OF THE APARTMENT", tg, 38.76, y=LY)
    else:
        SS.block_row(ctx, t, night=True, seed=7)
        draw_person(ctx, JOE_KID, O_TEEN, 560, 1640, 480, 'front', t, 'stand', 'sad', phase=0.2)
        P3.rain(ctx, t, amount=0.8)
        if tg < 45.1:
            label(ctx, 'A TEENAGER, ON HIS OWN', 'IN THE SOUTH BRONX', tg, 41.99, y=LY)
        else:
            stamp(ctx, 'SELLING DRUGS', tg, 45.13, y=620, size=84, red=(-1,))
        P3.color_grade(ctx, 'rain')


def s_choice(ctx, t, tg):
    if tg < 52.4:
        SS.block_row(ctx, t, night=True, seed=8)
        police_lights(ctx, t, a=0.3)
        draw_person(ctx, COP, O_COP, 820, 1620, 470, 'l', t, 'point', 'serious', phase=0.5)
        draw_person(ctx, JOE_KID, O_TEEN, 330, 1640, 480, 'r', t, 'stand', 'worried', phase=0.2)
        if tg < 48.4:
            label(ctx, "HE'S MAKING MONEY", 'BUT AT WHAT COST?', tg, 47.14, y=LY)
        else:
            label(ctx, 'PEOPLE AROUND HIM', 'GO TO PRISON, OR WORSE', tg, 48.46, y=LY)
        P3.color_grade(ctx, 'night')
    else:
        SS.corner_store(ctx, t, 'sunset', seed=6)
        P3.street_sign(ctx, 600, 1560, 700, 35 + 20 * math.sin(t * 0.4), names=('THE GAME', 'RAP'), t=t)
        draw_person(ctx, JOE_KID, O_TEEN if tg < 56.5 else O_JOE90, 330 if tg < 56.5 else 760, 1640, 480,
                    'r' if tg < 56.5 else 'front', t, 'stand' if tg < 56.5 else 'mic', 'serious' if tg < 56.5 else 'happy',
                    talk=tg > 56.5, phase=0.2)
        if tg < 56.5:
            label(ctx, 'A CHOICE', 'MOST GUYS ON THAT BLOCK NEVER GET', tg, 52.44, y=LY)
        else:
            stamp(ctx, 'ALL IN ON RAP', tg, 56.55, y=620, size=88, red=(-1,))


def s_represent(ctx, t, tg):
    if tg < 66.1:
        record_store(ctx, t)
        for k in range(3):
            draw_person(ctx, DIG[k], O_DIG[k], 260 + k * 160, 1620, 420, 'r', t, 'point' if k == 1 else 'stand', 'happy', phase=0.2 + k * 0.3)
        draw_person(ctx, JOE, O_JOE90, 820, 1640, 500, 'l', t, 'idle_talk', 'happy', talk=True, phase=0.7)
        label(ctx, "DIGGIN' IN THE CRATES", 'A BRONX CREW OF RAPPERS + PRODUCERS', tg, 61.73, y=LY)
    else:
        stage_rig(ctx, t)
        draw_person(ctx, JOE, O_JOE90, 540, 1500, 520, 'front', t, 'mic', 'happy', talk=True, phase=0.2)
        CR.crowd(ctx, t, 11, y_back=1560, y_front=1860, rows=5, size=1.6)
        if tg < 70.6:
            album_square(ctx, 540, 830, 0.55, 'REPRESENT', '#e63946', '#111111', t)
            label(ctx, '1993', 'FIRST ALBUM: "REPRESENT"', tg, 66.18, y=LY)
        elif tg < 75.1:
            chart_rows(ctx, 540, 640, 'RAP SINGLES CHART', [('#1', 'FLOW JOE'), ('#2', '...'), ('#3', '...')], tg, 70.62)
        else:
            stamp(ctx, 'A #1 RECORD', tg, 75.10, y=620, size=96, red=(-1,))


def s_twist(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#14213d'), (1, '#000000')])
    studio_gear(ctx, t, floor=1150)
    if tg < 85.2:
        draw_person(ctx, JOE, O_JOE90, 540, 1640, 540, 'front', t, 'point', 'shock' if tg > 81 else 'serious', phase=0.2)
        if tg < 81.2:
            stamp(ctx, "HERE'S THE TWIST", tg, 79.76, y=620, size=84, red=(-1,))
        else:
            label(ctx, "HIS BIGGEST DISCOVERY ISN'T A SONG", "IT'S A PERSON", tg, 81.27, y=LY)
    else:
        draw_person(ctx, JOE, O_JOE90, 290, 1640, 500, 'r', t, 'clap', 'happy', phase=0.2)
        draw_person(ctx, PUN, O_PUN, 720, 1640, 560, 'l', t, 'mic', 'happy', talk=True, phase=0.6)
        waveform(ctx, t, y=1050)
        if tg < 89.8:
            label(ctx, 'UNREAL BREATH CONTROL', 'A BIG PUERTO RICAN RAPPER FROM THE BRONX', tg, 85.27, y=LY)
        elif tg < 91.3:
            label(ctx, 'CHRISTOPHER RIOS', 'THE BRONX', tg, 89.88, y=LY)
        else:
            stamp(ctx, 'BIG PUN', tg, 91.34, y=620, size=120, red=(1,))


def s_platinum(ctx, t, tg):
    if tg < 99.0:
        SS.block_row(ctx, t, 'sunset', seed=12)
        for k, (pp, oo, x, hh) in enumerate(((JOE, O_JOE90, 300, 520), (PUN, O_PUN, 560, 560), (DIG[1], O_DIG[1], 800, 430))):
            draw_person(ctx, pp, oo, x, 1640, hh, 'front', t, 'hips' if k != 1 else 'cheer_one', 'happy', phase=0.2 + k * 0.3)
        label(ctx, 'TERROR SQUAD', 'JOE + PUN BUILD A CREW', tg, 92.37, y=LY)
    elif tg < 107.5:
        vgrad(ctx, 0, 0, W, H, [(0, '#2b2d42'), (1, '#0b0b0b')])
        studio_gear(ctx, t, floor=1150)
        draw_person(ctx, PUN, O_PUN, 700, 1640, 560, 'l', t, 'mic', 'happy', talk=True, phase=0.6)
        album_square(ctx, 330, 1000, 0.5, 'CAPITAL PUNISHMENT', '#6a040f', '#111111', t)
        if tg < 103.5:
            label(ctx, 'APRIL 1998', 'BIG PUN DROPS "CAPITAL PUNISHMENT"', tg, 99.06, y=LY)
        else:
            label(ctx, '#5 ON THE BILLBOARD 200', 'CERTIFIED PLATINUM', tg, 103.59, y=LY)
    else:
        P3.light_rays(ctx, t, x=540, y=300, n=8, c='#fff3b0', a=0.08)
        vgrad(ctx, 0, 0, W, H, [(0, '#3d2b1f'), (1, '#0b0b0b')])
        P3.light_rays(ctx, t, x=540, y=260, n=8, c='#fff3b0', a=0.07)
        plaque(ctx, 540, 870, 0.9, 'CAPITAL PUNISHMENT', t)
        draw_person(ctx, JOE, O_JOE90, 290, 1640, 500, 'r', t, 'cheer', 'happy', phase=0.2)
        draw_person(ctx, PUN, O_PUN, 780, 1640, 540, 'l', t, 'cheer_one', 'happy', phase=0.6)
        if tg < 112.2:
            label(ctx, 'FIRST SOLO LATINO RAPPER', 'WITH A PLATINUM ALBUM', tg, 107.55, y=LY)
        elif tg < 114.5:
            label(ctx, 'NOMINATED FOR A GRAMMY', 'BEST RAP ALBUM', tg, 112.26, y=LY)
        else:
            stamp(ctx, 'ON TOP OF THE WORLD', tg, 114.57, y=LY + 40, size=70, red=(-1,))


def s_loss(ctx, t, tg):
    P3.sky(ctx, t, 'storm', 1000)
    rect(ctx, 0, 1000, W, H - 1000, '#212529')
    P3.fog(ctx, t, 0.8, y0=900, y1=1400)
    for k in range(5):
        candle(ctx, 360 + k * 90, 1300, t, 1.2)
    draw_person(ctx, JOE, O_JOE90, 540, 1640, 540, 'front', t, 'slump' if tg > 126 else 'stand', 'sad', phase=0.2)
    if tg < 120.5:
        stamp(ctx, 'AND THEN IT ALL STOPS', tg, 118.18, y=620, size=70, red=(-1,))
    elif tg < 124.4:
        label(ctx, 'FEBRUARY 7, 2000', 'BIG PUN HAS A HEART ATTACK', tg, 120.56, y=LY)
    elif tg < 126.1:
        label(ctx, 'BIG PUN · 1971 - 2000', '28 YEARS OLD', tg, 124.44, y=LY)
    elif tg < 129.5:
        label(ctx, 'JOE LOSES HIS BEST FRIEND', 'AND THE VOICE OF HIS CREW', tg, 126.13, y=LY)
    else:
        stamp(ctx, 'ALONE', tg, 129.5, y=620, size=110, red=(0,))
    P3.rain(ctx, t, amount=0.6)
    P3.lightning(ctx, t, every=6.0)
    P3.color_grade(ctx, 'storm')


def s_link(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#0b0b0b'), (1, '#370617')])
    particles(ctx, t, n=24, seed=77, c=GOLD, a=0.35)
    trophy_cup(ctx, 330, 1150, 0.9, t, plate='#1 IN AMERICA')
    fill_rrect(ctx, 610, 760, 300, 420, 10, '#343a40')
    for k in range(6):
        rect(ctx, 625 + k * 50, 760, 14, 420, '#adb5bd')
    text(ctx, '?', 760, 990, 170, RED, outline='#000', ow=10)
    big_text(ctx, 'HOW?', 540, 560, 120, tg, 134.75)
    if tg > 140.3:
        chip(ctx, 'PART 2 → ON THE CHANNEL', 540, 1370, tg, 140.32, bg=RED, fg='#fff', size=40)


def s_recap(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3c096c'), (1, '#10002b')])
    particles(ctx, t, n=24, seed=78, c=GOLD, a=0.35)
    big_text(ctx, 'PART 2', 540, 560, 140, tg, 141.4)
    for k in range(5):
        candle(ctx, 360 + k * 90, 1300, t, 1.0)
    draw_person(ctx, JOE, O_JOE90, 540, 1640, 520, 'front', t, 'stand', 'sad', phase=0.2)
    if tg > 143.1:
        chip(ctx, 'HE JUST LOST BIG PUN', 540, 700, tg, 143.13, bg=RED, fg='#fff', size=36)


def s_keepgoing(ctx, t, tg):
    if tg < 153.2:
        SS.projects(ctx, t, 'sunset', seed=3)
        draw_person(ctx, JOE, O_JOE90, 540, 1640, 540, 'front', t, 'stand' if tg < 152 else 'power', 'serious', phase=0.2)
        if tg < 152.0:
            label(ctx, 'QUIT?', "OR KEEP PUN'S DREAM ALIVE", tg, 147.51, y=LY)
        else:
            stamp(ctx, 'HE KEEPS GOING', tg, 151.99, y=620, size=84, red=(-1,))
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#ffafcc'), (1, '#7209b7')])
        moving_beams(ctx, t, n=4, top=240, bottom=1300, a=0.1)
        rect(ctx, 0, 1150, W, H - 1150, '#3c096c')
        draw_person(ctx, ASH, O_ASH, 300, 1640, 470, 'r', t, 'mic', 'happy', talk=True, phase=0.3)
        draw_person(ctx, JOE, O_JOE00, 560, 1640, 540, 'front', t, 'idle_talk', 'happy', phase=0.2)
        draw_person(ctx, JA, O_JA, 800, 1640, 500, 'l', t, 'mic', 'happy', talk=True, phase=0.6)
        if tg < 154.3:
            label(ctx, '2002', 'A NEW ERA', tg, 153.22, y=LY)
        else:
            label(ctx, '"WHAT\'S LUV?"', 'WITH ASHANTI + JA RULE · A HUGE HIT', tg, 154.32, y=LY)


def s_leanback(ctx, t, tg):
    club(ctx, t)
    if tg < 170.1:
        draw_person(ctx, JOE, O_JOE00, 380, 1480, 500, 'front', t, 'dance' if tg > 167 else 'mic', 'happy', talk=tg < 167, phase=0.2)
        draw_person(ctx, REMY, O_REMY04, 700, 1480, 460, 'front', t, 'dance' if tg > 167 else 'mic', 'happy', talk=tg < 167, phase=0.5)
        CR.crowd(ctx, t, 15, y_back=1560, y_front=1860, rows=5, size=1.6)
        if tg < 167.1:
            label(ctx, '2004 · TERROR SQUAD: "LEAN BACK"', 'WITH A YOUNG BRONX RAPPER: REMY MA', tg, 162.52, y=LY)
        else:
            stamp(ctx, 'THE ROCKAWAY', tg, 167.17, y=620, size=96, red=(-1,))
    else:
        draw_person(ctx, JOE, O_JOE00, 540, 1640, 560, 'front', t, 'cheer', 'happy', phase=0.2)
        if tg < 177.0:
            chart_rows(ctx, 540, 600, 'BILLBOARD HOT 100', [('#1', 'LEAN BACK'), ('#2', '...'), ('#3', '...')], tg, 170.12)
            chip(ctx, '3 WEEKS AT #1', 540, 960, tg, 173.0, bg=RED, fg='#fff', size=36)
        elif tg < 181.3:
            stamp(ctx, 'THE #1 SONG IN AMERICA', tg, 177.0, y=620, size=66, red=(1,))
        else:
            vgrad(ctx, 0, 0, W, H, [(0, '#370617'), (1, '#000')], ) if False else rect(ctx, 0, 0, W, H, '#000', 0.35)
            stamp(ctx, 'WHERE IT GOES WRONG', tg, 181.32, y=620, size=70, red=(-1,))


def s_taxes(ctx, t, tg):
    if tg < 190.8:
        vgrad(ctx, 0, 0, W, H, [(0, '#1b4332'), (1, '#081c15')])
        money_rain(ctx, t, n=18, seed=7)
        rect(ctx, 0, 1150, W, H - 1150, '#2d6a4f')
        cash_stack(ctx, 820, 1260, t, n=7)
        draw_person(ctx, JOE, O_JOE00, 420, 1640, 540, 'front', t, 'hips', 'happy', phase=0.2)
        label(ctx, '2007 - 2010', 'HE EARNS MORE THAN $3 MILLION', tg, 185.22, y=LY)
    else:
        tax_desk(ctx, t)
        draw_person(ctx, JOE, O_JOE_SUIT if tg > 195 else O_JOE00, 540, 1640, 520, 'front', t,
                    'shrug' if tg < 193.4 else 'stand', 'worried', phase=0.2)
        if tg < 193.4:
            label(ctx, "BUT HE DOESN'T FILE", 'HIS TAX RETURNS', tg, 190.88, y=LY)
        elif tg < 197.6:
            label(ctx, 'DECEMBER 2012', 'PLEADS GUILTY TO FAILING TO FILE', tg, 193.4, y=LY)
        elif tg < 202.8:
            big_text(ctx, '$718,000', 540, 560, 120, tg, 197.65, c='#ff4d6d')
            chip(ctx, 'TAX LOSS, PER THE GOVERNMENT', 540, 680, tg, 198.2, bg='#0b0b0b', fg=GOLD, size=30)
        elif tg < 205.3:
            label(ctx, 'HE PAYS IT BACK', 'BEFORE SENTENCING', tg, 202.85, y=LY)
        else:
            stamp(ctx, "IT DOESN'T SAVE HIM", tg, 205.31, y=620, size=74, red=(-1,))


def s_sentence(ctx, t, tg):
    if tg < 215.7:
        courtroom_bg(ctx, t)
        draw_person(ctx, JUDGE, O_JUDGE, 760, 1600, 470, 'l', t, 'gavel_once' if tg > 210 else 'stand', 'serious', phase=0.5)
        draw_person(ctx, JOE, O_JOE_SUIT, 330, 1640, 520, 'r', t, 'stand', 'worried', phase=0.2)
        if tg < 208.2:
            label(ctx, 'JUNE 2013', 'FEDERAL COURT · NEWARK, NEW JERSEY', tg, 206.51, y=LY)
        else:
            label(ctx, '4 MONTHS IN PRISON', '+ A $15,000 FINE', tg, 208.29, y=LY)
    elif tg < 221.0:
        P3.sky(ctx, t, 'overcast', 1000)
        rect(ctx, 0, 1000, W, H - 1000, '#6c757d')
        P3.building3d(ctx, 540, 1150, 560, 24, t, floors=4, wall='#adb5bd', trim='#495057', water_tower=False,
                      fire_escape=False, seed=8)
        for k in range(9):
            line(ctx, 160 + k * 95, 1200, 160 + k * 95, 1400, 6, '#495057')
        line(ctx, 160, 1210, 920, 1210, 6, '#495057')
        draw_person(ctx, JOE, O_JOE_INMATE, 540, 1660, 500, 'back' if tg > 217 else 'front', t, 'walk' if tg > 217 else 'stand', 'sad', phase=0.2)
        if tg < 217.1:
            label(ctx, 'REMEMBER THAT #1 SONG?', '2004 → 2013', tg, 215.71, y=LY)
        else:
            label(ctx, '9 YEARS LATER', 'FAT JOE WALKS INTO FEDERAL PRISON', tg, 217.16, y=LY)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#495057'), (1, '#212529')])
        rect(ctx, 0, 1150, W, H - 1150, '#343a40')
        draw_person(ctx, JOE, O_JOE_INMATE, 540, 1640, 520, 'front', t, 'stand' if tg < 223 else 'power', 'sad' if tg < 223 else 'serious', phase=0.2)
        for k in range(8):
            rect(ctx, 175 + k * 105, 250, 16, 1420, '#adb5bd', 0.9)
        if tg < 223.0:
            label(ctx, "THAT'S WHERE", 'A LOT OF CAREERS END', tg, 221.01, y=LY)
        else:
            stamp(ctx, 'NOT HIS.', tg, 223.06, y=620, size=120, red=(1,))


def s_comeback(ctx, t, tg):
    if tg < 233.0:
        SS.block_row(ctx, t, 'day', seed=13)
        if tg < 226.9:
            draw_person(ctx, JOE_NOW, O_JOE_NOW, 540, 1640, 520, 'front', t, 'walk', 'happy', phase=0.2)
            label(ctx, 'HOME AT THE END OF 2013', 'A FREE MAN', tg, 224.19, y=LY)
        else:
            vgrad(ctx, 0, 0, W, H, [(0, '#2b2d42'), (1, '#0b0b0b')])
            studio_gear(ctx, t, floor=1150)
            draw_person(ctx, JOE_NOW, O_JOE16, 320, 1640, 520, 'r', t, 'mic', 'happy', talk=True, phase=0.2)
            draw_person(ctx, REMY, O_REMY16, 760, 1640, 470, 'l', t, 'mic', 'happy', talk=True, phase=0.6)
            label(ctx, 'BACK IN THE BOOTH WITH REMY MA', 'JUST HOME FROM HER OWN PRISON SENTENCE', tg, 226.98, y=LY)
    else:
        stage_rig(ctx, t)
        arena_crowd(ctx, t, 1180, 1500, seed=23, team=('#ffcc00', '#111111', '#e63946'),
                    signs=('ALL THE WAY UP!', 'BRONX!', 'JOE!'), board=('ALL THE WAY UP', 'BRONX  BRONX  BRONX'))
        draw_person(ctx, JOE_NOW, O_JOE16, 380, 1640, 520, 'front', t, 'cheer_one', 'happy', phase=0.2)
        draw_person(ctx, REMY, O_REMY16, 700, 1640, 470, 'front', t, 'mic', 'happy', talk=True, phase=0.6)
        confetti(ctx, t, n=40, seed=9)
        if tg < 239.5:
            label(ctx, '2016 · "ALL THE WAY UP"', 'WITH FRENCH MONTANA + INFRARED', tg, 233.11, y=LY)
        elif tg < 242.8:
            label(ctx, "IT'S EVERYWHERE", 'EVEN A GRAMMY NOMINATION', tg, 239.54, y=LY)
        else:
            stamp(ctx, 'BACK AT THE TOP', tg, 242.82, y=620, size=88, red=(-1,))


def s_today(ctx, t, tg):
    if tg < 249.9:
        sneaker_store(ctx, t)
        draw_person(ctx, JOE_NOW, O_JOE_NOW, 540, 1660, 520, 'front', t, 'hips', 'happy', phase=0.2)
        label(ctx, 'TODAY', 'HIS OWN SNEAKER STORES: UP NYC', tg, 246.68, y=LY)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#e9c46a'), (1, '#9c6644')])
        particles(ctx, t, n=18, seed=41, c='#fff', a=0.35)
        rect(ctx, 0, 1150, W, H - 1150, '#6d4c41')
        book(ctx, 720, 980, 0.8, 'THE BOOK OF JOSE', t)
        draw_person(ctx, JOE_NOW, O_JOE_NOW, 360, 1640, 520, 'r', t, 'point', 'happy', phase=0.2)
        if tg < 256.0:
            label(ctx, '2022 · A MEMOIR', '"THE BOOK OF JOSE"', tg, 249.92, y=LY)
        else:
            for j, (r, ap) in enumerate((('STEALING', 256.06), ('DRUGS', 256.9), ('LOSSES', 257.7), ('PRISON', 258.6), ('DEPRESSION', 259.6))):
                chip(ctx, r, 540, 440 + j * 70, tg, ap, bg=[GOLD, '#fff', '#2d6a4f', RED, '#1d3557'][j], fg='#111' if j in (0, 1) else '#fff', size=32)


def s_payoff(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#ffbe0b'), (1, '#e85d04')])
    P3.light_rays(ctx, t, x=540, y=240, n=9, c='#fff3b0', a=0.1)
    particles(ctx, t, n=20, seed=61, c='#fff', a=0.4)
    rect(ctx, 0, 1150, W, H - 1150, '#6d4c41')
    stages = [(O_KID, JOE_KID, 'RAGS', 261.81), (O_JOE00, JOE, 'RICHES', 264.0), (O_JOE_INMATE, JOE, 'A CELL', 265.6), (O_JOE16, JOE_NOW, 'BACK UP', 267.3)]
    k = 0
    for i, (_, _, _, ap) in enumerate(stages):
        if tg >= ap:
            k = i
    oo, pp, _, _ = stages[k]
    draw_person(ctx, pp, oo, 540, 1640, 360 if k == 0 else 540, 'front', t, 'cheer' if k == 3 else 'stand', 'sad' if k == 2 else 'happy', phase=0.2)
    if tg < 269.4:
        if tg < 263.6:
            label(ctx, 'RAGS TO RICHES?', 'NOT EXACTLY...', tg, 261.81, y=LY)
        else:
            for j, (_, _, w_, ap) in enumerate(stages):
                chip(ctx, ('→ ' if j else '') + w_, 540, 440 + j * 72, tg, ap, bg=[ '#6c757d', GOLD, RED, '#2d6a4f'][j], fg='#111' if j == 1 else '#fff', size=34)
    elif tg < 272.0:
        label(ctx, "THE MONEY DIDN'T", 'MAKE FAT JOE', tg, 269.4, y=LY)
    else:
        stamp(ctx, 'SURVIVING DID.', tg, 272.05, y=620, size=104, red=(-1,))
        text(ctx, 'gangstashorts', 540, 1450, 30, GOLD)


SLIDES = [
    dict(name='01_number_one', title='FAT JOE', start=0.0, end=12.0, fn=s_hook, trivia=True),
    dict(name='02_south_bronx', title='THE SOUTH BRONX', start=12.0, end=28.4, fn=s_bronx),
    dict(name='03_hustle', title='THE HUSTLE', start=28.4, end=47.0, fn=s_hustle),
    dict(name='04_choice', title='THE CHOICE', start=47.0, end=61.4, fn=s_choice),
    dict(name='05_represent', title='REPRESENT', start=61.4, end=79.6, fn=s_represent),
    dict(name='06_twist', title='THE TWIST', start=79.6, end=92.2, fn=s_twist),
    dict(name='07_platinum', title='PLATINUM', start=92.2, end=118.0, fn=s_platinum),
    dict(name='08_loss', title='FEBRUARY 2000', start=118.0, end=134.4, fn=s_loss),
    dict(name='09_link', title='WHAT HAPPENS NEXT?', start=134.4, end=141.4, fn=s_link),
    dict(name='10_recap', title='PART 2', start=141.4, end=147.15, fn=s_recap, trivia=True),
    dict(name='11_keep_going', title='KEEP GOING', start=147.15, end=162.3, fn=s_keepgoing),
    dict(name='12_lean_back', title='LEAN BACK', start=162.3, end=184.9, fn=s_leanback),
    dict(name='13_taxes', title='THE TAXES', start=184.9, end=206.3, fn=s_taxes),
    dict(name='14_sentence', title='THE SENTENCE', start=206.3, end=223.8, fn=s_sentence),
    dict(name='15_comeback', title='ALL THE WAY UP', start=223.8, end=246.4, fn=s_comeback),
    dict(name='16_today', title='TODAY', start=246.4, end=261.5, fn=s_today),
    dict(name='17_surviving', title='SURVIVING', start=261.5, end=273.96, fn=s_payoff),
]
