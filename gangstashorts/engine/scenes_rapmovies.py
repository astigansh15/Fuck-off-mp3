"""Scenes for: How rappers took over Hollywood (long-form A, ~4:21)."""
from batch2_common import *
from scenes_nwa import label, stamp, night_city
from scenes_eminem import chip

PREFIX = 'gangstashorts_rap_movies'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#ffcc00', red='#e63946', black='#0b0b0b')
RED = '#e63946'
GOLD = '#ffcc00'
LY = 470

# approximate looks only, no real likeness
WILL = Person('#8d5524', 'short', '#0d0907', build=1.05, heritage='black')
JEFF = Person('#6b3e26', 'short', '#0d0907', facial='mustache', build=1.0, heritage='black')
CUBE = Person('#5a3424', 'curly', '#0d0907', build=1.15, heritage='black')
JOHN = Person('#6b3e26', 'short', '#0d0907', facial='goatee', glasses=True, build=1.0, heritage='black')
ICET = Person('#6b3e26', 'short', '#0d0907', facial='goatee', build=1.1, heritage='black')
PAC = Person('#7a4a2a', 'bald', '#0d0907', facial='goatee', build=1.0, heritage='black')
JANET = Person('#8d5524', 'long', '#1a0f0a', female=True, earrings='#ffcc00', build=0.9, heritage='black')
POOH = Person('#5a3424', 'short', '#0d0907', facial='beard', build=1.1, heritage='black')
EM = Person('#f1c27d', 'buzz', '#5a4030', build=0.95, heritage='white')
LATIFAH = Person('#7a4a2a', 'long', '#0d0907', female=True, earrings='#ffcc00', build=1.15, heritage='black')
JUICYJ = Person('#5a3424', 'cornrows', '#0d0907', facial='goatee', build=1.1, heritage='black')
DJPAUL = Person('#6b3e26', 'short', '#0d0907', facial='beard', build=1.25, heritage='black')
LUDA = Person('#6b3e26', 'cornrows', '#0d0907', facial='goatee', build=1.05, heritage='black')
COMMON = Person('#6b3e26', 'bald', '#0d0907', facial='beard', build=1.0, heritage='black')
LEGEND = Person('#8d5524', 'short', '#0d0907', build=0.95, heritage='black')
FAN = Person('#c68642', 'short', '#1a1a1a', build=1.0)

O_WILL = O_(shirt='#ff006e', jacket='#3a86ff', pants='#111', shoes='#fff', tag='WILL SMITH', hat=('cap', '#ffbe0b'),
            fit='baggy')
O_WILL_PILOT = O_(shirt='#6b705c', jacket='#6b705c', pants='#6b705c', shoes='#111', tag='WILL SMITH', sleeves='long',
                  collar=True)
O_WILL_SUIT = O_(shirt='#ffffff', jacket='#111111', pants='#111111', shoes='#111', tie='#111', tag='WILL SMITH',
                 collar=True)
O_JEFF = O_(shirt='#ffbe0b', pants='#1f2a44', shoes='#fff', tag='DJ JAZZY JEFF', fit='baggy')
O_CUBE = O_(shirt='#111111', pants='#1f2a44', shoes='#fff', tag='ICE CUBE', fit='baggy', hat=('cap', '#111'))
O_CUBE_FRI = O_(shirt='#f1faee', pants='#1d3557', shoes='#fff', tag='ICE CUBE', fit='baggy', tex={'pants': 'denim'})
O_JOHN = O_(shirt='#2b2d42', pants='#111', shoes='#fff', tag='JOHN SINGLETON', hat=('cap', '#111'), fit='baggy')
O_ICET = police_uniform(tag='ICE-T')
O_PAC = O_(shirt='#f1faee', jacket='#111', pants='#1f2a44', shoes='#111', tag='TUPAC', fit='baggy', chain='gold')
O_JANET = O_(shirt='#e9c46a', pants='#1f2a44', shoes='#111', tag='JANET JACKSON', tex={'pants': 'denim'})
O_POOH = O_(shirt='#2a9d8f', pants='#111', shoes='#fff', tag='DJ POOH', fit='baggy')
O_EM = O_(shirt='#6c757d', pants='#1f2a44', shoes='#fff', tag='EMINEM', fit='baggy', hat=('beanie', '#111'),
          tex={'pants': 'denim'})
O_LATIFAH = O_(shirt='#7b2cbf', dress='#7b2cbf', pants='#7b2cbf', shoes='#111', tag='QUEEN LATIFAH', chain='gold')
O_JUICYJ = O_(shirt='#111', jacket='#e63946', pants='#111', shoes='#fff', tag='JUICY J', chain='gold', fit='baggy')
O_DJPAUL = O_(shirt='#111', jacket='#ffcc00', pants='#111', shoes='#fff', tag='DJ PAUL', chain='gold', fit='baggy')
O_LUDA = O_(shirt='#3a86ff', pants='#111', shoes='#fff', tag='LUDACRIS', fit='baggy')
O_COMMON = O_(shirt='#f1faee', jacket='#2b2d42', pants='#2b2d42', shoes='#111', tag='COMMON', collar=True)
O_LEGEND = O_(shirt='#f1faee', jacket='#6c757d', pants='#111', shoes='#111', tag='JOHN LEGEND', collar=True)
O_FAN = O_(shirt='#457b9d', pants='#111', shoes='#fff', fit='baggy')


# ------------------------------------------------------------------ helpers
def big_money(ctx, s, x, y, size, tg, appear):
    if tg < appear:
        return
    p = ease_out_back(clamp((tg - appear) / 0.35))
    ctx.save(); ctx.translate(x, y); ctx.scale(p, p)
    text(ctx, s, 0, 0, size, GOLD, outline='#000', ow=10, shadow=True)
    ctx.restore()


def saucer(ctx, x, y, s, t):
    fill_ellipse(ctx, x, y + 40 * s, 420 * s, 60 * s, '#22223b', 0.6)
    fill_ellipse(ctx, x, y, 380 * s, 70 * s, '#4a4e69')
    fill_ellipse(ctx, x, y - 40 * s, 150 * s, 60 * s, '#9a8c98')
    for k in range(9):
        on = (int(t * 4) + k) % 3 == 0
        fill_ellipse(ctx, x - 300 * s + k * 75 * s, y + 10 * s, 14 * s, 10 * s, '#90e0ef' if on else '#3a506b')
    vgrad(ctx, x - 90 * s, y + 60 * s, 180 * s, 420 * s, [(0, '#90e0ef', 0.35), (1, '#90e0ef', 0.0)])


def film_camera(ctx, x, y, s, t):
    fill_rrect(ctx, x - 90 * s, y - 50 * s, 180 * s, 100 * s, 12 * s, '#2b2d42')
    for dx in (-50, 40):
        ctx.save(); ctx.translate(x + dx * s, y - 90 * s); ctx.rotate(t * 2)
        fill_ellipse(ctx, 0, 0, 45 * s, 45 * s, '#111')
        for a in range(5):
            fill_ellipse(ctx, 25 * s * math.cos(a * 1.25), 25 * s * math.sin(a * 1.25), 8 * s, 8 * s, '#495057')
        ctx.restore()
    fill_rrect(ctx, x + 90 * s, y - 25 * s, 60 * s, 50 * s, 6 * s, '#111')
    line(ctx, x, y + 50 * s, x - 70 * s, y + 220 * s, 8 * s, '#111')
    line(ctx, x, y + 50 * s, x + 70 * s, y + 220 * s, 8 * s, '#111')
    line(ctx, x, y + 50 * s, x, y + 230 * s, 8 * s, '#111')


def clapper(ctx, x, y, s, t, title):
    fill_rrect(ctx, x - 130 * s, y - 50 * s, 260 * s, 150 * s, 8 * s, '#111')
    ang = -0.35 * abs(math.sin(t * 3))
    ctx.save(); ctx.translate(x - 130 * s, y - 50 * s); ctx.rotate(ang)
    rect(ctx, 0, -36 * s, 260 * s, 36 * s, '#fff')
    for k in range(6):
        poly(ctx, [(k * 45 * s, -36 * s), (k * 45 * s + 22 * s, -36 * s), (k * 45 * s + 2 * s, 0), (k * 45 * s - 20 * s, 0)], '#111')
    ctx.restore()
    text(ctx, title, x, y + 30 * s, fit_size(ctx, title, 230 * s, 34 * s), '#fff')


def trophy(ctx, x, y, s, t):
    radial_glow(ctx, x, y - 120 * s, 200 * s, GOLD, 0.25)
    fill_rrect(ctx, x - 60 * s, y - 20 * s, 120 * s, 40 * s, 6 * s, '#3d2b1f')
    fill_rrect(ctx, x - 18 * s, y - 230 * s, 36 * s, 210 * s, 14 * s, GOLD)
    fill_ellipse(ctx, x, y - 250 * s, 26 * s, 30 * s, GOLD)
    sparkle(ctx, x + 40 * s, y - 220 * s + 10 * math.sin(t * 3), 10 * s, '#fff', 0.8)


def tv_frame(ctx, x, y, w, h, t, inner='#1d3557'):
    fill_rrect(ctx, x - 14, y - 14, w + 28, h + 28, 16, '#222')
    rect(ctx, x, y, w, h, inner)
    for k in range(6):
        rect(ctx, x, y + ((t * 60 + k * h / 6) % h), w, 3, '#ffffff', 0.05)


def porch(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#ffbe0b'), (1, '#fb8500')])
    fill_ellipse(ctx, 820, 560, 90, 90, '#fff3b0', 0.9)
    for k in range(3):
        rect(ctx, 120 + k * 300, 700, 260, 450, ['#e9c46a', '#f4a261', '#2a9d8f'][k])
        rect(ctx, 120 + k * 300, 680, 260, 30, '#6d4c41')
        fill_rrect(ctx, 170 + k * 300, 800, 70, 90, 4, '#fdfaf2')
        fill_rrect(ctx, 300 + k * 300, 900, 60, 250, 4, '#6d4c41')
    rect(ctx, 0, 1150, W, H - 1150, '#8d6e63')
    rect(ctx, 0, 1150, W, 30, '#bcaaa4')


def red_carpet(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#1a1423'), (1, '#000')])
    moving_beams(ctx, t, n=4, top=240, bottom=1300, a=0.1)
    for k in range(10):
        if (int(t * 5) + k * 3) % 7 == 0:
            star(ctx, 180 + k * 80, 700 + (k % 3) * 120, 22, 8, 8, t, '#fff', 0.9)   # camera flashes
    rect(ctx, 0, 1150, W, H - 1150, '#3d0b12')
    poly(ctx, [(420, 1150), (660, 1150), (900, 1920), (180, 1920)], '#c1121f')


# ------------------------------------------------------------------ scenes
def s_hook(ctx, t, tg):
    if tg < 11.0:
        porch(ctx, t)
        draw_person(ctx, CUBE, O_CUBE_FRI, 380, 1560, 450, 'r', t, 'idle_talk', 'happy', talk=True, phase=0.2)
        draw_person(ctx, POOH, O_POOH, 720, 1560, 440, 'l', t, 'clap', 'happy', phase=0.6)
        big_money(ctx, '$3.5 MILLION', 540, 720, 104, tg, 0.0)
        if 2.8 < tg < 8.3:
            chip(ctx, 'ONE DAY · ONE PORCH · SOUTH CENTRAL', 540, 830, tg, 2.8, bg='#111', fg='#fff', size=28)
        if tg > 8.3:
            big_money(ctx, '-> $27 MILLION+', 540, 850, 80, tg, 8.3)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#03045e'), (1, '#000000')])
        night_city(ctx, t, y=1150)
        moving_beams(ctx, t, n=4, top=240, bottom=1150, a=0.12)
        rect(ctx, 0, 1150, W, H - 1150, '#1b1b1b')
        film_camera(ctx, 830, 1080, 0.7, t)
        if tg < 15.2:
            fill_ellipse(ctx, 540, 1250, 90, 260, '#000', 0.9)
            label(ctx, 'THE WRITER?', 'THE ANGRIEST VOICE FROM N.W.A', tg, 11.1, y=620)
        else:
            draw_person(ctx, CUBE, O_CUBE, 540, 1580, 480, 'front', t, 'stand', 'serious', phase=0.2)
            if tg < 16.8:
                stamp(ctx, 'ICE CUBE', tg, 15.2, y=620, size=110, red=(1,))
            elif tg < 21.4:
                stamp(ctx, 'RAPPERS -> HOLLYWOOD', tg, 16.8, y=620, size=66, red=(-1,))
            else:
                label(ctx, 'REMEMBER THAT NUMBER', 'IT STARTS WITH A SITCOM', tg, 21.4, y=620)

def s_fresh(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#90e0ef'), (1, '#caf0f8')])
    # mansion living room set
    rect(ctx, 0, 450, W, 700, '#f1faee')
    for k in range(3):
        fill_rrect(ctx, 180 + k * 260, 520, 190, 300, 90, '#a8dadc')
    fill_rrect(ctx, 300, 1000, 480, 120, 30, '#e76f51')
    rect(ctx, 0, 1150, W, H - 1150, '#bc6c25')
    spots(ctx, [300, 780], 240, 300, t)
    draw_person(ctx, WILL, O_WILL, 360, 1580, 450, 'r', t, 'dance' if tg < 37 else 'idle_talk', 'happy', talk=tg > 37, phase=0.2)
    if 31.9 < tg < 46.1:
        draw_person(ctx, JEFF, O_JEFF, 760, 1580, 430, 'l', t, 'clap', 'happy', phase=0.6)
    if tg < 31.9:
        label(ctx, 'SEPTEMBER 1990', 'THE FRESH PRINCE OF BEL-AIR · NBC', tg, 26.1, y=LY)
    elif tg < 39.0:
        label(ctx, 'ALREADY A GRAMMY WINNER', 'FIRST RAP GRAMMY (1989) WITH DJ JAZZY JEFF', tg, 32.0, y=LY)
    elif tg < 44.0:
        label(ctx, 'A RAPPER LEADING A PRIME-TIME SHOW', None, tg, 39.1, y=LY)
    elif tg < 46.1:
        stamp(ctx, '6 SEASONS', tg, 44.1, y=LY + 40, size=90, red=(0,))
    else:
        stamp(ctx, 'HERE\'S THE TWIST', tg, 46.2, y=LY + 40, size=80, red=(-1,))
        draw_person(ctx, FAN, O_FAN, 780, 1580, 420, 'back', t, 'clap', 'happy', phase=0.5)


def s_boyz(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#ffb703'), (1, '#e85d04')])
    for k in range(4):
        rect(ctx, 150 + k * 210, 820, 170, 330, ['#f4a261', '#e9c46a', '#2a9d8f', '#e76f51'][k])
        poly(ctx, [(140 + k * 210, 820), (235 + k * 210, 740), (330 + k * 210, 820)], '#6d4c41')
    line(ctx, 900, 500, 900, 1150, 10, '#6d4c41')                       # palm tree
    for a in range(6):
        line(ctx, 900, 500, 900 + 140 * math.cos(a + 0.1 * math.sin(t)), 500 + 60 * math.sin(a), 14, '#2d6a4f')
    street_y = 1150
    rect(ctx, 0, street_y, W, H - street_y, '#2b2b2b')
    cars_pass(ctx, t, 1260, n=2, L=260, seed=7, kinds=('cadillac', 'sedan'))
    if tg < 65.3:
        film_camera(ctx, 780, 1060, 0.9, t)
        draw_person(ctx, JOHN, O_JOHN, 330, 1580, 450, 'r', t, 'point', 'serious', talk=True, phase=0.2)
        label(ctx, 'LOS ANGELES, 1991', 'JOHN SINGLETON MAKES BOYZ N THE HOOD', tg, 52.7, y=LY)
        if tg > 60.2:
            draw_person(ctx, CUBE, O_CUBE, 620, 1580, 460, 'l', t, 'stand', 'serious', phase=0.5)
    elif tg < 70.4:
        draw_person(ctx, CUBE, O_CUBE, 540, 1580, 480, 'front', t, 'idle_talk', 'serious', talk=True, phase=0.3)
        label(ctx, 'ICE CUBE AS "DOUGHBOY"', 'HIS FIRST MOVIE', tg, 65.4, y=LY)
    elif tg < 78.1:
        trophy(ctx, 780, 1150, 1.0, t)
        draw_person(ctx, JOHN, O_JOHN, 380, 1580, 450, 'r', t, 'cheer_one', 'happy', phase=0.2)
        label(ctx, 'JOHN SINGLETON', 'YOUNGEST BEST DIRECTOR OSCAR NOMINEE EVER', tg, 70.5, y=LY)
    else:
        draw_person(ctx, CUBE, O_CUBE, 540, 1580, 480, 'front', t, 'stand', 'serious', phase=0.3)
        stamp(ctx, 'THEY BRING THE STREETS', tg, 78.2, y=LY + 40, size=66, red=(-1,))


def s_newjack(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#03045e'), (1, '#000')])
    night_city(ctx, t, y=1150, seed=11)
    rect(ctx, 0, 1150, W, H - 1150, '#1b1b1b')
    on = int(t * 4) % 2
    radial_glow(ctx, 200, 700, 300, '#ff1f3d' if on else '#1f6dff', 0.25)
    cars_pass(ctx, t, 1280, n=1, L=300, seed=3, kinds=('police',))
    draw_person(ctx, ICET, O_ICET, 540, 1580, 480, 'front', t, 'stand' if tg < 86 else 'point', 'serious', phase=0.3)
    if tg < 84.0:
        label(ctx, 'THE NEXT WAVE', None, tg, 82.1, y=LY)
    elif tg < 91.4:
        label(ctx, 'ICE-T · NEW JACK CITY (1991)', 'A GANGSTA RAPPER PLAYS A COP', tg, 84.1, y=LY)
    else:
        stamp(ctx, 'NOT THE CRAZY PART...', tg, 91.5, y=LY + 40, size=66, red=(-1,))
        if tg > 93.0:
            chip(ctx, 'HE\'LL WEAR THE BADGE 20+ YEARS', 540, LY + 140, tg, 93.0, bg=GOLD, fg='#111', size=30)


def s_juice(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#2b2d42'), (1, '#0b0b0b')])
    # cinema marquee
    fill_rrect(ctx, 200, 560, 680, 200, 14, '#111')
    for k in range(18):
        fill_ellipse(ctx, 220 + k * 38, 570, 7, 7, GOLD if (int(t * 6) + k) % 2 else '#6c584c')
        fill_ellipse(ctx, 220 + k * 38, 750, 7, 7, GOLD if (int(t * 6) + k + 1) % 2 else '#6c584c')
    title = 'JUICE · 1992' if tg < 105.8 else 'POETIC JUSTICE · 1993'
    text(ctx, title, 540, 660, fit_size(ctx, title, 620, 60), '#fff')
    rect(ctx, 0, 1150, W, H - 1150, '#3d0b12')
    if tg < 105.8:
        draw_person(ctx, PAC, O_PAC, 540, 1580, 470, 'front', t, 'stand', 'serious', phase=0.2)
        if tg < 102.4:
            label(ctx, 'TUPAC SHAKUR', 'FIRST STARRING ROLE: "BISHOP"', tg, 96.9, y=LY)
        else:
            stamp(ctx, 'A ROLE FANS NEVER FORGOT', tg, 102.5, y=LY + 40, size=60, red=(-1,))
    else:
        draw_person(ctx, PAC, O_PAC, 380, 1580, 470, 'r', t, 'idle_talk', 'happy', talk=True, phase=0.2)
        draw_person(ctx, JANET, O_JANET, 700, 1580, 430, 'l', t, 'stand', 'happy', phase=0.6)
        label(ctx, 'NEXT TO JANET JACKSON', 'POETIC JUSTICE (1993)', tg, 105.9, y=LY)
    cars_pass(ctx, t, 1290, n=2, L=240, seed=19)


def s_friday(ctx, t, tg):
    porch(ctx, t)
    dog_walk(ctx, t, 1260, speed=80, scale=0.8)
    draw_person(ctx, CUBE, O_CUBE_FRI, 380, 1560, 450, 'r', t, 'idle_talk' if tg < 127 else 'shrug', 'happy', talk=True, phase=0.2)
    draw_person(ctx, POOH, O_POOH, 720, 1560, 440, 'l', t, 'write' if tg < 120 else 'clap', 'happy', phase=0.6)
    if tg < 118.9:
        label(ctx, '1995 · "FRIDAY"', 'CO-WRITTEN BY ICE CUBE + DJ POOH', tg, 111.7, y=LY)
    elif tg < 123.0:
        big_money(ctx, '$3.5 MILLION', 540, LY + 30, 96, tg, 119.0)
        chip(ctx, 'REMEMBER THAT NUMBER?', 540, LY + 130, tg, 119.0, bg='#111', fg='#fff', size=30)
    elif tg < 127.6:
        big_money(ctx, '$27 MILLION+', 540, LY + 30, 96, tg, 123.1)
    elif tg < 133.5:
        label(ctx, 'ONE DAY. ONE PORCH.', 'A WHOLE FRANCHISE', tg, 127.7, y=LY)
    else:
        stamp(ctx, 'CUBE = THE BOSS', tg, 133.6, y=LY + 40, size=80, red=(-1,))

def s_id4(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#370617'), (1, '#03071e')])
    if tg < 148.5:
        saucer(ctx, 540, 600 + 8 * math.sin(t), 1.1, t)
        night_city(ctx, t, y=1150, seed=5)
        rect(ctx, 0, 1150, W, H - 1150, '#1b1b1b')
        draw_person(ctx, WILL, O_WILL_PILOT, 540, 1580, 470, 'front', t, 'point' if tg > 143.7 else 'stand', 'serious', phase=0.2)
        if tg < 140.3:
            label(ctx, 'NEXT STOP: SPACE', None, tg, 137.0, y=LY)
        elif tg < 143.7:
            label(ctx, '1996 · INDEPENDENCE DAY', 'WILL SMITH SAVES THE PLANET', tg, 140.4, y=LY)
        else:
            big_money(ctx, '$817 MILLION', 540, 960, 110, tg, 143.8)
            chip(ctx, '#1 MOVIE OF THE YEAR', 540, 1060, tg, 146.7, bg=RED, fg='#fff', size=32)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000')])
        rect(ctx, 0, 1150, W, H - 1150, '#343a40')
        particles(ctx, t, n=18, seed=7, c='#90e0ef', a=0.3)
        cars_pass(ctx, t, 1280, n=2, L=300, seed=23, kinds=('sedan',))
        draw_person(ctx, WILL, O_WILL_SUIT, 380, 1580, 480, 'r', t, 'point', 'serious', phase=0.2)
        draw_person(ctx, Person('#f1c27d', 'short', '#3d2b1f', build=1.1), O_(shirt='#ffffff', jacket='#111111', pants='#111111', shoes='#111', tie='#111', tag='PARTNER', collar=True), 720, 1580, 480, 'l', t, 'stand', 'serious', phase=0.6)
        if False: fill_rrect(ctx, 470, 1580 - 480 * 0.86, 140, 30, 10, '#000')       # sunglasses
        if tg < 153.2:
            label(ctx, '1997 · MEN IN BLACK', 'ANOTHER MONSTER HIT', tg, 148.6, y=LY)
        else:
            stamp(ctx, 'ONE OF THE BIGGEST STARS', tg, 153.3, y=LY + 40, size=60, red=(-1,))


def s_guess(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3c096c'), (1, '#10002b')])
    particles(ctx, t, n=24, seed=29, c=GOLD, a=0.5)
    trophy(ctx, 540, 1100, 1.4, t)
    p = 1 + 0.06 * math.sin(t * 5)
    ctx.save(); ctx.translate(540, 700); ctx.scale(p, p)
    text(ctx, '?', 0, 0, 260, GOLD, outline='#000', ow=10, shadow=True)
    ctx.restore()
    rect(ctx, 0, 1150, W, H - 1150, '#240046')
    label(ctx, 'NO RAP SONG HAD EVER WON AN OSCAR', 'GUESS WHO DID IT FIRST', tg, 158.2, y=LY)
    if tg > 164.7:
        n = 3 - int(clamp(tg - 164.8, 0, 2.99))
        fill_ellipse(ctx, 870, 1000, 70, 70, RED)
        text(ctx, str(n), 870, 1000, 80, '#fff')


def s_8mile(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#6c757d'), (1, '#212529')])
    for k in range(5):
        rect(ctx, 150 + k * 170, 700 + (k % 2) * 80, 140, 450, '#495057')
        for r in range(5):
            fill_rrect(ctx, 165 + k * 170, 730 + (k % 2) * 80 + r * 80, 40, 40, 3, '#ffd166' if (r + k) % 3 else '#343a40')
    rect(ctx, 0, 1150, W, H - 1150, '#343a40')
    cars_pass(ctx, t, 1270, n=2, L=260, seed=11)
    if tg < 181.8:
        draw_person(ctx, EM, O_EM, 540, 1580, 460, 'front', t, 'mic', 'serious', talk=True, phase=0.2)
        if tg < 174.5:
            label(ctx, 'MARCH 2003', '8 MILE · LOOSELY BASED ON HIS LIFE', tg, 167.8, y=LY)
        else:
            stamp(ctx, 'FIRST RAP SONG TO WIN', tg, 174.6, y=LY + 40, size=66, red=(-1,))
            chip(ctx, '"LOSE YOURSELF" · BEST ORIGINAL SONG', 540, LY + 140, tg, 175.2, bg=GOLD, fg='#111', size=28)
    else:
        fill_rrect(ctx, 260, 1080, 560, 130, 30, '#6d597a')
        tv_frame(ctx, 380, 560, 320, 220, t)
        trophy(ctx, 540, 760, 0.6, t)
        draw_person(ctx, EM, O_EM, 540, 1560, 420, 'front', t, 'shrug', 'neutral', phase=0.3)
        stamp(ctx, 'HE WASN\'T EVEN THERE', tg, 181.9, y=LY + 30, size=66, red=(-1,))


def s_oscars(ctx, t, tg):
    red_carpet(ctx, t)
    if tg < 191.6:
        draw_person(ctx, LATIFAH, O_LATIFAH, 540, 1560, 460, 'front', t, 'waves', 'happy', phase=0.2)
        label(ctx, 'QUEEN LATIFAH', 'OSCAR NOMINEE FOR "CHICAGO"', tg, 186.0, y=LY)
    else:
        stage_rig(ctx, t, floor=1150)
        draw_person(ctx, JUICYJ, O_JUICYJ, 380, 1400, 420, 'front', t, 'mic', 'happy', talk=True, phase=0.2)
        draw_person(ctx, DJPAUL, O_DJPAUL, 700, 1400, 430, 'front', t, 'mic', 'happy', talk=True, phase=0.6)
        crowd_backs(ctx, t, 17, acts=('clap', 'cheer'))
        if tg < 197.1:
            label(ctx, '2006 · THREE 6 MAFIA', '"IT\'S HARD OUT HERE FOR A PIMP" WINS', tg, 191.7, y=LY)
        else:
            stamp(ctx, 'FIRST HIP HOP ACT LIVE', tg, 197.2, y=LY + 40, size=66, red=(1, 2))
            chip(ctx, 'ON THE OSCARS STAGE', 540, LY + 140, tg, 197.6, bg=GOLD, fg='#111', size=30)


def s_tv(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1b263b'), (1, '#0b0b0b')])
    rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
    tv_frame(ctx, 200, 560, 680, 480, t, inner='#264653')
    if tg < 212.1:
        draw_person(ctx, ICET, police_uniform(tag='FIN TUTUOLA'), 540, 1040, 400, 'front', t, 'point', 'serious', phase=0.2)
        if tg < 204.7:
            label(ctx, 'RAPPERS TAKE OVER TV', None, tg, 201.7, y=LY)
        else:
            label(ctx, 'ICE-T · LAW & ORDER: SVU', '"FIN TUTUOLA" FOR 20+ YEARS', tg, 204.8, y=LY)
    elif tg < 215.3:
        rect(ctx, 200, 860, 680, 180, '#6c757d')
        draw_car(ctx, 540 + 80 * math.sin(t * 2), 980, 300, '#ff006e', 1, t, kind='bmw', speed=199.2)
        draw_person(ctx, LUDA, O_LUDA, 360, 1040, 360, 'r', t, 'point', 'happy', phase=0.3)
        label(ctx, 'LUDACRIS', 'JOINS THE FAST & FURIOUS FAMILY', tg, 212.2, y=LY)
    else:
        trophy(ctx, 540, 1000, 0.8, t)
        draw_person(ctx, COMMON, O_COMMON, 330, 1040, 380, 'r', t, 'cheer_one', 'happy', phase=0.2)
        draw_person(ctx, LEGEND, O_LEGEND, 750, 1040, 370, 'l', t, 'clap', 'happy', phase=0.6)
        label(ctx, 'COMMON + JOHN LEGEND', 'OSCAR FOR "GLORY"', tg, 215.4, y=LY)
    draw_person(ctx, FAN, O_FAN, 540, 1600, 380, 'back', t, 'stand', 'neutral', phase=0.4)


def s_king(ctx, t, tg):
    red_carpet(ctx, t)
    if tg < 228.1:
        trophy(ctx, 760, 1180, 0.8, t)
        draw_person(ctx, WILL, O_WILL_SUIT, 420, 1560, 470, 'r', t, 'cheer_one' if tg > 222 else 'stand', 'happy', phase=0.2)
        if tg < 224.6:
            label(ctx, 'MARCH 2022', 'BEST ACTOR · KING RICHARD', tg, 219.5, y=LY)
        else:
            stamp(ctx, 'FRESH PRINCE -> OSCAR WINNER', tg, 224.7, y=LY + 40, size=58, red=(-2, -1))
    else:
        crowd_backs(ctx, t, 23, acts=('stand', 'stand'))
        if tg < 233.5:
            stamp(ctx, 'THEN... THE SLAP', tg, 228.2, y=LY + 40, size=80, red=(-1,))
            chip(ctx, 'SAME NIGHT · ON STAGE · AT CHRIS ROCK', 540, LY + 140, tg, 228.7, bg='#111', fg='#fff', size=28)
        else:
            label(ctx, 'THE BIGGEST WIN OF HIS CAREER', 'AND THE MOMENT EVERYONE REMEMBERS', tg, 233.6, y=LY)


def s_ending(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#ffb703'), (1, '#9d0208')])
    for k in range(6):
        star(ctx, 160 + k * 150, 1300 + (k % 2) * 90, 60, 26, 5, 0.0, GOLD, 0.9)
    rect(ctx, 0, 1150, W, 40, '#6d4c41')
    if tg < 246.4:
        draw_person(ctx, CUBE, O_CUBE, 300, 1560, 420, 'r', t, 'stand', 'happy', phase=0.1)
        draw_person(ctx, PAC, O_PAC, 540, 1560, 430, 'front', t, 'stand', 'happy', phase=0.4)
        draw_person(ctx, ICET, police_uniform(tag='ICE-T'), 780, 1560, 440, 'l', t, 'clap', 'happy', phase=0.7)
        label(ctx, 'HOW DID THEY DO IT?', 'REAL STORIES · REAL VOICES · REAL FANS', tg, 238.7, y=LY)
    else:
        film_camera(ctx, 820, 1080, 0.7, t)
        draw_person(ctx, CUBE, O_CUBE, 460, 1560, 480, 'front', t, 'point' if tg > 255 else 'stand', 'serious', phase=0.2)
        if tg < 248.9:
            stamp(ctx, 'NOBODY BETTER: ICE CUBE', tg, 246.5, y=LY + 40, size=62, red=(-2, -1))
        elif tg < 255.7:
            label(ctx, 'DOUGHBOY -> FRIDAY -> PRODUCER', '"STRAIGHT OUTTA COMPTON" (2015)', tg, 249.0, y=LY)
        else:
            stamp(ctx, 'A HOLLYWOOD BOSS', tg, 255.8, y=LY + 40, size=86, red=(-1,))

def s_outro(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#111111'), (1, '#0b0b0b')])
    moving_beams(ctx, t, n=3, top=240, bottom=1600, a=0.08)
    particles(ctx, t, n=20, seed=53, c=GOLD, a=0.35)
    clapper(ctx, 540, 1250, 0.9, t, 'GANGSTASHORTS')
    outro_lines(ctx, t, GOLD, RED)


SLIDES = [
    dict(name='01_ice_cube', title="ICE CUBE'S $3.5M", start=0.0, end=25.9, fn=s_hook, trivia=True),
    dict(name='02_fresh_prince', title="THE FRESH PRINCE", start=25.9, end=52.6, fn=s_fresh),
    dict(name='03_boyz_n_the_hood', title="BOYZ N THE HOOD", start=52.6, end=82.0, fn=s_boyz),
    dict(name='04_new_jack_city', title="NEW JACK CITY", start=82.0, end=96.8, fn=s_newjack),
    dict(name='05_juice', title="TUPAC ON SCREEN", start=96.8, end=111.6, fn=s_juice),
    dict(name='06_friday', title="FRIDAY", start=111.6, end=136.9, fn=s_friday),
    dict(name='07_independence_day', title="INDEPENDENCE DAY", start=136.9, end=158.1, fn=s_id4),
    dict(name='08_guess_it', title="GUESS IT", start=158.1, end=167.8, fn=s_guess),
    dict(name='09_8_mile', title="8 MILE", start=167.8, end=185.9, fn=s_8mile),
    dict(name='10_oscar_night', title="OSCAR NIGHT", start=185.9, end=201.6, fn=s_oscars),
    dict(name='11_rappers_on_tv', title="RAPPERS ON TV", start=201.6, end=219.4, fn=s_tv),
    dict(name='12_king_richard', title="KING RICHARD", start=219.4, end=238.6, fn=s_king),
    dict(name='13_the_takeover', title="THE TAKEOVER", start=238.6, end=259.8, fn=s_ending),
    dict(name='14_stay_tuned', title="STAY TUNED", start=259.8, end=263.41, fn=s_outro),
]
