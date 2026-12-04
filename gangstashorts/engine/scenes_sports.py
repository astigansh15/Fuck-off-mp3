"""Scenes for: How hip hop took over sports (long-form A, ~3:30)."""
from batch2_common import *
import cairo
from props import trophy_cup, hoop, arena_crowd
import random
from scenes_nwa import label, stamp, night_city
from scenes_eminem import chip

PREFIX = 'gangstashorts_hiphop_sports'
LOOP_BORDER = 'flush'
STYLE_25D = True
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#ffcc00', red='#e63946', black='#0b0b0b')
RED = '#e63946'
GOLD = '#ffcc00'
LY = 470

# approximate looks only, no real likeness, no team/brand logos
RUN = Person('#6b3e26', 'short', '#0d0907', build=1.05, heritage='black')
DMC = Person('#8d5524', 'short', '#0d0907', glasses=True, build=1.15, heritage='black')
JMJ = Person('#5a3424', 'short', '#0d0907', facial='mustache', build=1.05, heritage='black')
EXEC = Person('#f1c27d', 'short', '#6c584c', glasses=True, build=1.1, age=1)
AI = Person('#5a3424', 'cornrows', '#0d0907', build=0.95, heritage='black')
KIDA = Person('#6b3e26', 'cornrows', '#0d0907', build=0.8)
STERN = Person('#f1c27d', 'gray_short', '#9a9a9a', glasses=True, build=1.05, age=1, heritage='white')
JAY = Person('#5a3424', 'short', '#0d0907', build=1.1, heritage='black')
CANO = Person('#c68642', 'short', '#0d0907', facial='goatee', build=1.1, heritage='afro_latino')
KD = Person('#6b3e26', 'short', '#0d0907', facial='beard', build=0.95, heritage='black')
DRAKE = Person('#c68642', 'short', '#0d0907', facial='beard', build=1.05)
DRE = Person('#6b3e26', 'short', '#0d0907', facial='goatee', build=1.15, heritage='black')
SNOOP = Person('#6b3e26', 'braids_long', '#0d0907', facial='goatee', build=0.9, heritage='black')
EM = Person('#f1c27d', 'buzz', '#5a4030', build=1.0, heritage='white')
MARY = Person('#8d5524', 'long', '#e9c46a', female=True, earrings='#ffcc00', build=0.95, heritage='black')
KDOT = Person('#6b3e26', 'braids_long', '#0d0907', facial='beard', build=0.9, heritage='black')
FIFTY = Person('#5a3424', 'bald', '#0d0907', build=1.3, heritage='black')

O_RUN = O_(shirt='#111111', jacket='#111111', pants='#111111', shoes='#ffffff', tag='RUN', hat=('fedora', '#111'), chain='gold', sleeves='long', stripe='#ffffff')
O_DMC = O_(shirt='#111111', jacket='#111111', pants='#111111', shoes='#ffffff', tag='DMC', hat=('fedora', '#111'), chain='gold', sleeves='long', stripe='#ffffff')
O_JMJ = O_(shirt='#111111', jacket='#111111', pants='#111111', shoes='#ffffff', tag='JAM MASTER JAY', hat=('fedora', '#111'), chain='gold', sleeves='long', stripe='#ffffff')
O_EXEC = O_(shirt='#f1faee', jacket='#495057', pants='#495057', shoes='#111', tie='#1d3557', collar=True, tag='SHOE EXEC')
O_AI = O_(shirt='#e63946', pants='#e63946', shoes='#111', tag='ALLEN IVERSON', jersey='3', chain='gold')
O_AI_SUIT = O_(shirt='#f1faee', jacket='#6c757d', pants='#6c757d', shoes='#111', tag='ALLEN IVERSON', fit='baggy', collar=True)
O_KIDA = O_(shirt='#e63946', pants='#1d3557', shoes='#fff', fit='baggy', jersey='3')
O_STERN = O_(shirt='#f1faee', jacket='#1d3557', pants='#1d3557', shoes='#111', tie='#e63946', collar=True, tag='DAVID STERN')
O_JAY = O_(shirt='#f1faee', jacket='#111111', pants='#111111', shoes='#111', tag='JAY-Z', collar=True)
O_CANO = O_(shirt='#f8f9fa', pants='#f8f9fa', shoes='#111', tag='ROBINSON CANO', hat=('cap', '#1d3557'), stripe='#1d3557', sleeves='long')
O_KD = O_(shirt='#3a86ff', pants='#3a86ff', shoes='#fff', tag='KEVIN DURANT', jersey='35')
O_DRAKE = O_(shirt='#111111', jacket='#111111', pants='#111', shoes='#fff', tag='DRAKE', chain='gold', fit='baggy')
O_DRE = O_(shirt='#111111', pants='#111', shoes='#fff', tag='DR. DRE', fit='baggy', hat=('cap', '#111'))
O_SNOOP = O_(shirt='#1d3557', jacket='#1d3557', pants='#1d3557', shoes='#fff', tag='SNOOP DOGG', fit='baggy', chain='gold', tex={'jacket': 'paisley'})
O_EM = O_(shirt='#111111', pants='#111', shoes='#fff', tag='EMINEM', fit='baggy', hat=('cap', '#111'))
O_MARY = O_(shirt='#e5e5e5', dress='#e5e5e5', pants='#e5e5e5', shoes='#111', tag='MARY J. BLIGE', chain='gold')
O_KDOT = O_(shirt='#f1faee', pants='#111', shoes='#111', tag='KENDRICK LAMAR', fit='baggy')
O_FIFTY = O_(shirt='#111111', pants='#111', shoes='#fff', tag='50 CENT', fit='baggy', chain='gold')


# ------------------------------------------------------------------ helpers
def sneaker(ctx, x, y, s, rot=0.0, c='#ffffff', stripe='#111'):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    poly(ctx, [(-60, 10), (-60, -20), (-20, -30), (10, -10), (60, 0), (64, 18), (-60, 18)], c)
    rect(ctx, -62, 14, 128, 10, '#adb5bd')
    for k in range(3):
        line(ctx, -30 + k * 14, -18, -18 + k * 14, 8, 4, stripe)
    ctx.restore()


def arena(ctx, t, glow='#ffcc00'):
    vgrad(ctx, 0, 0, W, H, [(0, '#10002b'), (1, '#000')])
    for r in range(5):
        for k in range(14):
            on = (int(t * 3) + k * 7 + r * 3) % 11 == 0
            fill_ellipse(ctx, 120 + k * 64, 520 + r * 60, 18, 14, '#fff' if on else '#3c096c', 0.9 if on else 0.6)
    moving_beams(ctx, t, n=4, top=240, bottom=1150, a=0.1)
    rect(ctx, 0, 1150, W, H - 1150, '#5a189a')


def court(ctx, t, team=('#e63946', '#f1faee', '#1d3557'), signs=('LET\'S GO!', 'MVP', '#3'), board=('HOME OF THE ANSWER', 'DEFENSE!  DEFENSE!')):
    vgrad(ctx, 0, 0, W, H, [(0, '#0b132b'), (1, '#0b0b0b')])
    # arena lights
    for k in range(6):
        radial_glow(ctx, 90 + k * 180, 250, 120, '#fff3c4', 0.18)
    arena_crowd(ctx, t, 470, 1040, seed=17, team=team, signs=signs, board=board)
    # hardwood floor with planks, key and three-point line
    g = cairo.LinearGradient(0, 1150, 0, H)
    g.add_color_stop_rgb(0, 0.86, 0.66, 0.43); g.add_color_stop_rgb(1, 0.70, 0.50, 0.30)
    ctx.new_path(); ctx.rectangle(0, 1150, W, H - 1150); ctx.set_source(g); ctx.fill()
    for k in range(16):
        yy = 1150 + (k ** 1.35) * 9
        rect(ctx, 0, yy, W, 2, '#a9774d', 0.55)
    for k in range(9):
        line(ctx, (k * 157) % W, 1150, (k * 157) % W - 40, H, 1.5, '#a9774d', 0.35)
    fill_ellipse(ctx, 540, 1180, 420, 22, '#ffffff', 0.10)   # floor shine
    ctx.new_path(); ctx.arc(540, 1520, 230, math.pi, 2 * math.pi); ctx.set_line_width(6); col(ctx, '#fff', 0.85); ctx.stroke()
    poly(ctx, [(760, 1150), (1080, 1150), (1080, 1330), (840, 1330)], '#c1121f', 0.55)  # the paint
    line(ctx, 840, 1330, 1080, 1330, 5, '#fff', 0.85)
    line(ctx, 760, 1150, 840, 1330, 5, '#fff', 0.85)
    hoop(ctx, 985, 1330, 0.92, t)


def memo(ctx, x, y, s, tg, appear, items):
    if tg < appear:
        return
    p = ease_out_back(clamp((tg - appear) / 0.35))
    ctx.save(); ctx.translate(x, y); ctx.scale(p * s, p * s)
    fill_rrect(ctx, -230, -260, 460, 520, 8, '#fdfaf2')
    text(ctx, 'DRESS CODE', 0, -205, 44, '#111')
    for k, (nm, ap) in enumerate(items):
        yy = -120 + k * 80
        text(ctx, nm, -20, yy, 34, '#111')
        if tg > ap:
            line(ctx, -150, yy - 22, 120, yy + 22, 8, RED)
            line(ctx, 120, yy - 22, -150, yy + 22, 8, RED)
    ctx.restore()


def trophy(ctx, x, y, s, t, c=None):
    trophy_cup(ctx, x, y, s * 0.62, t, c)


def confetti(ctx, t, n=50, seed=3):
    rng = random.Random(seed)
    for k in range(n):
        x = (rng.random() * W + 30 * math.sin(t * 2 + k)) % W
        y = (rng.random() * 1400 + t * 220 * (0.6 + rng.random())) % 1400 + 240
        rect(ctx, x, y, 14, 8, [GOLD, RED, '#fff', '#3a86ff'][k % 4], 0.9)


# ------------------------------------------------------------------ scenes
def s_hook(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3a0ca3'), (1, '#10002b')])
    particles(ctx, t, n=20, seed=3, c=GOLD, a=0.35)
    rect(ctx, 0, 1150, W, H - 1150, '#240046')
    sneaker(ctx, 260, 900, 1.6, -0.2 + 0.1 * math.sin(t * 2))
    memo(ctx, 540, 920, 0.45, tg, 1.5, [('JERSEYS', 99), ('CHAINS', 99)])
    trophy(ctx, 770, 1050, 0.9, t)
    if tg < 5.2:
        label(ctx, 'SNEAKERS · DRESS CODE · SUPER BOWL', 'WHAT DO THEY HAVE IN COMMON?', tg, 0.1, y=620)
    elif tg < 12.3:
        stamp(ctx, 'HIP HOP CHANGED ALL 3', tg, 5.3, y=620, size=70, red=(-1,))
    else:
        stamp(ctx, 'BACK TO 1986', tg, 12.4, y=620, size=84, red=(-1,))


def s_msg(ctx, t, tg):
    arena(ctx, t)
    stage_rig(ctx, t, floor=1150)
    for k, (P, O) in enumerate(((RUN, O_RUN), (DMC, O_DMC), (JMJ, O_JMJ))):
        draw_person(ctx, P, O, 300 + k * 240, 1380, 390, 'front', t, 'mic' if k < 2 else 'point', 'happy', talk=k < 2, phase=k * 0.3)
    crowd_backs(ctx, t, 41, acts=('hands_up', 'cheer'))
    if tg > 28.0:
        for k in range(10):
            sneaker(ctx, 120 + k * 92, 1500 - 30 * abs(math.sin(t * 3 + k)), 0.7, 0.3 * math.sin(t * 2 + k))
    if tg < 25.3:
        label(ctx, 'MADISON SQUARE GARDEN', 'NEW YORK · JULY 1986', tg, 15.8, y=LY)
        if tg > 20.0:
            chip(ctx, 'RUN-DMC · "MY ADIDAS"', 540, LY + 110, tg, 20.0, bg=GOLD, fg='#111', size=32)
    elif tg < 31.3:
        stamp(ctx, 'HOLD UP YOUR SNEAKERS!', tg, 25.4, y=LY + 40, size=70, red=(-1,))
    elif tg < 33.9:
        label(ctx, 'IN THE CROWD:', 'A SHOE COMPANY EXECUTIVE', tg, 31.4, y=LY)
    elif tg < 39.4:
        stamp(ctx, '~$1 MILLION DEAL', tg, 34.0, y=LY + 40, size=84, red=(0,))
    elif tg < 44.6:
        label(ctx, 'GUINNESS WORLD RECORDS', 'FIRST SNEAKER DEAL OUTSIDE SPORTS', tg, 39.5, y=LY)
    elif tg < 52.6:
        stamp(ctx, 'RAPPERS = THE NEW ATHLETES', tg, 44.7, y=LY + 40, size=58, red=(-1,))
    else:
        stamp(ctx, 'AND THEN... ATHLETES', tg, 52.7, y=LY + 40, size=70, red=(-1,))


def s_iverson(ctx, t, tg):
    court(ctx, t)
    draw_person(ctx, AI, O_AI, 400, 1600, 470, 'r', t, 'walk' if tg < 66 else 'point', 'happy', phase=0.2)
    if tg > 68.9:
        draw_person(ctx, KIDA, O_KIDA, 760, 1600, 340, 'l', t, 'cheer_one', 'happy', phase=0.5)
    if tg < 60.9:
        label(ctx, 'PHILADELPHIA', 'THE LATE 1990s', tg, 58.6, y=LY)
    elif tg < 68.9:
        label(ctx, 'ALLEN IVERSON', 'CORNROWS · TATTOOS · BAGGY · CHAINS', tg, 61.0, y=LY)
    elif tg < 72.5:
        stamp(ctx, 'KIDS COPY HIS STYLE', tg, 69.0, y=LY + 40, size=72, red=(-1,))
    elif tg < 74.6:
        label(ctx, 'THE LEAGUE ISN\'T HAPPY', None, tg, 72.6, y=LY)
    else:
        stamp(ctx, 'HOW FAR WOULD THEY GO?', tg, 74.7, y=LY + 40, size=66, red=(-1,))


def s_dresscode(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1d3557'), (1, '#0b0b0b')])
    rect(ctx, 0, 1150, W, H - 1150, '#343a40')
    if tg < 96.5:
        memo(ctx, 540, 860, 0.95, tg, 80.6, [('JERSEYS', 84.5), ('DO-RAGS', 85.3), ('BIG CHAINS', 86.4), ('SNEAKERS', 87.7)])
        draw_person(ctx, STERN, O_STERN, 220, 1600, 420, 'r', t, 'point', 'serious', talk=True, phase=0.2)
        if tg < 84.5:
            label(ctx, 'OCTOBER 2005', 'COMMISSIONER DAVID STERN', tg, 79.1, y=LY)
        elif tg < 90.1:
            pass
        elif tg < 93.8:
            stamp(ctx, 'THE "AI RULE"', tg, 90.2, y=LY + 30, size=84, red=(-1,))
        else:
            label(ctx, 'IVERSON:', '"AIMED AT MY GENERATION"', tg, 93.9, y=LY)
    elif tg < 102.1:
        draw_person(ctx, AI, O_AI_SUIT, 540, 1600, 480, 'front', t, 'shrug', 'happy', phase=0.2)
        stamp(ctx, 'BIG, BAGGY SUITS', tg, 96.6, y=LY + 40, size=78, red=(-1,))
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000')])
        for k in range(10):
            if (int(t * 6) + k * 3) % 5 == 0:
                star(ctx, 150 + k * 85, 650 + (k % 3) * 140, 26, 9, 8, t, '#fff', 0.9)
        rect(ctx, 0, 1150, W, H - 1150, '#495057')
        x = lerp(220, 640, clamp((tg - 102.1) / 8))
        draw_person(ctx, KD, O_(shirt='#ffbe0b', jacket='#7b2cbf', pants='#111', shoes='#fff', tag='TUNNEL FIT', chain='gold', tex={'jacket': 'satin'}),
                    x, 1600, 470, 'r', t, 'walk', 'happy', phase=0.2)
        if tg < 107.4:
            stamp(ctx, 'THE TUNNEL = A RUNWAY', tg, 102.2, y=LY + 40, size=70, red=(-1,))
        else:
            label(ctx, 'PLAYERS DRESS FOR THE CAMERAS', 'LIKE A RED CARPET', tg, 107.5, y=LY)


def s_rocnation(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#f8f9fa'), (1, '#adb5bd')])
    for k in range(4):
        rect(ctx, 150 + k * 210, 500, 150, 560, '#dee2e6')
        rect(ctx, 150 + k * 210, 500, 150, 560, '#90e0ef', 0.25)
    rect(ctx, 0, 1150, W, H - 1150, '#6c757d')
    fill_rrect(ctx, 180, 1100, 720, 70, 10, '#3d2b1f')
    fill_rrect(ctx, 460, 1060, 160, 40, 4, '#fdfaf2')
    draw_person(ctx, JAY, O_JAY, 300, 1600, 470, 'r', t, 'idle_talk' if tg < 125 else 'clap', 'happy', talk=tg < 125, phase=0.2)
    if tg > 121.5 and tg < 125.4:
        draw_person(ctx, CANO, O_CANO, 780, 1600, 460, 'l', t, 'cheer_one', 'happy', phase=0.6)
    elif tg >= 125.4:
        draw_person(ctx, KD, O_KD, 780, 1600, 500, 'l', t, 'cheer_one', 'happy', phase=0.6)
    if tg < 117.4:
        stamp(ctx, 'HIP HOP RUNS THE BUSINESS', tg, 111.4, y=LY + 40, size=62, red=(-1,))
    elif tg < 121.5:
        label(ctx, 'APRIL 2013', 'JAY-Z LAUNCHES ROC NATION SPORTS', tg, 117.5, y=LY)
    elif tg < 125.4:
        label(ctx, 'FIRST CLIENT', 'YANKEES STAR ROBINSON CANO', tg, 121.6, y=LY)
    elif tg < 128.6:
        label(ctx, 'JUNE 2013', 'KEVIN DURANT SIGNS TOO', tg, 125.5, y=LY)
    else:
        stamp(ctx, 'FROM MARCY TO THE TABLE', tg, 128.7, y=LY + 40, size=64, red=(-1,))


def s_drake(ctx, t, tg):
    court(ctx, t, team=('#ce1141', '#ffffff', '#111111'), signs=('TORONTO!', 'LET\'S GO!', 'DRAKE!'), board=('TORONTO', 'LET\'S GO!  LET\'S GO!'))
    if tg > 146.7:
        confetti(ctx, t)
        trophy(ctx, 770, 1100, 0.9, t)
    draw_person(ctx, DRAKE, O_DRAKE, 400, 1600, 470, 'r', t, 'cheer' if tg > 150 else ('idle_talk' if tg > 141 else 'stand'), 'happy', phase=0.2)
    if tg < 137.8:
        label(ctx, 'TORONTO', 'SEPTEMBER 2013', tg, 134.9, y=LY)
    elif tg < 141.4:
        label(ctx, 'DRAKE', 'THE RAPTORS\' GLOBAL AMBASSADOR', tg, 137.9, y=LY)
    elif tg < 146.7:
        label(ctx, 'NEW ENERGY', 'THE MOST FAMOUS COURTSIDE SEAT', tg, 141.5, y=LY)
    elif tg < 151.2:
        stamp(ctx, '2019 NBA CHAMPIONS', tg, 146.8, y=LY + 40, size=72, red=(0,))
    else:
        label(ctx, 'DRAKE, COURTSIDE', 'CELEBRATING LIKE A PLAYER', tg, 151.3, y=LY)


def s_superbowl(ctx, t, tg):
    if tg < 161.9:
        vgrad(ctx, 0, 0, W, H, [(0, '#3c096c'), (1, '#10002b')])
        particles(ctx, t, n=24, seed=29, c=GOLD, a=0.5)
        p = 1 + 0.06 * math.sin(t * 5)
        ctx.save(); ctx.translate(540, 820); ctx.scale(p, p)
        text(ctx, '?', 0, 0, 300, GOLD, outline='#000', ow=10, shadow=True)
        ctx.restore()
        rect(ctx, 0, 1150, W, H - 1150, '#240046')
        label(ctx, 'HIP HOP ON THE BIGGEST STAGE', 'GUESS WHAT HAPPENED', tg, 155.8, y=LY)
        if tg > 159.0:
            n = 3 - int(clamp(tg - 159.0, 0, 2.99))
            fill_ellipse(ctx, 870, 1050, 70, 70, RED)
            text(ctx, str(n), 870, 1050, 80, '#fff')
        return
    vgrad(ctx, 0, 0, W, H, [(0, '#03045e'), (1, '#000')])
    for r in range(6):
        for k in range(15):
            on = (int(t * 4) + k * 5 + r) % 9 == 0
            fill_ellipse(ctx, 100 + k * 62, 480 + r * 55, 14, 10, '#fff' if on else '#1d3557', 0.9)
    moving_beams(ctx, t, n=5, top=240, bottom=1200, a=0.12)
    rect(ctx, 0, 1150, W, H - 1150, '#2d6a4f')
    for k in range(6):
        rect(ctx, 0, 1180 + k * 120, W, 4, '#fff', 0.6)
    fill_rrect(ctx, 160, 1100, 760, 80, 10, '#f1faee')
    cast = [(DRE, O_DRE, 166.7), (SNOOP, O_SNOOP, 168.0), (EM, O_EM, 169.2), (MARY, O_MARY, 169.6), (KDOT, O_KDOT, 171.2), (FIFTY, O_FIFTY, 172.3)]
    for k, (P, O, ap) in enumerate(cast):
        if tg > ap:
            draw_person(ctx, P, O, 170 + k * 148, 1110, 300, 'front', t, 'mic' if k != 0 else 'point', 'happy', talk=True, phase=k * 0.25)
    if tg > 179.6:
        trophy(ctx, 540, 1000, 0.9, t)
    if tg < 166.7:
        label(ctx, 'FEB 13, 2022 · SUPER BOWL LVI', 'LOS ANGELES', tg, 162.0, y=LY)
    elif tg < 174.8:
        pass
    elif tg < 179.6:
        stamp(ctx, 'A HIP HOP HALFTIME', tg, 174.9, y=LY + 40, size=78, red=(-1,))
    else:
        label(ctx, 'FIRST HALFTIME SHOW TO WIN AN EMMY', 'OUTSTANDING VARIETY SPECIAL', tg, 179.7, y=LY)


def s_ending(ctx, t, tg):
    arena(ctx, t)
    crowd_backs(ctx, t, 47, acts=('hands_up', 'cheer'))
    if tg > 197.2:
        for k in range(10):
            sneaker(ctx, 120 + k * 92, 1500 - 30 * abs(math.sin(t * 3 + k)), 0.7, 0.3 * math.sin(t * 2 + k))
    if tg < 191.5:
        label(ctx, 'HOW DID HIP HOP TAKE OVER SPORTS?', None, tg, 188.5, y=LY)
    elif tg < 197.2:
        label(ctx, 'SNEAKERS -> DRESS CODE', '-> RUNNING THE SHOW', tg, 191.6, y=LY)
    elif tg < 203.7:
        stamp(ctx, 'REMEMBER THOSE SHOES?', tg, 197.3, y=LY + 40, size=70, red=(-1,))
    else:
        stamp(ctx, 'SPORTS WAS NEVER THE SAME', tg, 203.8, y=LY + 40, size=60, red=(-1,))


def s_outro(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#111111'), (1, '#0b0b0b')])
    moving_beams(ctx, t, n=3, top=240, bottom=1600, a=0.08)
    particles(ctx, t, n=20, seed=53, c=GOLD, a=0.35)
    sneaker(ctx, 540, 1260, 1.3, -0.15)
    outro_lines(ctx, t, GOLD, RED)


SLIDES = [
    dict(name='01_three_things', title='3 THINGS', start=0.0, end=15.7, fn=s_hook, trivia=True),
    dict(name='02_my_adidas', title='SHOES IN THE AIR', start=15.7, end=58.5, fn=s_msg),
    dict(name='03_iverson', title='THE ANSWER', start=58.5, end=79.0, fn=s_iverson),
    dict(name='04_dress_code', title='THE DRESS CODE', start=79.0, end=111.3, fn=s_dresscode),
    dict(name='05_roc_nation_sports', title='ROC NATION SPORTS', start=111.3, end=134.8, fn=s_rocnation),
    dict(name='06_drake_raptors', title='COURTSIDE', start=134.8, end=155.7, fn=s_drake),
    dict(name='07_super_bowl', title='THE SUPER BOWL', start=155.7, end=188.4, fn=s_superbowl),
    dict(name='08_never_the_same', title='NEVER THE SAME', start=188.4, end=206.4, fn=s_ending),
    dict(name='09_stay_tuned', title='STAY TUNED', start=206.4, end=209.6, fn=s_outro),
]
