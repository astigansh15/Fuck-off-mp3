"""Scenes for: Myth Busted #2 - the first rap Grammy (Feb 22, 1989) never made it to live TV."""
import random, os
from engine import *
from scenes_missy import chip, panel, O_
from scenes_firstrap import bulbs, game_show, HOST, O_HOST

CAST = {}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'iconic.py')).read())

PREFIX = 'gangstashorts_myth_grammy'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (858, 300)
THEME.update(gold='#ffb703', red='#fb5607', black='#1a0f08')

FRESH, O_FRESH = ICONIC['FRESHPRINCE']
JEFF, O_JEFF = ICONIC['JAZZYJEFF']
LL, O_LL = ICONIC['LLCOOLJ']
SALT, O_SALT = ICONIC['SALT']
PEPA, O_PEPA = ICONIC['PEPA']

# Anding, the channel owner's cameo: red cap with plain "NYC" letters, hip-hop fit, LIKE & SUBSCRIBE tee
ANDING = Person('#a8744f', 'short', '#151010', glasses=True, heritage='east_asian', build=1.0)
O_ANDING = _O(shirt='#111111', pants='#3d405b', shoes='#f1f1f1', hat=('cap_text', '#d00000', 'NYC', '#ffffff', 'Anton'),
              tag=None, graphic='subscribe', fit='baggy', tex={'pants': 'denim'})


def trophy(ctx, x, y, s, t, glow=True):
    """Generic gold award trophy (original design, not a real award statue)."""
    if glow:
        radial_glow(ctx, x, y - s * 0.6, s * 1.4, '#ffe066', 0.35 + 0.1 * math.sin(t * 3))
    fill_rrect(ctx, x - s * 0.45, y - s * 0.12, s * 0.9, s * 0.22, s * 0.05, '#3d2b1f')
    rect(ctx, x - s * 0.08, y - s * 0.55, s * 0.16, s * 0.45, '#d4a017')
    ctx.new_path()
    ctx.move_to(x - s * 0.42, y - s * 1.15)
    ctx.curve_to(x - s * 0.42, y - s * 0.6, x + s * 0.42, y - s * 0.6, x + s * 0.42, y - s * 1.15)
    ctx.close_path()
    col(ctx, '#ffb703')
    ctx.fill()
    for sx in (-1, 1):
        ctx.arc(x + sx * s * 0.47, y - s * 0.95, s * 0.14, 0, 2 * PI)
        ctx.set_line_width(s * 0.05)
        col(ctx, '#d4a017')
        ctx.stroke()
    fill_ellipse(ctx, x - s * 0.15, y - s * 1.0, s * 0.06, s * 0.12, '#fff3c4', 0.8)
    star(ctx, x, y - s * 1.35, s * 0.18, s * 0.08, 5, t * 0.5, '#ffe066')


def tv_set(ctx, x, y, w, h, t, live=True, screen=None):
    fill_rrect(ctx, x - w / 2, y - h / 2, w, h, 24, '#5a3a22')
    fill_rrect(ctx, x - w / 2 + 26, y - h / 2 + 26, w - 52, h - 52, 18, screen or '#0b132b')
    for k in range(int((h - 52) / 8)):
        line(ctx, x - w / 2 + 30, y - h / 2 + 30 + k * 8, x + w / 2 - 30, y - h / 2 + 30 + k * 8, 1, '#ffffff', 0.04)
    line(ctx, x - 60, y - h / 2, x - 120, y - h / 2 - 90, 4, '#888')
    line(ctx, x + 60, y - h / 2, x + 120, y - h / 2 - 90, 4, '#888')
    if live:
        fill_rrect(ctx, x + w / 2 - 170, y - h / 2 + 40, 120, 44, 8, '#e63946' if int(t * 2) % 2 else '#7a1c24')
        text(ctx, 'LIVE', x + w / 2 - 110, y - h / 2 + 62, 28, '#ffffff')


def big_x(ctx, x, y, s, t, appear):
    p = ease_out_back(clamp((t - appear) / 0.35))
    if p <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(p, p)
    for sg in (1, -1):
        ctx.save()
        ctx.rotate(sg * 0.78)
        fill_rrect(ctx, -s, -s * 0.2, s * 2, s * 0.4, s * 0.1, '#e63946')
        ctx.restore()
    ctx.restore()


def crowd_row(ctx, t, y, seed, n=6, act='clap', h=470, x0=210, dx=132):
    rng = random.Random(seed)
    for i in range(n):
        P, O = crowd_person(rng)
        O['fit'] = 'regular'
        draw_person(ctx, P, O, x0 + i * dx, y, h, 'back', t, act if i % 2 else 'cheer_one', 'happy',
                    phase=i * 0.3, upper_only=True)


# ================================================================ S1 hook: "first rap Grammy... on live TV?" -> WRONG
def scene1(ctx, t, tg):
    contestant, o_c = game_show(ctx, t)
    text(ctx, 'THE FIRST RAP', 540, 470, 44, '#ffffff', outline='#000', ow=4)
    text(ctx, 'GRAMMY ON LIVE TV?', 540, 540, 50, THEME['gold'], outline='#000', ow=5)
    ans = t > 2.9
    if ans:
        text(ctx, '"A BIG TV NIGHT!"', 540, 625, 34, '#ffffff', outline='#000', ow=4, a=clamp((t - 2.9) / 0.3))
    wrong = t > 7.0
    draw_person(ctx, HOST, O_HOST, 320, 1210, 520, 'r', t, 'point' if wrong else 'idle_talk', 'happy', talk=not wrong, phase=0.2)
    draw_person(ctx, contestant, o_c, 730, 1180, 500, 'l', t, 'shrug' if wrong else ('hands_up' if ans else 'stand'),
                'shock' if wrong else 'happy', phase=0.5)
    if wrong:
        big_x(ctx, 540, 820, 110, t, 7.0)
        chip(ctx, 'WRONG!', 540, 960, t, 7.1, bg='#e63946', fg='#fff', size=34)
    crowd_row(ctx, t, 1760, 4)


# ================================================================ S2 Feb 22, 1989: the new category
def scene2(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#10002b'), (1, '#3c096c')])
    for k in range(40):
        fill_ellipse(ctx, (k * 131) % W, 380 + (k * 67) % 500, 2.5, 2.5, '#ffffff', 0.3 + 0.5 * abs(math.sin(t * 1.7 + k)))
    # theatre marquee
    fill_rrect(ctx, 150, 420, 780, 330, 14, '#1a0f08')
    bulbs(ctx, 165, 432, 750, 306, t, n=18)
    text(ctx, 'MUSIC AWARDS', 540, 505, 50, THEME['gold'], outline='#000', ow=4)
    text(ctx, 'FEB 22, 1989', 540, 585, 46, '#ffffff', outline='#000', ow=4)
    text(ctx, 'LOS ANGELES', 540, 655, 32, '#ffb4a2')
    rect(ctx, 150, 750, 780, 420, '#7f5539')
    for x in (230, 540, 850):
        rect(ctx, x - 70, 830, 140, 340, '#3d2b1f')
        fill_ellipse(ctx, x + 50, 1000, 8, 8, '#ffb703')
    # red carpet + spotlights
    poly(ctx, [(420, 1170), (660, 1170), (900, H), (180, H)], '#9d0208')
    for k, sx in enumerate((120, 960)):
        a = math.sin(t * 0.9 + k * 2) * 0.35
        ctx.move_to(sx, 1170)
        ctx.line_to(sx + math.sin(a - 0.08) * 900, 1170 - math.cos(a - 0.08) * 900)
        ctx.line_to(sx + math.sin(a + 0.08) * 900, 1170 - math.cos(a + 0.08) * 900)
        ctx.close_path()
        col(ctx, '#fff3c4', 0.12)
        ctx.fill()
    if t > 3.4:
        panel(ctx, [('NEW CATEGORY', '#ffffff', 40), ('BEST RAP', THEME['gold'], 54), ('PERFORMANCE', THEME['gold'], 54)],
              540, 960, t, appear=5.8, w=720)


# ================================================================ S3 handed out before the broadcast, off camera
def scene3(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#2b2d42'), (1, '#141420')])
    # backstage: empty podium, trophy on a table, TV camera pointed AWAY with cap on
    rect(ctx, 0, 1220, W, H - 1220, '#3d2b1f')
    for k in range(8):
        line(ctx, 0, 1240 + k * 80, W, 1240 + k * 80, 2, '#2b1b10', 0.6)
    # curtain
    for k in range(9):
        rect(ctx, k * 120, 380, 110, 840, '#6a040f' if k % 2 else '#7f0a14')
    fill_rrect(ctx, 380, 900, 320, 320, 10, '#5a3a22')
    trophy(ctx, 540, 900, 200, t)
    text(ctx, 'PRE-SHOW', 540, 1130, 34, THEME['gold'])
    # camera on tripod, turned off
    cx, cy = 840, 1000
    for dx in (-60, 0, 60):
        line(ctx, cx, cy + 40, cx + dx, cy + 330, 6, '#555')
    fill_rrect(ctx, cx - 110, cy - 60, 200, 110, 12, '#222')
    fill_ellipse(ctx, cx - 125, cy - 5, 40, 40, '#111')
    fill_rrect(ctx, cx + 40, cy - 50, 40, 22, 6, '#444')
    text(ctx, 'OFF', cx - 10, cy + 2, 30, '#888')
    big_x(ctx, cx - 20, cy - 5, 90, t, 2.7)
    chip(ctx, 'NOT ON TV', 540, 1250, t, 2.9, bg='#e63946', fg='#fff', size=34)
    draw_person(ctx, HOST, O_(shirt='#ffffff', jacket='#111', pants='#111', shoes='#111', tie='#111', tag='STAGEHAND'),
                230, 1600, 520, 'r', t, 'shrug', 'worried', phase=0.4)


# ================================================================ S4 Philly: Jazzy Jeff + the Fresh Prince say no
def scene4(ctx, t, tg):
    vgrad(ctx, 0, 0, W, 1250, [(0, '#ff9e00'), (1, '#ffd6a5')])
    sun_x = 820
    fill_ellipse(ctx, sun_x, 520, 70, 70, '#fff3c4')
    radial_glow(ctx, sun_x, 520, 200, '#ffe066', 0.4)
    # Philly rowhouses
    for k in range(6):
        x = k * 180
        rect(ctx, x, 620, 176, 600, ['#9c4a3c', '#b5654a', '#8c3b2e'][k % 3])
        for r in range(3):
            for c in range(2):
                rect(ctx, x + 30 + c * 70, 660 + r * 150, 50, 90, '#ffe8b8' if (r + c + k) % 3 else '#2b2d42')
        rect(ctx, x, 620, 176, 18, '#5a2e22')
    text(ctx, 'PHILADELPHIA • 1989', 540, 450, 40, '#1a0f08')
    rect(ctx, 0, 1220, W, H - 1220, '#8d99ae')
    rect(ctx, 0, 1220, W, 26, '#adb5bd')
    # DJ table with turntables
    fill_rrect(ctx, 560, 1270, 380, 70, 10, '#222')
    for k, x in enumerate((640, 860)):
        fill_ellipse(ctx, x, 1265, 70, 18, '#111')
        fill_ellipse(ctx, x, 1263, 18, 6, '#e63946')
    draw_person(ctx, JEFF, O_JEFF, 750, 1560, 520, 'l', t, 'tap' if t < 4.6 else 'hips', 'smirk', phase=0.3)
    draw_person(ctx, FRESH, O_FRESH, 320, 1560, 540, 'r', t, 'idle_talk' if t < 4.6 else 'present', 'smirk' if t < 4.6 else 'serious',
                talk=t < 4.6, phase=0.1)
    if t > 5.3:
        p = ease_out_back(clamp((t - 6.3) / 0.35))
        if p > 0:
            ctx.save()
            ctx.translate(540, 1000)
            ctx.rotate(-0.12)
            ctx.scale(p, p)
            rrect(ctx, -230, -55, 460, 110, 14)
            ctx.set_line_width(10)
            col(ctx, '#e63946')
            ctx.stroke()
            text(ctx, 'BOYCOTT', 0, 0, 72, '#e63946', outline='#fff', ow=4)
            ctx.restore()


# ================================================================ S5 other nominees reportedly stayed away too
def scene5(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#023047'), (1, '#011627')])
    # rows of empty red theatre seats
    for r in range(4):
        y = 820 + r * 120
        for c in range(7):
            x = 150 + c * 130 + (r % 2) * 30
            fill_rrect(ctx, x - 48, y - 60, 96, 90, 14, '#9d0208')
            fill_rrect(ctx, x - 52, y + 10, 104, 30, 8, '#6a040f')
            if (r, c) in ((0, 1), (1, 4), (2, 2)):
                fill_rrect(ctx, x - 40, y - 40, 80, 30, 6, '#fefae0')
                text(ctx, 'RESERVED', x, y - 25, 13, '#1a0f08')
    text(ctx, 'FEB 22, 1989', 540, 470, 52, THEME['gold'], outline='#000', ow=4)
    rect(ctx, 0, 1300, W, H - 1300, '#0b132b')
    # LL and Salt-N-Pepa outside, walking the other way
    arr = [(LL, O_LL, 280, 560, 0.0), (SALT, O_SALT, 610, 500, 0.6), (PEPA, O_PEPA, 800, 500, 1.0)]
    for P, O, x, h, ap in arr:
        p = ease(clamp((t - ap) / 1.2))
        draw_person(ctx, P, O, x + 40 * p, 1640, h, 'front' if t > 2.6 else 'r', t, 'hips' if t > 2.6 else 'walk',
                    'serious', phase=ap)
    chip(ctx, 'REPORTEDLY STAYED AWAY', 540, 700, t, 2.8, size=30)


# ================================================================ S6 they win anyway, nobody on stage
def scene6(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#240046'), (1, '#10002b')])
    for k in range(7):
        a = -PI / 2 + (k - 3) * 0.2 + 0.05 * math.sin(t * 1.4 + k)
        ctx.move_to(540, 380)
        ctx.line_to(540 + math.cos(a - 0.04) * 1300, 380 - math.sin(a - 0.04) * -1300)
        ctx.line_to(540 + math.cos(a + 0.04) * 1300, 380 - math.sin(a + 0.04) * -1300)
        ctx.close_path()
        col(ctx, '#ffb703' if k % 2 else '#ffffff', 0.07)
        ctx.fill()
    rect(ctx, 0, 1180, W, 80, '#5a3a22')
    rect(ctx, 0, 1260, W, H - 1260, '#1a0f08')
    # podium with mic, nobody there
    fill_rrect(ctx, 430, 920, 220, 260, 12, '#3a0ca3')
    line(ctx, 540, 920, 540, 820, 5, '#bbb')
    fill_ellipse(ctx, 540, 812, 14, 18, '#444')
    trophy(ctx, 760, 1180, 160, t)
    fill_rrect(ctx, 160, 440, 760, 250, 18, '#1a0f08', 0.85)
    text(ctx, 'WINNER', 540, 500, 40, '#ffffff')
    text(ctx, 'DJ JAZZY JEFF &', 540, 565, 44, THEME['gold'])
    text(ctx, 'THE FRESH PRINCE', 540, 625, 44, THEME['gold'])
    if t > 1.0:
        chip(ctx, '"PARENTS JUST DON\'T UNDERSTAND"', 540, 760, t, 1.2, size=26)
    if t > 4.0:
        chip(ctx, 'NOT IN THE ROOM', 540, 1290, t, 4.4, bg='#e63946', fg='#fff', size=34)
    rng = random.Random(21)
    for i in range(6):
        P, O = crowd_person(rng)
        draw_person(ctx, P, O, 210 + i * 132, 1780, 470, 'back', t, 'shrug' if i % 2 else 'stand', 'worried',
                    phase=i * 0.3, upper_only=True)


# ================================================================ S7 the split + the stage gets bigger (camera push-in)
def scene7(ctx, t, tg):
    z = 1.0 + 0.12 * ease(clamp((t - 4.4) / 3.0))
    ctx.save()
    ctx.translate(540, 1000)
    ctx.scale(z, z)
    ctx.translate(-540, -1000)
    vgrad(ctx, 0, 0, W, H, [(0, '#03045e'), (1, '#000814')])
    # LED wall + truss + moving heads
    rect(ctx, 140, 520, 800, 120, '#555')
    for k in range(8):
        fill_ellipse(ctx, 180 + k * 104, 650, 16, 16, ['#ff006e', '#ffbe0b', '#3a86ff', '#8338ec'][k % 4])
        a = math.sin(t * 1.3 + k) * 0.4
        ctx.move_to(180 + k * 104, 660)
        ctx.line_to(180 + k * 104 + math.sin(a - 0.05) * 900, 660 + math.cos(a - 0.05) * 900)
        ctx.line_to(180 + k * 104 + math.sin(a + 0.05) * 900, 660 + math.cos(a + 0.05) * 900)
        ctx.close_path()
        col(ctx, ['#ff006e', '#ffbe0b', '#3a86ff', '#8338ec'][k % 4], 0.08)
        ctx.fill()
    # category card splitting in two
    sp = ease(clamp((t - 1.0) / 0.8)) * 170
    for sg, lab in ((-1, 'SOLO'), (1, 'GROUP')):
        fill_rrect(ctx, 540 + sg * sp - 150, 720, 300, 150, 16, THEME['black'])
        rrect(ctx, 540 + sg * sp - 150, 720, 300, 150, 16)
        ctx.set_line_width(4)
        col(ctx, THEME['gold'])
        ctx.stroke()
        text(ctx, 'RAP', 540 + sg * sp, 760, 34, '#ffffff')
        text(ctx, lab if sp > 60 else '', 540 + sg * sp, 820, 44, THEME['gold'])
    chip(ctx, '1990: SPLIT IN TWO', 540, 450, t, 1.6, size=30)
    rect(ctx, 100, 1180, 880, 60, '#2b2d42')
    # performer on the big stage with smoke
    for k in range(6):
        fill_ellipse(ctx, 150 + k * 160 + 20 * math.sin(t + k), 1200, 140, 40, '#ffffff', 0.08)
    MC = Person('#6b3e26', 'short', '#0d0907', facial='goatee', build=1.05)
    draw_person(ctx, MC, O_(shirt='#ffbe0b', pants='#111', shoes='#fff', chain='gold', tag=None, fit='baggy'),
                540, 1250, 330, 'front', t, 'mic', 'cheer', talk=False, phase=0.2)
    ctx.restore()
    crowd_row(ctx, t, 1780, 33, n=7, act='cheer', h=480, x0=160, dx=126)


# ================================================================ S8 verdict
def scene8(ctx, t, tg):
    contestant, o_c = game_show(ctx, t)
    text(ctx, 'FIRST RAP GRAMMY?', 540, 480, 40, '#ffffff', outline='#000', ow=4)
    if t > 1.6:
        text(ctx, 'YES ✓', 540, 540, 46, '#52b788', outline='#000', ow=4, a=clamp((t - 1.6) / 0.3))
    text(ctx, 'ON LIVE TV?', 540, 610, 40, '#ffffff', outline='#000', ow=4)
    if t > 3.4:
        text(ctx, 'NO ✗', 540, 665, 46, '#e63946', outline='#000', ow=4, a=clamp((t - 3.4) / 0.3))
    draw_person(ctx, HOST, O_HOST, 320, 1210, 520, 'r', t, 'idle_talk', 'happy', talk=True, phase=0.2)
    draw_person(ctx, contestant, o_c, 730, 1180, 500, 'l', t, 'clap' if t > 3.4 else 'stand', 'happy', phase=0.5)
    crowd_row(ctx, t, 1760, 4, act='clap')


# ================================================================ S9 outro: stay tuned + Anding in the LIKE & SUBSCRIBE tee
def scene9(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1a0f08'), (1, '#3a1d0b')])
    for k in range(12):
        fill_ellipse(ctx, 200 + (k * 97) % 700, 300 + (k * 173) % 1400, 3, 3, '#ffe066', 0.4 + 0.5 * abs(math.sin(t * 2 + k)))
    lines = [('Stay tuned to', '#ffffff', 56), ('gangstashorts', THEME['gold'], 90),
             ('for more Hip Hop', '#ffffff', 56), ("legends' stories!", THEME['red'], 60)]
    for k, (s, c, sz) in enumerate(lines):
        p = ease_out_back(clamp((t - 0.1 - k * 0.15) / 0.45))
        ctx.save()
        ctx.translate(540, 420 + k * 92)
        ctx.scale(p, p)
        text(ctx, s, 0, 0, sz, c, outline='#000000', ow=7, shadow=True)
        ctx.restore()
    # stage spot + Anding pops up, points at the tee, then thumbs up
    radial_glow(ctx, 540, 1400, 420, '#ffd166', 0.35)
    fill_ellipse(ctx, 540, 1720, 300, 50, '#000000', 0.35)
    p = ease_out_back(clamp((t - 0.6) / 0.5))
    if p > 0:
        act = 'cheer_one' if t < 2.4 else ('point' if t < 4.6 else 'cheer_one')
        draw_person(ctx, ANDING, O_ANDING, 540, 1720 + (1 - p) * 500, 900, 'front', t, act, 'happy', phase=0.2)
        chip(ctx, 'ANDING', 540, 1790, t, 1.0, size=30)


SLIDES = [
    dict(name='01_hook', title='MYTH BUSTED', start=0.0, end=8.92, fn=scene1, trivia=True),
    dict(name='02_1989', title='1989', start=8.92, end=16.58, fn=scene2),
    dict(name='03_off_camera', title='OFF CAMERA', start=16.58, end=20.52, fn=scene3),
    dict(name='04_boycott', title='THE BOYCOTT', start=20.52, end=28.18, fn=scene4),
    dict(name='05_empty_seats', title='EMPTY SEATS', start=28.18, end=33.14, fn=scene5),
    dict(name='06_the_winners', title='THE WINNERS', start=33.14, end=40.52, fn=scene6),
    dict(name='07_bigger_stage', title='BIGGER STAGE', start=40.52, end=48.5, fn=scene7),
    dict(name='08_the_verdict', title='THE VERDICT', start=48.5, end=52.78, fn=scene8),
    dict(name='09_stay_tuned', title='STAY TUNED', start=52.78, end=60.0, fn=scene9),
]
