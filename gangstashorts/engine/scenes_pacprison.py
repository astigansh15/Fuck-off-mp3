"""Scenes for: Did Tupac perform in prison? The year at Clinton Correctional (long-form, ~3:13)."""
from batch2_common import *
from scenes_nwa import label, stamp, night_city, courtroom_bg, bench
from scenes_dk import chart_board, big_phone, album_plain, studio

PREFIX = 'gangstashorts_tupac_prison'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#f2c14e', red='#e63946', black='#0b0b0b')
RED = '#e63946'
GOLD = '#f2c14e'
LY = 470

# approximate looks only, no real likeness
TUPAC = Person('#8a5a3b', 'bald', facial='goatee', lashes=True, earrings='hoop_gold', brow=1.25, eye='#2e1a0f', heritage='black')
SUGE = Person('#4a2a1c', 'bald', facial='goatee', build=1.55, heritage='black')
JADA = Person('#a67b5b', 'short', '#0d0907', female=True, lashes=True, build=0.8, heritage='black')
KEISHA = Person('#6b3e26', 'long', '#0d0907', female=True, lashes=True, build=0.85)
SHARPTON = Person('#5a3424', 'long', '#3d3d3d', build=1.2, age=1, heritage='black')
MOM = Person('#6b3e26', 'short', '#3d3d3d', female=True, build=1.0, age=1, heritage='black')
CO = Person('#e0ac69', 'short', '#5a3b1e', build=1.15)
INMATE = Person('#6b3e26', 'short', '#0d0907', build=1.1)

O_TUPAC = O_(shirt='#f5f5f5', pants='#2f4a72', shoes='#ffffff', chain='gold', tag='TUPAC', fit='baggy', tex={'pants': 'denim'})
O_TUPAC_IN = O_(shirt='#2d6a4f', pants='#2d6a4f', shoes='#111', tag='TUPAC', fit='baggy', sleeves='long')  # NY state greens
O_INMATE = O_(shirt='#2d6a4f', pants='#2d6a4f', shoes='#111', fit='baggy', sleeves='long')
O_SUGE = O_(shirt='#c1121f', pants='#c1121f', shoes='#111', tag='SUGE KNIGHT', sleeves='long', chain='gold', acc=('shades',))
O_CO = O_(shirt='#6c757d', pants='#343a40', shoes='#111', hat=('police', '#343a40'), tag='CORRECTIONS', collar=True,
          sleeves='long', acc=('duty_belt', 'badge'))
O_JADA = O_(shirt='#ffbe0b', pants='#111', shoes='#111', tag='JADA PINKETT')
O_KEISHA = O_(shirt='#f1faee', pants='#f1faee', shoes='#f1faee', tag='KEISHA')
O_SHARPTON = O_(shirt='#f1faee', jacket='#111', pants='#111', shoes='#111', tag='AL SHARPTON', collar=True, sleeves='long')
O_MOM = O_(shirt='#e76f51', pants='#264653', shoes='#111', tag='AFENI (MOM)')
O_JUDGE = judge_robe('JUDGE')


# ------------------------------------------------------------------ props
def prison(ctx, t, snow=True, night=False):
    if night:
        vgrad(ctx, 0, 0, W, H, [(0, '#0b132b'), (1, '#000000')])
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#adb5bd'), (1, '#6c757d')])
    rect(ctx, 120, 760, 840, 390, '#8d99ae')
    for k in range(9):
        rect(ctx, 160 + k * 92, 800, 40, 70, '#343a40')
        rect(ctx, 160 + k * 92, 920, 40, 70, '#343a40')
    for x in (140, 900):
        rect(ctx, x - 40, 600, 80, 550, '#6c757d')
        fill_rrect(ctx, x - 60, 560, 120, 60, 6, '#495057')
        a = math.sin(t * 0.8 + x)
        poly(ctx, [(x, 590), (x + 420 * a, 1150), (x + 420 * a + 120, 1150)], '#fff3b0', 0.15)
    for k in range(40):
        line(ctx, 120 + k * 21, 1120, 120 + k * 21, 1150, 2, '#495057')
    line(ctx, 120, 1120, 960, 1120, 3, '#495057')
    rect(ctx, 0, 1150, W, H - 1150, '#e9ecef' if snow else '#495057')
    if snow:
        rng = random.Random(4)
        for k in range(50):
            x = rng.uniform(140, 940)
            y = 250 + (rng.uniform(0, 1400) + t * rng.uniform(40, 80)) % 1400
            fill_ellipse(ctx, x + 6 * math.sin(t + k), y, 5, 5, '#ffffff', 0.85)


def times_square(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#10002b'), (1, '#000000')])
    night_city(ctx, t, 1150, c='#240046', win='#ff006e', seed=19)
    for k in range(6):
        c = ['#ff006e', '#ffbe0b', '#3a86ff', '#8338ec', '#06d6a0', '#fb5607'][k]
        fill_rrect(ctx, 150 + (k % 3) * 270, 520 + (k // 3) * 230, 220, 160, 8, c, 0.55 + 0.35 * math.sin(t * 3 + k))
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    cars_pass(ctx, t, 1280, n=3, L=240, seed=21, kinds=('sedan', 'sedan', 'sedan', 'sedan'))


def cell(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#495057'), (1, '#212529')])
    rect(ctx, 0, 1150, W, H - 1150, '#343a40')
    fill_rrect(ctx, 640, 1040, 300, 60, 6, '#adb5bd')
    rect(ctx, 650, 1100, 20, 60, '#6c757d'); rect(ctx, 910, 1100, 20, 60, '#6c757d')
    fill_rrect(ctx, 460, 560, 160, 120, 4, '#1b263b')
    for k in range(3):
        rect(ctx, 460 + k * 55, 560, 6, 120, '#6c757d')
    radial_glow(ctx, 540, 620, 200, '#fff3b0', 0.15)


def bars(ctx):
    for k in range(10):
        rect(ctx, 150 + k * 88, 240, 14, 1600, '#adb5bd', 0.85)
    rect(ctx, 140, 700, 800, 14, '#adb5bd', 0.85)


def book_pile(ctx, x, y, t, titles):
    for k, (ttl, c) in enumerate(titles):
        fill_rrect(ctx, x - 150 + k * 10, y - k * 70, 300, 60, 4, c)
        text(ctx, ttl, x + k * 10, y - k * 70 + 30, 24, '#fff')


def letters_fly(ctx, t, n=6, seed=2):
    rng = random.Random(seed)
    for k in range(n):
        x = 200 + ((rng.uniform(0, 700) + t * 90) % 700)
        y = 600 + 80 * math.sin(t * 1.5 + k) + k * 40
        fill_rrect(ctx, x - 40, y - 26, 80, 52, 4, '#fdfaf2')
        poly(ctx, [(x - 40, y - 26), (x, y + 4), (x + 40, y - 26)], '#e9ecef')


def wheelchair(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(0, -60, 70, 0, 2 * math.pi); ctx.set_line_width(10); col(ctx, '#343a40'); ctx.stroke()
    rect(ctx, -70, -150, 140, 20, '#495057')
    rect(ctx, 50, -260, 16, 130, '#495057')
    ctx.restore()


def house(ctx, x, y, t, sold=False):
    rect(ctx, x - 160, y - 200, 320, 200, '#e9c46a')
    poly(ctx, [(x - 190, y - 200), (x, y - 330), (x + 190, y - 200)], '#9c6644')
    fill_rrect(ctx, x - 35, y - 110, 70, 110, 4, '#6f4518')
    fill_rrect(ctx, x - 130, y - 160, 60, 50, 4, '#8ecae6')
    fill_rrect(ctx, x + 70, y - 160, 60, 50, 4, '#8ecae6')
    if not sold:
        line(ctx, x + 230, y, x + 230, y - 160, 6, '#6f4518')
        fill_rrect(ctx, x + 170, y - 190, 130, 70, 4, RED)
        text(ctx, 'LOSING IT', x + 235, y - 155, 22, '#fff')


def cash_stack(ctx, x, y, t, n=6):
    for k in range(n):
        fill_rrect(ctx, x - 90, y - k * 22, 180, 20, 3, '#2d6a4f')
        rect(ctx, x - 80, y - k * 22 + 4, 160, 12, '#95d5b2')
    sparkle(ctx, x + 60, y - n * 22, 16, '#fff', 0.5 + 0.5 * math.sin(t * 5))


def gate(ctx, t, open_p=0.0):
    vgrad(ctx, 0, 0, W, H, [(0, '#ffd166'), (1, '#f77f00')])
    rect(ctx, 0, 1150, W, H - 1150, '#6c757d')
    w = 360 * (1 - open_p)
    for side in (-1, 1):
        x0 = 540 + side * (360 - w) if side > 0 else 180
        rect(ctx, 540 - 360 if side < 0 else 540 + (360 - w), 520, w, 630, '#495057')
        for k in range(int(w // 40)):
            rect(ctx, (540 - 360 if side < 0 else 540 + (360 - w)) + k * 40 + 10, 540, 8, 590, '#adb5bd')
    rect(ctx, 140, 500, 60, 650, '#343a40'); rect(ctx, 880, 500, 60, 650, '#343a40')


def plane(ctx, t, y=520):
    x = -200 + ((t * 220) % 1500)
    ctx.save(); ctx.translate(x, y - 0.1 * (x % 300))
    fill_ellipse(ctx, 0, 0, 120, 26, '#f8f9fa')
    poly(ctx, [(-20, 0), (40, 0), (-40, 70)], '#adb5bd')
    poly(ctx, [(-100, 0), (-70, 0), (-115, -50)], '#adb5bd')
    ctx.restore()


# ------------------------------------------------------------------ scenes
def s_hook(ctx, t, tg):
    prison(ctx, t)
    if tg < 7.8:
        fill_rrect(ctx, 700, 1180, 220, 90, 8, '#2d6a4f')
        text(ctx, 'CANADA', 810, 1210, 26, '#fff'); text(ctx, '→', 810, 1245, 30, '#fff')
        draw_person(ctx, CO, O_CO, 330, 1560, 500, 'front', t, 'guard', 'serious', phase=0.2)
        if tg < 2.9:
            label(ctx, 'DANNEMORA, NEW YORK', '1995', tg, 0.1, y=620)
        else:
            label(ctx, 'MAXIMUM SECURITY', 'NEAR THE CANADIAN BORDER', tg, 2.9, y=620)
    elif tg < 14.2:
        for k in range(5):
            draw_person(ctx, INMATE, O_INMATE, 200 + k * 170, 1560, 380, 'back', t, 'cheer' if tg < 11.2 else 'stand', 'happy',
                        phase=k * 0.3)
        if tg < 11.2:
            label(ctx, 'THE RUMOR', 'TUPAC ROCKED A SHOW FOR THE INMATES', tg, 7.8, y=620)
        else:
            stamp(ctx, 'HE DIDN\'T', tg, 11.2, y=620, size=100, red=(-1,))
    elif tg < 17.0:
        draw_person(ctx, TUPAC, O_TUPAC_IN, 540, 1560, 540, 'front', t, 'stand', 'serious', phase=0.2)
        stamp(ctx, 'EVEN CRAZIER', tg, 14.2, y=620, size=84, red=(-1,))
    else:
        for k in range(3):
            xx = 420 + k * 120 - ((tg * 220) % 120)
            poly(ctx, [(xx, 760), (xx + 60, 720), (xx + 60, 800)], GOLD, 0.9)
        draw_person(ctx, TUPAC, O_TUPAC_IN, 540, 1560, 540, 'front', t, 'stand', 'serious', phase=0.2)
        stamp(ctx, 'NOVEMBER 1994', tg, 17.0, y=620, size=84, red=(-1,))


def s_quad(ctx, t, tg):
    if tg < 32.0:
        times_square(ctx, t)
        if tg < 27.8:
            draw_person(ctx, TUPAC, O_TUPAC, 540, 1560, 540, 'front', t, 'walk', 'neutral', phase=0.2)
            if tg < 23.7:
                label(ctx, 'NEW YORK CITY', 'TIMES SQUARE', tg, 21.3, y=LY)
            else:
                label(ctx, 'QUAD STUDIOS', 'A LATE-NIGHT RECORDING SESSION', tg, 23.7, y=LY)
        else:
            for k in range(3):
                draw_person(ctx, Person('#1a1a1a', 'short', '#0a0a0a', build=1.2), O_(shirt='#111', pants='#111', shoes='#111'),
                            300 + k * 240, 1560, 480, 'front', t, 'point', 'angry', phase=k * 0.4, alpha=0.85)
            if int(t * 6) % 3 == 0:
                rect(ctx, 0, 0, W, H, '#ffffff', 0.25)
            stamp(ctx, 'SHOT FIVE TIMES', tg, 27.9, y=LY, size=76, red=(-1,))
    else:
        courtroom_bg(ctx, t)
        draw_person(ctx, Person('#f1c27d', 'gray_short', '#9a9a9a', glasses=True, age=1), O_JUDGE, 540, 1420, 520, 'front', t,
                    'gavel' if tg > 46.0 else 'stand', 'serious', phase=0.2)
        bench(ctx, 540, 1180, 620)
        wheelchair(ctx, 260, 1600, 1.0)
        draw_person(ctx, TUPAC, O_TUPAC, 260, 1560, 440, 'r', t, 'stand', 'pain', phase=0.4)
        for k in range(3):
            rect(ctx, 225, 1290 + k * 26, 70, 10, '#f8f9fa')
        if tg < 38.9:
            label(ctx, 'THE NEXT DAY', 'IN COURT · WHEELCHAIR · BANDAGES', tg, 32.1, y=640)
        elif tg < 46.0:
            label(ctx, 'ACQUITTED OF THE MOST SERIOUS CHARGES', 'CONVICTED OF SEXUAL ABUSE · HE DENIED IT', tg, 38.9, y=640)
        else:
            label(ctx, 'FEBRUARY 1995', 'UP TO 4½ YEARS', tg, 46.0, y=640)


def s_clinton(ctx, t, tg):
    if tg < 61.1:
        prison(ctx, t, snow=tg > 54.2)
        x = 1200 - ((tg - 51.4) * 140) % 1500
        draw_car(ctx, x, 1450, 440, '#e9ecef', facing=-1, t=t, kind='sedan', speed=200)
        if tg < 54.2:
            label(ctx, 'FIRST STOP', 'RIKERS ISLAND', tg, 51.8, y=LY)
        elif tg < 58.6:
            label(ctx, 'MARCH 1995', 'CLINTON CORRECTIONAL FACILITY', tg, 54.2, y=LY)
        else:
            stamp(ctx, 'THE STORY FLIPS', tg, 58.6, y=LY, size=76, red=(-1,))
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000000')])
        rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
        if tg < 67.6:
            album_plain(ctx, 540, 820, 1.2, 'ME AGAINST THE WORLD', '#495057', '#111111')
            draw_person(ctx, TUPAC, O_TUPAC_IN, 270, 1560, 420, 'r', t, 'stand', 'neutral', phase=0.2)
            label(ctx, '"ME AGAINST THE WORLD"', 'RELEASED WHILE HE\'S LOCKED UP', tg, 61.1, y=LY)
        elif tg < 76.5:
            chart_board(ctx, 540, 640, t, ['ME AGAINST THE WORLD', '· · ·', '· · ·'], hi=0)
            draw_person(ctx, TUPAC, O_TUPAC_IN, 540, 1560, 460, 'front', t, 'victory', 'happy', phase=0.2)
            if tg < 73.4:
                label(ctx, 'THE FIRST EVER', '#1 ALBUM WHILE IN PRISON', tg, 67.6, y=LY)
            else:
                label(ctx, '240,000 COPIES', 'IN THE FIRST WEEK', tg, 73.4, y=LY)
        else:
            cell(ctx, t)
            fill_rrect(ctx, 200, 820, 200, 120, 12, '#6f4518')
            fill_ellipse(ctx, 260, 880, 34, 34, '#111'); fill_ellipse(ctx, 340, 880, 34, 34, '#111')
            for k in range(3):
                text(ctx, '♪', 300 + k * 50, 780 - ((t * 60 + k * 40) % 160), 40, '#fff')
            draw_person(ctx, TUPAC, O_TUPAC_IN, 700, 1560, 480, 'l', t, 'slump', 'sad', phase=0.2)
            label(ctx, '"DEAR MAMA" ON EVERY RADIO', "HE CAN'T HEAR ONE PERSON SING IT", tg, 76.5, y=LY)


def s_cell(ctx, t, tg):
    cell(ctx, t)
    if tg < 95.2:
        book_pile(ctx, 780, 1140, t, [('THE PRINCE', '#7a1f2b'), ('THE ART OF WAR', '#1d3557'), ('POETRY', '#2d6a4f')])
        draw_person(ctx, TUPAC, O_TUPAC_IN, 320, 1560, 500, 'r', t, 'write', 'serious', phase=0.2)
        if tg < 84.9:
            stamp(ctx, 'HE READS', tg, 83.6, y=LY, size=96, red=(-1,))
        elif tg < 88.8:
            label(ctx, 'MACHIAVELLI · SUN TZU', '"THE PRINCE" · "THE ART OF WAR"', tg, 84.9, y=LY)
        else:
            label(ctx, 'MACHIAVELLI → MAKAVELI', 'HIS NAME A YEAR LATER', tg, 88.8, y=LY)
    elif tg < 101.8:
        letters_fly(ctx, t)
        if tg < 98.4:
            draw_person(ctx, TUPAC, O_TUPAC_IN, 540, 1560, 500, 'front', t, 'write', 'happy', phase=0.2)
            label(ctx, 'LETTERS', 'FROM CELEBRITIES · LIKE JIM CARREY', tg, 95.2, y=LY)
        else:
            draw_person(ctx, TUPAC, O_TUPAC_IN, 380, 1560, 500, 'r', t, 'stand', 'happy', phase=0.2)
            draw_person(ctx, KEISHA, O_KEISHA, 700, 1560, 450, 'l', t, 'stand', 'happy', phase=0.5)
            ctx.new_path(); ctx.arc(540, 900, 30, 0, 2 * math.pi); ctx.set_line_width(8); col(ctx, GOLD); ctx.stroke()
            label(ctx, 'HE GETS MARRIED', 'TO KEISHA MORRIS', tg, 98.4, y=LY)
    else:
        bars(ctx)
        if tg < 105.0:
            draw_person(ctx, SHARPTON, O_SHARPTON, 700, 1560, 520, 'l', t, 'idle_talk', 'serious', talk=True, phase=0.5)
            draw_person(ctx, TUPAC, O_TUPAC_IN, 360, 1560, 500, 'r', t, 'stand', 'neutral', phase=0.2)
            label(ctx, 'AL SHARPTON VISITS', 'HELPS GET HIM OUT OF SOLITARY', tg, 101.9, y=LY)
        else:
            fill_rrect(ctx, 650, 700, 260, 340, 6, '#e63946')
            text(ctx, 'VIBE', 780, 760, 60, '#fff')
            rect(ctx, 680, 820, 200, 180, '#111', 0.4)
            draw_person(ctx, TUPAC, O_TUPAC_IN, 360, 1560, 500, 'r', t, 'idle_talk', 'serious', talk=True, phase=0.2)
            label(ctx, 'A MAGAZINE INTERVIEW', 'FROM BEHIND BARS', tg, 105.1, y=LY)


def s_rumor(ctx, t, tg):
    prison(ctx, t, snow=False)
    fill_rrect(ctx, 340, 1000, 400, 150, 6, '#6f4518', 0.9)
    line(ctx, 540, 1000, 540, 900, 5, '#adb5bd')
    for k in range(4):
        draw_person(ctx, INMATE, O_INMATE, 200 + k * 230, 1560, 380, 'back', t, 'shrug' if tg > 115.6 else 'stand', 'neutral',
                    phase=k * 0.3)
    if tg < 112.8:
        stamp(ctx, 'THE CONCERT STORY?', tg, 109.3, y=LY, size=52, red=(-1,))
    elif tg < 115.6:
        label(ctx, 'RUMORS SPREAD', 'A SHOW FOR THE INMATES', tg, 112.8, y=LY)
    elif tg < 119.6:
        stamp(ctx, 'NO STAGE. NO SHOW.', tg, 115.6, y=LY, size=56, red=(-1,))
    else:
        chart_board(ctx, 540, 640, t, ['TUPAC', '· · ·'], hi=0)
        label(ctx, 'HE PERFORMED', 'ON THE CHARTS', tg, 119.6, y=LY + 330)


def s_bail(ctx, t, tg):
    if tg < 136.1:
        vgrad(ctx, 0, 0, W, H, [(0, '#8ecae6'), (1, '#ffd6a5')])
        birds(ctx, t, n=4, y0=420, seed=3)
        rect(ctx, 0, 1150, W, H - 1150, '#588157')
        house(ctx, 400, 1150, t, sold=tg > 131.9)
        if tg < 127.8:
            draw_person(ctx, MOM, O_MOM, 780, 1560, 460, 'l', t, 'clutch', 'worried', phase=0.2)
            label(ctx, 'BACK HOME', 'HIS MOTHER WAS ABOUT TO LOSE HER HOUSE', tg, 123.5, y=LY)
        elif tg < 131.9:
            big_phone(ctx, 760, 860, 0.9, t, 'CALLING...', 'DEATH ROW RECORDS')
            draw_person(ctx, KEISHA, O_KEISHA, 780, 1560, 440, 'l', t, 'phone', 'serious', phase=0.2)
            label(ctx, 'HIS WIFE CALLS', 'SUGE KNIGHT · DEATH ROW', tg, 127.8, y=LY)
        else:
            cash_stack(ctx, 780, 1100, t, 5)
            draw_person(ctx, MOM, O_MOM, 780, 1560, 460, 'l', t, 'cheer_one', 'happy', phase=0.2)
            label(ctx, 'REPORTEDLY', '$15,000 · FAST', tg, 131.9, y=LY)
    elif tg < 150.0:
        bars(ctx) if tg < 139.1 else None
        if tg < 139.1:
            cell(ctx, t); bars(ctx)
            draw_person(ctx, SUGE, O_SUGE, 700, 1560, 540, 'l', t, 'idle_talk', 'serious', talk=True, phase=0.4)
            draw_person(ctx, TUPAC, O_TUPAC_IN, 340, 1560, 500, 'r', t, 'stand', 'neutral', phase=0.2)
            label(ctx, 'AUGUST 1995', 'SUGE VISITS TUPAC IN PRISON', tg, 136.1, y=LY)
        else:
            vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000000')])
            rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
            cash_stack(ctx, 540, 1100, t, 12)
            if tg < 145.4:
                draw_person(ctx, SUGE, O_SUGE, 260, 1560, 540, 'r', t, 'point', 'happy', phase=0.4)
                label(ctx, 'OCTOBER', 'DEATH ROW POSTS $1.4 MILLION', tg, 139.1, y=LY)
            else:
                draw_person(ctx, JADA, O_JADA, 820, 1560, 420, 'l', t, 'point', 'happy', phase=0.4)
                label(ctx, 'JADA PINKETT', '$100,000 TOWARD HIS BAIL', tg, 145.4, y=LY)
    elif tg < 159.7:
        if tg < 156.3:
            p = clamp((tg - 150.5) / 3.0)
            gate(ctx, t, p)
            draw_person(ctx, TUPAC, O_TUPAC, 540, 1560, 560, 'front', t, 'walk' if p > 0.5 else 'stand', 'happy', phase=0.2)
            label(ctx, 'OCTOBER 12, 1995', 'HE WALKS OUT · APPEAL PENDING', tg, 150.1, y=LY)
        else:
            vgrad(ctx, 0, 0, W, H, [(0, '#ffb703'), (1, '#fb8500')])
            plane(ctx, t)
            rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
            for x in (200, 880):
                line(ctx, x, 1150, x + 30, 760, 14, '#6f4518')
                for k in range(5):
                    a = -math.pi / 2 + (k - 2) * 0.55
                    line(ctx, x + 30, 760, x + 30 + 110 * math.cos(a), 800 + 110 * math.sin(a), 10, '#2d6a4f')
            draw_person(ctx, TUPAC, O_TUPAC, 420, 1560, 520, 'r', t, 'cheer_one', 'happy', phase=0.2)
            draw_person(ctx, SUGE, O_SUGE, 720, 1560, 540, 'l', t, 'clap', 'happy', phase=0.5)
            label(ctx, 'LOS ANGELES', 'HE JOINS DEATH ROW', tg, 156.3, y=LY)
    else:
        studio(ctx, t)
        if tg < 167.6:
            album_plain(ctx, 780, 780, 0.8, 'ALL EYEZ ON ME', '#111111', '#495057')
            draw_person(ctx, TUPAC, O_TUPAC, 330, 1560, 520, 'r', t, 'mic', 'happy', talk=True, phase=0.2)
            if tg < 164.0:
                label(ctx, '"ALL EYEZ ON ME"', "RAP'S FIRST DOUBLE ALBUM", tg, 159.8, y=LY)
            else:
                label(ctx, '"PICTURE ME ROLLIN\'"', 'HE NAMED THE PRISON', tg, 164.0, y=LY)
        else:
            draw_person(ctx, TUPAC, O_TUPAC, 540, 1560, 560, 'front', t, 'mic', 'angry', talk=True, phase=0.2)
            label(ctx, 'PRISON CHANGED HIM', '"A COMPLETELY TRANSFORMED PERSON"', tg, 167.7, y=LY)


def s_end(ctx, t, tg):
    if tg < 179.2:
        cell(ctx, t); bars(ctx)
        draw_person(ctx, TUPAC, O_TUPAC_IN, 540, 1560, 520, 'front', t, 'stand', 'serious', phase=0.2)
        if tg < 178.2:
            stamp(ctx, 'DID HE PERFORM?', tg, 175.0, y=LY, size=62, red=(-1,))
        else:
            stamp(ctx, 'NO.', tg, 178.2, y=LY, size=120, red=(-1,))
    elif tg < 184.5:
        cell(ctx, t)
        chart_board(ctx, 540, 640, t, ['ME AGAINST THE WORLD', '· · ·'], hi=0)
        draw_person(ctx, TUPAC, O_TUPAC_IN, 540, 1560, 460, 'front', t, 'victory', 'happy', phase=0.2)
        label(ctx, 'FROM A CELL', 'THE #1 ALBUM IN AMERICA', tg, 179.3, y=LY + 330)
    else:
        gate(ctx, t, clamp((tg - 184.5) / 2.0))
        draw_person(ctx, TUPAC, O_TUPAC, 540, 1560, 540, 'back', t, 'walk', 'neutral', phase=0.2)
        stamp(ctx, 'THE LAST YEAR BEGAN', tg, 184.6, y=LY, size=52, red=(-1,))


def s_outro(ctx, t, tg):
    stage_rig(ctx, t)
    outro_lines(ctx, t, GOLD, RED)
    lowrider_hop(ctx, 540, 1600, 320, '#111111', t, facing=1, period=1.4)


SLIDES = [
    dict(name='01_dannemora', title='DANNEMORA, 1995', start=0.0, end=21.0, fn=s_hook, trivia=True),
    dict(name='02_quad_studios', title='NOVEMBER 1994', start=21.0, end=51.4, fn=s_quad),
    dict(name='03_number_one', title='LOCKED UP', start=51.4, end=81.4, fn=s_clinton),
    dict(name='04_the_cell', title='THE CELL', start=81.4, end=109.0, fn=s_cell),
    dict(name='05_the_rumor', title='THE RUMOR', start=109.0, end=123.0, fn=s_rumor),
    dict(name='06_the_bail', title='$1.4 MILLION', start=123.0, end=174.6, fn=s_bail),
    dict(name='07_the_answer', title='THE ANSWER', start=174.6, end=188.4, fn=s_end),
    dict(name='08_stay_tuned', title='STAY TUNED', start=188.4, end=192.56, fn=s_outro),
]
