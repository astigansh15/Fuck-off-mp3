"""Scenes for: Eminem, the Crips (allegedly) and the Samoan brothers of Boo-Yaa T.R.I.B.E. (2003). ~5:49."""
from batch2_common import *
from scenes_nwa import (label, stamp, night_city, museum, pyramid, counter, ban_sign, police_lights, envelope)

PREFIX = 'gangstashorts_em_samoan'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#f2c14e', red='#e63946', black='#0b0b0b')
RED = '#e63946'
GOLD = '#f2c14e'

# cast (approximate looks, no real likeness)
EM = Person('#f1c27d', 'buzz', '#d9b45a', build=1.0, heritage='white')
FIFTY = Person('#4f2c1d', 'buzz', '#0d0907', facial='goatee', build=1.35, heritage='black')
JA = Person('#6b3e26', 'buzz', '#0d0907', facial='goatee', build=1.05, heritage='black')
BUSTA = Person('#4f2c1d', 'locs', '#0d0907', facial='beard', build=1.3, heritage='black')
SUGE = Person('#3d2314', 'bald', '#0d0907', facial='goatee', build=1.7, heritage='black')
YAYO = Person('#5a3424', 'short', '#0d0907', facial='goatee', build=1.05, heritage='black')
PROOF = Person('#5a3424', 'short', '#0d0907', facial='goatee', build=1.05, heritage='black')
BREAL = Person('#c68642', 'braids_long', '#141010', facial='goatee', build=1.1, heritage='latino')
ROSEN = Person('#f1c27d', 'short', '#3a2a1a', glasses=True, build=1.1, heritage='white')
GUNJAH = Person('#8d5524', 'bald', '#0d0907', facial='goatee', build=1.45, heritage='pacific')
SHADOW = Person('#1a1a1a', 'short', '#0a0a0a', build=1.2)
BRO_HAIR = ['bald', 'braids_long', 'locs', 'short', 'bald', 'fade', 'braids_long']
BROS = [Person(['#9c6b45', '#8d5524', '#a0663a'][k % 3], BRO_HAIR[k], '#0d0907', facial=['goatee', 'beard', None][k % 3],
               build=1.45 + 0.05 * (k % 3), heritage='pacific') for k in range(7)]
O_BRO = [O_(shirt=['#111111', '#2b2b2b', '#1d3557'][k % 3], pants='#2b2d42', shoes='#111', fit='baggy',
            tex={'pants': 'denim'}) for k in range(7)]
O_EM = O_(shirt='#f1faee', jacket='#1d1d1d', pants='#3d5a80', shoes='#fff', tag='EMINEM', fit='baggy', tex={'pants': 'denim'})
O_FIFTY = O_(shirt='#111111', pants='#2b2d42', shoes='#fff', tag='50 CENT', chain='silver', fit='baggy')
O_JA = O_(shirt='#7a1f2b', pants='#111', shoes='#fff', tag='JA RULE', chain='gold', fit='baggy')
O_BUSTA = O_(shirt='#ffbe0b', pants='#111', shoes='#fff', tag='BUSTA', fit='baggy')
O_SUGE = O_(shirt='#7a1f2b', pants='#111', shoes='#111', tag='SUGE KNIGHT', chain='gold', fit='baggy', acc=('shades',))
O_YAYO = O_(shirt='#2a9d8f', pants='#111', shoes='#fff', tag='TONY YAYO', fit='baggy')
O_PROOF = O_(shirt='#111111', pants='#3d5a80', shoes='#fff', tag='PROOF', hat=('cap', '#111'), fit='baggy')
O_BREAL = O_(shirt='#2d6a4f', pants='#111', shoes='#fff', tag='B-REAL', fit='baggy')
O_ROSEN = O_(shirt='#f1faee', jacket='#2b2d42', pants='#2b2d42', shoes='#111', tie='#1d3557', collar=True, tag='PAUL ROSENBERG')
O_GUNJAH = O_(shirt='#111111', pants='#2b2d42', shoes='#111', tag='MONSTA GUNJAH', fit='baggy')
O_SHADOW = O_(shirt='#111111', pants='#111111', shoes='#111', fit='baggy', hat=('cap', '#0a0a0a'))
O_NYPD = police_uniform()
O_FBI = fbi_agent()


def bros_line(ctx, t, n=7, y=1560, h=500, act='stand', x0=190, dx=116, alpha=1.0):
    for k in range(n):
        draw_person(ctx, BROS[k], O_BRO[k], x0 + k * dx, y + (k % 2) * 30, h, 'front', t,
                    act if isinstance(act, str) else act[k % len(act)], 'serious', phase=k * 0.4, alpha=alpha)


def oscar(ctx, x, y, s, t):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    radial_glow(ctx, 0, -150, 220, GOLD, 0.25)
    fill_rrect(ctx, -60, 0, 120, 50, 6, '#2b2b2b')
    fill_rrect(ctx, -40, -20, 80, 24, 4, '#d4af37')
    rect(ctx, -18, -230, 36, 210, '#d4af37')
    fill_ellipse(ctx, 0, -250, 22, 26, '#d4af37')
    rect(ctx, -30, -210, 60, 18, '#c9a227')
    ctx.restore()


def shadows(ctx, t, y=1560, n=4, x0=230, h=520):
    for k in range(n):
        draw_person(ctx, SHADOW, O_SHADOW, x0 + k * 150, y, h, 'front', t, 'stand', 'serious', phase=k, alpha=0.85)


def phone(ctx, x, y, s, ring=0.0):
    ctx.save()
    ctx.translate(x + 4 * math.sin(ring * 40) if ring else x, y)
    ctx.scale(s, s)
    fill_rrect(ctx, -40, -75, 80, 150, 14, '#111')
    fill_rrect(ctx, -32, -62, 64, 110, 6, '#4361ee')
    ctx.restore()


def cd_back(ctx, x, y, s, t, hl=3):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    fill_rrect(ctx, -230, -230, 460, 460, 8, '#1b1b1b')
    text(ctx, 'WEST KOASTA NOSTRA', 0, -190, 30, GOLD)
    text(ctx, 'BOO-YAA T.R.I.B.E. · 2003', 0, -150, 20, '#ddd')
    names = ['1. BANG ON', '2. ON ME', '3. STATE OF EMERGENCY', '4. 911', '5. ZODIAK KREEP', '6. HEATED']
    for i, n in enumerate(names):
        yy = -95 + i * 52
        if i == hl:
            fill_rrect(ctx, -200, yy - 22, 400, 44, 6, RED, 0.85)
        text(ctx, n, -180, yy, 24, '#fff', align='left')
    ctx.restore()


def studio_room(ctx, t):
    studio_gear(ctx, t)


# ------------------------------------------------------------------ scenes
def s_oscar(ctx, t, tg):
    if tg < 6.9:
        vgrad(ctx, 0, 0, W, H, [(0, '#3c096c'), (1, '#10002b')])
        moving_beams(ctx, t, n=4, top=240, bottom=1150, a=0.12)
        particles(ctx, t, n=24, seed=40, c='#f2c14e', a=0.4)
        oscar(ctx, 540, 1100, 1.4, t)
        rect(ctx, 140, 1150, 800, 40, '#240046')
        label(ctx, 'MARCH 2003', 'ACADEMY AWARDS', tg, 0.2, y=470, until=3.5)
        if tg > 3.6:
            label(ctx, '"LOSE YOURSELF" WINS', 'FIRST RAP SONG TO WIN THE OSCAR', tg, 3.6, y=470)
        crowd_backs(ctx, t, 5, acts=('clap', 'cheer'))
        return
    vgrad(ctx, 0, 0, W, H, [(0, '#1d3557'), (1, '#0b0b0b')])
    rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
    fill_rrect(ctx, 200, 520, 360, 260, 14, '#3d2b1f')
    fill_rrect(ctx, 220, 540, 320, 220, 8, '#ffbe0b')
    fill_ellipse(ctx, 330 + 30 * math.sin(t * 3), 650, 40, 40, '#e63946')
    fill_ellipse(ctx, 430, 640 + 20 * math.sin(t * 4), 30, 30, '#3a86ff')
    radial_glow(ctx, 380, 650, 300, '#ffbe0b', 0.25)
    fill_rrect(ctx, 520, 1180, 420, 140, 30, '#6d597a')
    dog_walk(ctx, 0.0, 1480, x0=350, speed=0, c='#c68642', scale=0.8, wrap=False)
    draw_person(ctx, EM, O_EM, 730, 1330, 380, 'front', t, 'slump', 'neutral', phase=0.3, upper_only=True, blink_seed=None)
    for k in range(3):
        f = ((t * 0.5) + k / 3) % 1
        text(ctx, 'z', 820 + f * 60, 960 - f * 120, 30 + 20 * f, '#fff', outline='#000', ow=3)
    if tg < 10.9:
        label(ctx, 'ASLEEP AT HOME', 'CARTOONS ON FOR HIS DAUGHTER', tg, 6.95, y=470)
    else:
        stamp(ctx, 'BIGGEST RAPPER ON EARTH', tg, 10.9, y=470, size=62, red=(-2, -1))


def s_problem(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#0b132b'), (1, '#000000')])
    night_city(ctx, t, 1150, c='#14213d', seed=12)
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    cars_pass(ctx, t, 1240, n=1, L=260, seed=12)
    particles(ctx, t, n=14, seed=12, a=0.2)
    if tg < 23.2:
        shadows(ctx, t)
        lowrider_hop(ctx, 330, 1805, 270, '#7209b7', t, facing=1, period=1.5)
        fill_rrect(ctx, 760, 1360, 120, 120, 40, '#2d6a4f')
        text(ctx, '$', 820, 1420, 60, '#fff')
        label(ctx, 'THAT SAME YEAR', 'ACCORDING TO ONE FAMILY FROM CALIFORNIA', tg, 13.6, y=470, until=19.7)
        if tg > 19.8:
            label(ctx, 'A GANG, ALLEGEDLY', 'TRYING TO SQUEEZE HIM FOR CASH', tg, 19.8, y=470)
    elif tg < 30.4:
        bros_line(ctx, t, h=460)
        label(ctx, '7 SAMOAN BROTHERS', 'NAMED AFTER THE SOUND OF A SHOTGUN', tg, 23.3, y=470)
        if tg > 28.6:
            star(ctx, 540, 700, 140 * clamp((tg - 28.6) * 3), 50, 12, t, '#ffd166', 0.9)
            text(ctx, 'BOO-YAA!', 540, 700, 70, RED, outline='#000', ow=8, shadow=True)
    elif tg < 35.4:
        draw_person(ctx, EM, O_EM, 540, 1560, 560, 'front', t, 'shrug', 'worried', phase=0.2)
        stamp(ctx, 'WHY?', tg, 30.5, y=520, size=130, red=(0,))
    else:
        bros_line(ctx, t, h=460, alpha=0.6)
        stamp(ctx, 'MEET THE BROTHERS', tg, 35.4, y=520, size=74, red=(-1,))
        for k in range(3):
            x = 420 + k * 120 - ((tg * 220) % 120)
            poly(ctx, [(x, 680), (x + 60, 640), (x + 60, 720)], GOLD, 0.85)


def s_carson(ctx, t, tg):
    dark = tg > 48.2
    vgrad(ctx, 0, 0, W, 1150, [(0, '#ffd6a5' if not dark else '#3d405b'), (1, '#f4a261' if not dark else '#1b1b2f')])
    for k in range(4):
        x = 180 + k * 200
        poly(ctx, [(x, 900), (x + 90, 830), (x + 180, 900)], '#9c6644' if not dark else '#4a3b30')
        rect(ctx, x + 10, 900, 160, 250, '#e9d8a6' if not dark else '#5c5470')
        fill_rrect(ctx, x + 60, 990, 50, 70, 3, '#ffd166' if not dark else '#2b2b2b')
    for x in (200, 880):
        rect(ctx, x - 8, 700, 16, 450, '#6b4226')
        for a in range(6):
            ctx.save(); ctx.translate(x, 700); ctx.rotate(a * math.pi / 3 + 0.3)
            fill_ellipse(ctx, 50, 0, 60, 14, '#2d6a4f'); ctx.restore()
    rect(ctx, 0, 1150, W, H - 1150, '#8d99ae' if not dark else '#343a40')
    birds(ctx, t, n=5, y0=420, seed=14, c='#1a1a1a' if not dark else '#adb5bd')
    dog_walk(ctx, t, 1830, x0=100, speed=120, scale=0.85)
    if tg < 48.2:
        label(ctx, 'CARSON, CALIFORNIA', 'THE 1980s', tg, 38.6, y=470, until=44.0)
        if tg > 44.1:
            label(ctx, 'THE DEVOUX BROTHERS', 'DANCERS · A FUNK BAND', tg, 44.1, y=470)
        bros_line(ctx, t, h=440, act='dance')
    elif tg < 53.8:
        label(ctx, 'GANG TERRITORY', 'ONE BY ONE, THEY FALL INTO THAT LIFE', tg, 48.3, y=470)
        bros_line(ctx, t, h=440, act='stand')
        police_lights(ctx, t, 0.15)
    else:
        bros_line(ctx, t, n=6, h=440, act='candle', x0=230, dx=124)
        label(ctx, '1987', 'THE YOUNGEST BROTHER IS KILLED', tg, 53.9, y=470)
    if tg < 53.8:
        lowrider_lane(ctx, t, 1805, n=2, L=260, seed=15)


def s_japan(ctx, t, tg):
    if tg < 66.8:
        vgrad(ctx, 0, 0, W, H, [(0, '#8ecae6'), (1, '#ffb703')])
        fill_ellipse(ctx, 540, 820, 170, 170, '#d62828')
        poly(ctx, [(200, 1150), (540, 760), (880, 1150)], '#f1faee')
        poly(ctx, [(420, 900), (540, 760), (660, 900), (600, 880), (540, 920), (480, 880)], '#ffffff')
        rect(ctx, 0, 1150, W, H - 1150, '#2d6a4f')
        birds(ctx, t, n=6, y0=650, seed=16, c='#14213d')
        particles(ctx, t, n=18, seed=16, c='#ffafcc', a=0.7)
        p = clamp((tg - 62.0) / 4.8)
        px, py = lerp(120, 960, p), lerp(560, 460, p)
        fill_ellipse(ctx, px, py, 90, 18, '#f8f9fa')
        poly(ctx, [(px - 20, py), (px + 20, py), (px - 40, py - 60), (px - 60, py - 60)], '#dee2e6')
        poly(ctx, [(px - 80, py), (px - 60, py), (px - 90, py - 30)], '#dee2e6')
        if tg < 63.8:
            stamp(ctx, 'NOT JUST THE GANG', tg, 60.2, y=1350, size=64, red=(-1,))
        elif tg < 65.2:
            stamp(ctx, 'THE COUNTRY', tg, 63.8, y=1350, size=80, red=(-1,))
        else:
            label(ctx, 'THEY FLY TO JAPAN', None, tg, 65.2, y=1350)
        return
    stage_rig(ctx, t)
    for k in range(6):
        radial_glow(ctx, 200 + k * 140, 430, 90, ['#ff006e', '#3a86ff', '#ffbe0b'][k % 3], 0.4 + 0.2 * math.sin(t * 4 + k))
    bros_line(ctx, t, n=5, y=1150, h=380, act=('mic', 'dance', 'mic', 'dance', 'mic'), x0=260, dx=140)
    crowd_backs(ctx, t, 33, acts=('hands_up', 'cheer'))
    if tg < 72.8:
        label(ctx, 'JAPAN · MID-1980s', 'PERFORMING AGAIN', tg, 66.9, y=470)
    else:
        stamp(ctx, 'JAPAN LOVES THEM', tg, 72.8, y=500, size=74, red=(-1,))


def s_name(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000000')])
    moving_beams(ctx, t, n=3, top=240, bottom=1150, a=0.08)
    particles(ctx, t, n=20, seed=18, c='#ffd166', a=0.3)
    rect(ctx, 0, 1150, W, H - 1150, '#2b2b2b')
    if tg < 86.6:
        label(ctx, '1988 · A NEW NAME', None, tg, 74.6, y=470, until=77.8)
        text(ctx, 'BOO-YAA', 540, 620, 120, GOLD, outline='#000', ow=10, shadow=True)
        if tg > 79.3:
            star(ctx, 540, 620, 200 + 20 * math.sin(t * 10), 80, 14, t, '#ffd166', 0.35)
            chip(ctx, '= THE SOUND OF A SHOTGUN', 540, 760, tg, 79.4, bg=RED, fg='#fff', size=30)
        if tg > 81.7:
            for k, (a, b) in enumerate((('T', 'OO'), ('R', 'OUGH'), ('I', 'NTERNATIONAL'), ('B', 'OO-YAA'), ('E', 'MPIRE'))):
                if tg > 82.0 + k * 0.7:
                    text(ctx, a, 330, 880 + k * 56, 44, RED, align='left')
                    text(ctx, b, 368, 880 + k * 56, 40, '#fff', align='left')
        bros_line(ctx, t, n=7, y=1560, h=300, x0=200, dx=113)
    elif tg < 98.9:
        # live band: bass + drum kit
        bros_line(ctx, t, n=4, y=1560, h=480, act=('mic', 'stand', 'dance', 'mic'), x0=230, dx=200)
        fill_ellipse(ctx, 540, 1640, 90, 60, '#9d0208')
        fill_ellipse(ctx, 540, 1640, 50, 34, '#f1faee')
        fill_ellipse(ctx, 430, 1580 + 4 * math.sin(t * 12), 40, 14, '#adb5bd')
        fill_ellipse(ctx, 650, 1580 + 4 * math.sin(t * 12 + 1), 40, 14, '#adb5bd')
        if tg < 94.8:
            label(ctx, 'LIVE INSTRUMENTS', 'FUNK + METAL + GANGSTA RAP', tg, 86.7, y=470)
        else:
            label(ctx, 'MOVIE SOUNDTRACK', 'WITH ROCK BAND FAITH NO MORE', tg, 94.9, y=470)
    else:
        bros_line(ctx, t, n=7, h=500)
        stamp(ctx, 'NOBODY WANTS A PROBLEM', tg, 99.0, y=520, size=62, red=(-1,))
        if tg > 101.3:
            chip(ctx, 'REMEMBER THAT', 540, 640, tg, 101.3, bg=GOLD, fg='#111', size=32)


def s_detroit(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#003049'), (1, '#0b0b0b')])
    night_city(ctx, t, 1150, c='#1d3557', seed=21)
    rect(ctx, 0, 1150, W, H - 1150, '#2b2b2b')
    cars_pass(ctx, t, 1260, n=2, L=260, seed=21)
    pigeons(ctx, t, 1810, n=3, x0=700, dx=60)
    if tg < 113.8:
        draw_person(ctx, EM, O_EM, 540, 1560, 560, 'front', t, 'cheer_one', 'happy', phase=0.2)
        label(ctx, 'DETROIT · 2003', 'EMINEM IS UNTOUCHABLE', tg, 103.8, y=470, until=108.4)
        if tg > 108.5:
            for k, (s_, ap) in enumerate((('THE EMINEM SHOW', 108.5), ('8 MILE', 109.9), ('LOSE YOURSELF · 12 WEEKS #1', 110.8))):
                chip(ctx, s_, 540, 450 + k * 80, tg, ap, bg=[GOLD, '#fff', RED][k], fg='#111' if k < 2 else '#fff', size=28)
    elif tg < 122.0:
        draw_person(ctx, EM, O_EM, 380, 1560, 540, 'r', t, 'push', 'happy', phase=0.2)
        draw_person(ctx, FIFTY, O_FIFTY, 700, 1560, 580, 'l', t, 'push', 'happy', phase=0.5)
        if tg < 118.5:
            label(ctx, 'SIGNED', 'A HUNGRY RAPPER FROM QUEENS: 50 CENT', tg, 113.9, y=470)
        else:
            label(ctx, '"IN DA CLUB"', 'IS EVERYWHERE', tg, 118.6, y=470)
            for k in range(3):
                fill_rrect(ctx, 230 + k * 230, 600, 160, 100, 12, '#222')
                fill_ellipse(ctx, 280 + k * 230, 650, 28 + 4 * abs(math.sin(t * 8 + k)), 28, '#555')
    else:
        draw_person(ctx, FIFTY, O_FIFTY, 330, 1560, 580, 'r', t, 'point', 'angry', talk=True, phase=0.2)
        draw_person(ctx, JA, O_JA, 750, 1560, 540, 'l', t, 'point', 'angry', talk=True, phase=0.5)
        text(ctx, 'VS', 540, 900, 110, RED, outline='#000', ow=8, shadow=True)
        if tg < 125.4:
            stamp(ctx, 'ENEMIES', tg, 122.1, y=520, size=100, red=(0,))
        else:
            label(ctx, 'AT WAR', 'JA RULE + MURDER INC. VS 50 CENT', tg, 125.5, y=470)


def s_raid(ctx, t, tg):
    if tg < 145.5:
        vgrad(ctx, 0, 0, W, 1150, [(0, '#adb5bd'), (1, '#6c757d')])
        rect(ctx, 200, 420, 680, 730, '#495057')
        for r in range(6):
            for c in range(5):
                fill_rrect(ctx, 230 + c * 128, 450 + r * 95, 90, 60, 3, '#8ecae6')
        fill_rrect(ctx, 300, 1000, 480, 70, 6, '#111')
        text(ctx, 'MURDER INC. OFFICES', 540, 1035, 30, '#fff')
        rect(ctx, 0, 1150, W, H - 1150, '#343a40')
        draw_car(ctx, 300, 1260, 300, '#111111', facing=1, t=t, kind='police', speed=0, sirens=True)
        draw_car(ctx, 800, 1260, 300, '#1b263b', facing=-1, t=t, kind='sedan', speed=0)
        police_lights(ctx, t, 0.18)
        p = ease(clamp((tg - 133.4) / 2.0))
        for k, (O, x) in enumerate(((O_FBI, 260), (O_NYPD, 420), (O_FBI, 660), (O_NYPD, 820))):
            draw_person(ctx, Person(['#e0ac69', '#c68642', '#8d5524', '#f1c27d'][k], 'short', '#2a1a0a', build=1.15),
                        O, x, lerp(1700, 1560, p), 480, 'back', t, 'walk' if p < 1 else 'stand', 'serious', phase=k * 0.3)
        label(ctx, 'JANUARY 2003', 'FEDERAL AGENTS + NYPD RAID MURDER INC.', tg, 133.3, y=470, until=142.2)
        if tg > 142.3:
            label(ctx, 'MONEY LAUNDERING PROBE', 'THE PRESSURE RISES', tg, 142.3, y=470)
        return
    studio_room(ctx, t)
    draw_person(ctx, JA, O_JA, 540, 1150, 480, 'front', t, 'mic', 'angry', talk=True, phase=0.2)
    label(ctx, 'APRIL 2003', 'JA RULE DISS TRACK HITS 50, DRE + EMINEM', tg, 145.6, y=470, until=150.1)
    if tg > 150.2:
        label(ctx, 'IT EVEN DRAGS IN', "EMINEM'S YOUNG DAUGHTER", tg, 150.2, y=470)


def s_war(ctx, t, tg):
    if tg < 158.5:
        studio_room(ctx, t)
        draw_person(ctx, EM, O_EM, 540, 1150, 480, 'front', t, 'mic', 'angry', talk=True, phase=0.2)
        label(ctx, 'EMINEM FIRES BACK', "A TRACK WITH HIS DAUGHTER'S VOICE", tg, 154.3, y=470)
    elif tg < 169.8:
        stage_rig(ctx, t)
        for k, (P, O, x) in enumerate(((FIFTY, O_FIFTY, 330), (EM, O_EM, 540), (BUSTA, O_BUSTA, 750))):
            draw_person(ctx, P, O, x, 1150, 440, 'front', t, 'mic', 'angry', talk=True, phase=k * 0.4)
        label(ctx, '"HAIL MARY 2003"', 'A REMAKE OF A TUPAC CLASSIC · AIMED AT JA RULE', tg, 158.6, y=470)
        crowd_backs(ctx, t, 41, acts=('hands_up', 'cheer'))
    elif tg < 178.6:
        studio_gear(ctx, t)
        for k in range(3):
            vinyl45(ctx, 330 + k * 210, 640, 70, t * 0.6 + k, label=GOLD, txt='')
        draw_person(ctx, EM, O_EM, 540, 1560, 520, 'front', t, 'desk', 'serious', phase=0.2)
        if tg < 174.9:
            label(ctx, 'EMINEM WAS PRODUCING', 'POSTHUMOUS TUPAC ALBUMS', tg, 169.9, y=470)
        else:
            draw_person(ctx, JA, O_JA, 860, 1560, 360, 'l', t, 'stand', 'angry', phase=0.4, alpha=0.6)
            ban_sign(ctx, 860, 1380, 110, tg, 175.0)
            label(ctx, 'NO JA RULE FEATURES', 'ON ANY OF THEM', tg, 175.0, y=470)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#370617'), (1, '#000000')])
        moving_beams(ctx, t, n=2, top=240, bottom=1500, colors=('#e63946', '#ffffff'), a=0.1)
        particles(ctx, t, n=20, seed=22, c='#e63946', a=0.4)
        draw_person(ctx, EM, O_EM, 330, 1560, 540, 'r', t, 'point', 'angry', talk=True, phase=0.2)
        draw_person(ctx, JA, O_JA, 750, 1560, 540, 'l', t, 'point', 'angry', talk=True, phase=0.5)
        if tg < 182.0:
            stamp(ctx, 'NOT A FRIENDLY BATTLE', tg, 178.7, y=520, size=64, red=(-1,))
        else:
            stamp(ctx, 'EVEN MORE SERIOUS', tg, 182.1, y=520, size=70, red=(-1,))


def video_set(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#2b2d42'), (1, '#0b0b0b')])
    for x in (240, 840):
        line(ctx, x, 1150, x, 620, 8, '#495057')
        fill_rrect(ctx, x - 60, 560, 120, 80, 10, '#212529')
        radial_glow(ctx, x, 640, 220, '#fff3c4', 0.18)
    fill_rrect(ctx, 400, 900, 180, 110, 10, '#111')
    fill_ellipse(ctx, 600, 955, 40, 40, '#333')
    line(ctx, 490, 1010, 490, 1150, 10, '#444')
    rect(ctx, 0, 1150, W, H - 1150, '#3a3a3a')
    moving_beams(ctx, t, n=2, top=240, bottom=1150, colors=('#fff3c4', '#fff3c4'), a=0.06)
    particles(ctx, t, n=12, seed=24, a=0.25)


def s_shoot(ctx, t, tg):
    video_set(ctx, t)
    if tg < 195.9:
        for k, (P, O, x) in enumerate(((YAYO, O_YAYO, 260), (FIFTY, O_FIFTY, 540), (EM, O_EM, 800))):
            draw_person(ctx, P, O, x, 1560, 480, 'front', t, 'stand', 'happy' if tg < 190.1 else 'shock', phase=k * 0.4)
        if tg < 190.1:
            label(ctx, '"IN DA CLUB" VIDEO SHOOT', '2003', tg, 185.6, y=470)
        else:
            phone(ctx, 540, 700, 1.0, ring=t)
            label(ctx, 'SUGE KNIGHT IS ON HIS WAY', 'THE DEATH ROW BOSS', tg, 190.2, y=470)
    elif tg < 200.0:
        for k, (P, O, x) in enumerate(((YAYO, O_YAYO, 260), (FIFTY, O_FIFTY, 540), (EM, O_EM, 800))):
            draw_person(ctx, P, O, x + 20 * math.sin(t * 9 + k), 1560, 480, 'front', t, 'flinch', 'shock', phase=k * 0.4)
        label(ctx, 'PANIC ON SET', 'PER TONY YAYO OF G-UNIT', tg, 196.0, y=470)
    else:
        draw_person(ctx, EM, O_EM, 540, 1560, 600, 'front', t, 'guard', 'angry', phase=0.2)
        if tg < 202.4:
            stamp(ctx, "EM DOESN'T BACK DOWN", tg, 200.1, y=470, size=64, red=(-1,))
        else:
            label(ctx, 'TONY YAYO', 'THAT WAS WHEN HE KNEW EM WAS REAL', tg, 202.5, y=470)


def s_proof(ctx, t, tg):
    if tg < 211.6:
        vgrad(ctx, 0, 0, W, H, [(0, '#003049'), (1, '#0b0b0b')])
        night_city(ctx, t, 1150, c='#1d3557', seed=8)
        rect(ctx, 0, 1150, W, H - 1150, '#2b2b2b')
        cars_pass(ctx, t, 1260, n=2, L=260, seed=8)
        draw_person(ctx, EM, O_EM, 380, 1560, 520, 'r', t, 'stand', 'happy', phase=0.2)
        draw_person(ctx, PROOF, O_PROOF, 700, 1560, 540, 'l', t, 'cheer_one', 'happy', phase=0.5)
        if tg < 207.8:
            label(ctx, 'DETROIT', 'WAS THE REASON, YAYO SAID', tg, 205.6, y=470)
        else:
            label(ctx, 'PROOF', "EMINEM'S BEST FRIEND", tg, 207.9, y=470)
    elif tg < 219.9:
        vgrad(ctx, 0, 0, W, H, [(0, '#3c096c'), (1, '#10002b')])
        moving_beams(ctx, t, n=4, top=240, bottom=1150, a=0.12)
        for k in range(6):
            radial_glow(ctx, 200 + k * 140, 450, 80, ['#ff006e', '#3a86ff', '#ffbe0b'][k % 3], 0.3 + 0.2 * math.sin(t * 5 + k))
        rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
        draw_person(ctx, PROOF, O_PROOF, 360, 1560, 520, 'r', t, 'point', 'angry', talk=True, phase=0.2)
        draw_person(ctx, SUGE, O_SUGE, 740, 1560, 600, 'l', t, 'stand', 'serious', phase=0.5)
        if tg < 217.1:
            label(ctx, 'PROOF CONFRONTED SUGE', "ABOUT TUPAC'S MURDER · PER TONY YAYO", tg, 211.7, y=470)
        else:
            stamp(ctx, "THAT'S DETROIT", tg, 217.2, y=470, size=80, red=(-1,))
    elif tg < 227.8:
        video_set(ctx, t)
        draw_person(ctx, SUGE, O_SUGE, 540, 1560, 620, 'front', t, 'stand', 'serious', phase=0.2)
        shadows(ctx, t, y=1600, n=4, x0=200, h=440)
        if tg < 224.2:
            label(ctx, 'D12 MEMBERS SAID', 'SUGE CAME WITH A BIG CREW', tg, 220.0, y=470)
        else:
            label(ctx, 'NO FIGHT WAS EVER CONFIRMED', None, tg, 224.3, y=470)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#0b132b'), (1, '#000000')])
        poly(ctx, [(200, 640), (420, 560), (700, 580), (880, 640), (860, 840), (640, 900), (420, 880), (220, 820)], '#415a77')
        for x, y, n in ((240, 760, 'LA'), (820, 680, 'NY'), (700, 640, 'DETROIT')):
            fill_ellipse(ctx, x, y, 16 + 4 * math.sin(t * 6), 16, RED)
            text(ctx, n, x, y + 40, 22, '#fff')
        draw_person(ctx, EM, O_EM, 540, 1560, 520, 'front', t, 'stand', 'serious', phase=0.2)
        stamp(ctx, 'ENEMIES ON BOTH COASTS', tg, 227.9, y=470, size=60, red=(-2, -1))


def s_story(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#2b2d42'), (1, '#0b0b0b')])
    rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
    radial_glow(ctx, 860, 600, 260, '#ffd166', 0.12 + 0.04 * math.sin(t * 9))
    particles(ctx, t, n=14, seed=26, a=0.22)
    if tg < 241.2:
        fill_rrect(ctx, 460, 860, 40, 300, 6, '#444')
        fill_ellipse(ctx, 480, 840, 34, 50, '#222')
        draw_person(ctx, GUNJAH, O_GUNJAH, 680, 1560, 560, 'l', t, 'idle_talk', 'serious', talk=True, phase=0.3)
        label(ctx, 'MONSTA GUNJAH', "A BOO-YAA NEPHEW · YEARS LATER, IN AN INTERVIEW", tg, 234.9, y=470)
    elif tg < 250.7:
        draw_person(ctx, ROSEN, O_ROSEN, 300, 1560, 520, 'r', t, 'phone', 'serious', talk=True, phase=0.2)
        bros_line(ctx, t, n=3, y=1560, h=500, act='phone', x0=600, dx=130)
        if tg < 246.1:
            label(ctx, "EMINEM'S MANAGER", 'REACHED OUT TO HIS UNCLES, HE SAID', tg, 241.3, y=470)
        else:
            shadows(ctx, t, y=1000, n=3, x0=360, h=300)
            label(ctx, 'ALLEGEDLY', 'SOME LA CRIPS TRYING TO EXTORT EMINEM', tg, 246.2, y=470)
    else:
        for k, x in enumerate((230, 360, 720, 850)):
            draw_person(ctx, BROS[k], O_BRO[k], x, 1580, 560, 'front', t, 'guard', 'serious', phase=k * 0.4)
        draw_person(ctx, EM, O_EM, 540, 1600, 500, 'front', t, 'stand', 'serious', phase=0.2)
        if tg < 254.4:
            label(ctx, 'SECURITY', 'FROM BOO-YAA T.R.I.B.E.', tg, 250.8, y=470)
        elif tg < 258.0:
            label(ctx, 'EMINEM HAS NEVER', 'PUBLICLY CONFIRMED IT', tg, 254.5, y=470)
        else:
            label(ctx, 'BUT THIS PART', 'IS ON THE RECORD', tg, 258.1, y=470)


def s_911(ctx, t, tg):
    if tg < 269.7:
        vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000000')])
        moving_beams(ctx, t, n=3, top=240, bottom=1500, a=0.08)
        particles(ctx, t, n=18, seed=28, c='#f2c14e', a=0.3)
        cd_back(ctx, 540, 860, 1.1, t, hl=3 if tg > 267.0 else -1)
        label(ctx, 'OCTOBER 2003', 'BOO-YAA T.R.I.B.E. ALBUM', tg, 260.8, y=430)
    elif tg < 280.7:
        studio_room(ctx, t)
        draw_person(ctx, EM, O_EM, 360 if tg < 274.1 else 540, 1150, 460, 'front' if tg < 274.1 else 'front', t,
                    'mic' if tg < 274.1 else 'desk', 'happy', talk=tg < 274.1, phase=0.2)
        if tg < 274.1:
            draw_person(ctx, BREAL, O_BREAL, 720, 1150, 460, 'front', t, 'mic', 'happy', talk=True, phase=0.5)
            label(ctx, '"911"', 'EMINEM + B-REAL OF CYPRESS HILL', tg, 269.8, y=470)
        elif tg < 277.7:
            label(ctx, 'PRODUCED BY EMINEM', None, tg, 274.2, y=470)
        else:
            label(ctx, 'ONE OF 2 HIT SINGLES', 'ON THE ALBUM', tg, 277.8, y=470)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#2d6a4f'), (1, '#081c15')])
        rect(ctx, 0, 1150, W, H - 1150, '#1b4332')
        birds(ctx, t, n=4, y0=520, seed=30, c='#081c15')
        lowrider_lane(ctx, t, 1280, n=2, L=260, seed=30)
        draw_person(ctx, BREAL, O_BREAL, 540, 1560, 600, 'front', t, 'idle_talk', 'happy', talk=True, phase=0.2)
        if tg < 288.6:
            label(ctx, 'B-REAL', 'NEVER GOT INVOLVED IN THAT SIDE, HE SAID', tg, 280.8, y=470)
        else:
            label(ctx, 'B-REAL', 'BOO-YAA "HAVE ALWAYS BEEN FAMILY"', tg, 288.7, y=470)


def s_known(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#14213d'), (1, '#000000')])
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    particles(ctx, t, n=16, seed=32, a=0.25)
    if tg < 298.8:
        draw_person(ctx, EM, O_EM, 540, 1560, 560, 'front', t, 'shrug', 'worried', phase=0.2)
        for k, (s_, ap) in enumerate((('A DEAL?', 294.5), ('A FAVOR?', 296.3), ('JUST A SONG?', 297.2))):
            chip(ctx, s_, 540, 450 + k * 90, tg, ap, bg=[GOLD, '#fff', RED][k], fg='#111' if k < 2 else '#fff', size=34)
    elif tg < 306.6:
        fill_rrect(ctx, 380, 520, 320, 630, 8, '#5a3714')
        fill_ellipse(ctx, 650, 860, 14, 14, GOLD)
        if tg < 302.8:
            label(ctx, 'ONLY THE PEOPLE', 'IN THAT ROOM KNOW', tg, 298.9, y=470)
        else:
            label(ctx, 'NO PUBLIC REPORT', 'OF ANY ATTACK ON EMINEM THAT YEAR', tg, 302.9, y=470)
    elif tg < 311.7:
        stage_rig(ctx, t)
        draw_person(ctx, FIFTY, O_FIFTY, 540, 1560, 600, 'front', t, 'cheer', 'happy', phase=0.2)
        label(ctx, '50 CENT', 'BECOMES A GLOBAL SUPERSTAR', tg, 306.7, y=470)
        crowd_backs(ctx, t, 44, acts=('hands_up', 'cheer'))
    else:
        bros_line(ctx, t, h=500)
        label(ctx, 'BOO-YAA T.R.I.B.E.', 'ONE OF THE MOST RESPECTED WEST COAST CREWS', tg, 311.8, y=470)


def s_respect(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#240046'), (1, '#0b0b0b')])
    particles(ctx, t, n=24, seed=34, c='#ffd166', a=0.35)
    for k, (nm, yr, ap) in enumerate((('TED', '2018', 321.5), ('PAUL', '2020', 323.5), ('DANNY', '2022', 325.4))):
        x = 300 + k * 240
        radial_glow(ctx, x, 880, 160, '#ffd166', 0.15 if tg > ap else 0.05)
        rect(ctx, x - 22, 900, 44, 200, '#fdfaf2')
        if tg > ap:
            fill_ellipse(ctx, x, 880 + 5 * math.sin(t * 5 + k), 14, 28, '#ffb703')
            text(ctx, nm, x, 1150, 34, '#fff')
            text(ctx, yr, x, 1195, 28, GOLD)
    if tg < 327.1:
        label(ctx, 'THE FAMILY LOST 3 BROTHERS', None, tg, 317.7, y=470)
    else:
        stamp(ctx, 'RESPECT', tg, 327.2, y=560, size=120, red=(0,))


def s_circle(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3c096c'), (1, '#10002b')])
    moving_beams(ctx, t, n=3, top=240, bottom=1150, a=0.1)
    particles(ctx, t, n=20, seed=36, c='#f2c14e', a=0.35)
    oscar(ctx, 540, 1100, 1.3, t)
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    if tg < 333.7:
        stamp(ctx, 'REMEMBER THAT OSCAR?', tg, 330.2, y=470, size=66, red=(-1,))
    elif tg < 339.0:
        label(ctx, 'A SONG ABOUT', 'TAKING YOUR ONE SHOT', tg, 333.8, y=470)
    else:
        star(ctx, 540, 700, 190 + 20 * math.sin(t * 10), 70, 14, t, '#ffd166', 0.35)
        text(ctx, 'BOO-YAA', 540, 700, 110, RED, outline='#000', ow=10, shadow=True)
        label(ctx, 'THE MEN WHO HAD HIS BACK, ALLEGEDLY', 'NAMED AFTER THE SOUND OF ONE', tg, 339.1, y=470)
        bros_line(ctx, t, h=360, y=1600, alpha=0.9)


def s_outro(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#22223b'), (1, '#0b0b0b')])
    night_city(ctx, t, 1830, c='#22223b', seed=31)
    particles(ctx, t, n=20, seed=38, c='#f2c14e', a=0.35)
    oscar(ctx, 540, 1450, 0.9, t)
    outro_lines(ctx, t, GOLD, RED)


SLIDES = [
    dict(name='01_the_oscar', title='MARCH 2003', start=0.0, end=13.5, fn=s_oscar, trivia=True),
    dict(name='02_the_problem', title='THE PROBLEM', start=13.5, end=38.5, fn=s_problem),
    dict(name='03_carson', title='CARSON, 1980s', start=38.5, end=58.5, fn=s_carson),
    dict(name='04_japan', title='JAPAN', start=58.5, end=77.9, fn=s_japan),
    dict(name='05_boo_yaa', title='BOO-YAA T.R.I.B.E.', start=77.9, end=103.7, fn=s_name),
    dict(name='06_detroit_2003', title='DETROIT, 2003', start=103.7, end=133.2, fn=s_detroit),
    dict(name='07_the_raid', title='THE RAID', start=133.2, end=154.2, fn=s_raid),
    dict(name='08_the_war', title='THE WAR', start=154.2, end=185.5, fn=s_war),
    dict(name='09_video_shoot', title='THE VIDEO SHOOT', start=185.5, end=205.5, fn=s_shoot),
    dict(name='10_detroit_crew', title='DETROIT CREW', start=205.5, end=231.9, fn=s_proof),
    dict(name='11_the_story', title='THE STORY', start=231.9, end=260.7, fn=s_story),
    dict(name='12_nine_one_one', title='"911"', start=260.7, end=294.4, fn=s_911),
    dict(name='13_what_we_know', title='WHAT WE KNOW', start=294.4, end=317.6, fn=s_known),
    dict(name='14_respect', title='RESPECT', start=317.6, end=330.1, fn=s_respect),
    dict(name='15_full_circle', title='FULL CIRCLE', start=330.1, end=345.5, fn=s_circle),
    dict(name='16_stay_tuned', title='STAY TUNED', start=345.5, end=348.9, fn=s_outro),
]
