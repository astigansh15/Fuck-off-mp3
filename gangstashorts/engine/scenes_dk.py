"""Scenes for: Drake vs Kendrick Lamar, the full story (long-form, ~5:44)."""
from batch2_common import *
from scenes_nwa import label, stamp, night_city, courtroom_bg, bench
from scenes_firstrap import vinyl45

PREFIX = 'gangstashorts_drake_kendrick'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#f2c14e', red='#e63946', black='#0b0b0b')
RED = '#e63946'
GOLD = '#f2c14e'
BLUE = '#3a86ff'
LY = 470  # label row

# silhouettes / approximate looks only, no real likeness
DRAKE = Person('#a67b5b', 'edgeup', '#0d0907', facial='beard', build=1.15)
KDOT = Person('#5a3424', 'cornrows', '#0d0907', facial='goatee', build=0.92, heritage='black')
COLE = Person('#a67b5b', 'short', '#0d0907', facial='beard', build=1.0)
SEAN = Person('#6b3e26', 'short', '#0d0907', build=0.95, heritage='black')
FUTURE = Person('#4f2c1d', 'locs', '#0d0907', facial='goatee', build=1.0, heritage='black')
METRO = Person('#5a3424', 'short', '#0d0907', facial='beard', build=1.15, heritage='black')
DRE = Person('#4f2c1d', 'short', '#0d0907', facial='goatee', build=1.2, heritage='black')
MUSTARD = Person('#5a3424', 'fade', '#0d0907', facial='beard', build=1.05, heritage='black')
LAWYER = Person('#f1c27d', 'short', '#6b4f2a', build=1.0)
JUDGE_P = Person('#e0ac69', 'long', '#3b2314', female=True, build=0.95)

O_DRAKE = O_(shirt='#111111', jacket='#2b2d42', pants='#111', shoes='#fff', tag='DRAKE', chain='gold', fit='baggy')
O_KDOT = O_(shirt='#f1faee', pants='#3d5a80', shoes='#fff', tag='KENDRICK', fit='baggy', tex={'pants': 'denim'})
O_KDENIM = O_(shirt='#4a6fa5', jacket='#3d5a80', pants='#3d5a80', shoes='#111', tag='KENDRICK', fit='baggy',
              tex={'pants': 'denim', 'jacket': 'denim'})
O_COLE = O_(shirt='#6c757d', pants='#111', shoes='#fff', tag='J. COLE', fit='baggy')
O_SEAN = O_(shirt='#e63946', pants='#111', shoes='#fff', tag='BIG SEAN', fit='baggy')
O_FUTURE = O_(shirt='#111111', pants='#111', shoes='#fff', tag='FUTURE', chain='gold', fit='baggy', acc=('shades',))
O_METRO = O_(shirt='#2b2d42', pants='#111', shoes='#fff', tag='METRO BOOMIN', fit='baggy')
O_DRE = O_(shirt='#111111', pants='#1d1d1d', shoes='#fff', tag='DR. DRE', fit='baggy', acc=('shades',))
O_MUSTARD = O_(shirt='#ffbe0b', pants='#111', shoes='#fff', tag='DJ MUSTARD', fit='baggy')
O_LAWYER = O_(shirt='#f1faee', jacket='#1d3557', pants='#1d3557', shoes='#111', tag='LAWYER', collar=True, sleeves='long')
O_JUDGE = judge_robe('JUDGE')


# ------------------------------------------------------------------ props
def stadium(ctx, t, glow=GOLD):
    vgrad(ctx, 0, 0, W, H, [(0, '#03045e'), (1, '#000000')])
    for k in range(14):
        radial_glow(ctx, 140 + k * 62, 430 + (k % 2) * 40, 38, '#ffffff', 0.25 + 0.2 * math.sin(t * 6 + k))
    moving_beams(ctx, t, n=4, top=380, bottom=1150, a=0.12)
    rect(ctx, 120, 1150, 840, 40, '#1b263b')
    radial_glow(ctx, 540, 1100, 380, glow, 0.25)
    particles(ctx, t, n=22, seed=41, c='#fff', a=0.4, y0=300, y1=1100)


def studio(ctx, t):
    studio_gear(ctx, t)


def album_plain(ctx, x, y, s, title, c1, c2, txt='#fff'):
    """Generic album square (no real cover art, no logos)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    fill_rrect(ctx, -130, -130, 260, 260, 6, '#000', 0.5)
    vgrad(ctx, -125, -125, 250, 250, [(0, c1), (1, c2)])
    text(ctx, title, 0, 90, 30, txt, outline='#000', ow=4)
    ctx.restore()


def snow(ctx, t, n=40, seed=5):
    rng = random.Random(seed)
    for k in range(n):
        x = rng.uniform(150, 930)
        y = 250 + ((rng.uniform(0, 1300) + t * rng.uniform(40, 90)) % 1300)
        fill_ellipse(ctx, x + 8 * math.sin(t + k), y, 5, 5, '#e0fbfc', 0.8)


def podium(ctx, x, y, w, h, n, c):
    fill_rrect(ctx, x - w / 2, y, w, h, 6, c)
    text(ctx, str(n), x, y + h / 2, 70, '#fff', outline='#000', ow=6)


def ring_ropes(ctx, t):
    for k, c in enumerate((RED, '#f1faee', BLUE)):
        y = 1080 + k * 60 + 4 * math.sin(t * 3 + k)
        line(ctx, 140, y, 940, y, 10, c)
    for x in (150, 930):
        rect(ctx, x - 14, 1020, 28, 420, '#adb5bd')


def chart_board(ctx, x, y, t, rows, hi=0):
    fill_rrect(ctx, x - 300, y - 40, 600, 70 * len(rows) + 60, 14, '#0b0b0b', 0.92)
    for k, r in enumerate(rows):
        yy = y + 20 + k * 70
        c = GOLD if k == hi else '#ddd'
        if k == hi:
            fill_rrect(ctx, x - 285, yy - 30, 570, 60, 10, RED, 0.35 + 0.15 * math.sin(t * 6))
        text(ctx, f'#{k + 1}', x - 230, yy, 40, c)
        text(ctx, r, x + 40, yy, 34, c)


def clock48(ctx, x, y, r, t, label_s='48 HOURS'):
    fill_ellipse(ctx, x, y, r, r, '#f1faee')
    fill_ellipse(ctx, x, y, r * 0.9, r * 0.9, '#111')
    for k in range(12):
        a = k * math.pi / 6
        line(ctx, x + math.cos(a) * r * 0.75, y + math.sin(a) * r * 0.75, x + math.cos(a) * r * 0.85,
             y + math.sin(a) * r * 0.85, 5, '#fff')
    a = t * 6
    line(ctx, x, y, x + math.cos(a) * r * 0.7, y + math.sin(a) * r * 0.7, 8, RED)
    line(ctx, x, y, x + math.cos(a / 12) * r * 0.45, y + math.sin(a / 12) * r * 0.45, 10, '#fff')
    text(ctx, label_s, x, y + r + 50, 40, GOLD, outline='#000', ow=6)


def big_phone(ctx, x, y, s, t, title, sub=''):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    fill_rrect(ctx, -110, -200, 220, 400, 26, '#111')
    fill_rrect(ctx, -96, -180, 192, 340, 14, '#1d1d1d')
    vgrad(ctx, -90, -150, 180, 180, [(0, '#5a189a'), (1, '#ff006e')])
    ang = t * 4
    poly(ctx, [(-20, -90), (25, -60), (-20, -30)], '#fff', 0.9)
    text(ctx, title, 0, 70, 26, '#fff')
    if sub:
        text(ctx, sub, 0, 110, 18, GOLD)
    for k in range(3):
        fill_ellipse(ctx, -50 + k * 50, 160 - 10 * abs(math.sin(ang + k)), 10, 10, RED)
    ctx.restore()


def mansion_map(ctx, x, y, w, h, t, tg, appear):
    fill_rrect(ctx, x - w / 2, y - h / 2, w, h, 12, '#1b4332')
    rng = random.Random(7)
    for k in range(12):
        rect(ctx, x - w / 2 + rng.uniform(0, w - 80), y - h / 2 + rng.uniform(0, h - 60), rng.uniform(40, 90),
             rng.uniform(30, 60), '#2d6a4f')
    line(ctx, x - w / 2, y + 40, x + w / 2, y - 20, 18, '#6c757d')
    fill_rrect(ctx, x - 120, y - 90, 240, 150, 6, '#adb5bd')
    fill_rrect(ctx, x - 70, y - 50, 140, 70, 4, '#48cae4')
    n = int(clamp((tg - appear) / 3.0) * 14)
    rng = random.Random(11)
    for k in range(n):
        px, py = x + rng.uniform(-w * 0.4, w * 0.4), y + rng.uniform(-h * 0.35, h * 0.35)
        line(ctx, px, py, px, py - 34, 4, '#ddd')
        fill_ellipse(ctx, px, py - 40, 12, 12, RED)


def gramophone(ctx, x, y, s, t, k=0):
    """Gold award trophy cup (generic, no real award design)."""
    ctx.save(); ctx.translate(x, y + 6 * math.sin(t * 3 + k)); ctx.scale(s, s)
    radial_glow(ctx, 0, -60, 100, GOLD, 0.35)
    fill_rrect(ctx, -50, 40, 100, 26, 4, '#5c3a12')
    fill_rrect(ctx, -32, 14, 64, 28, 4, '#b8860b')
    rect(ctx, -9, -30, 18, 46, '#d4af37')
    ctx.new_path(); ctx.move_to(-60, -130); ctx.line_to(60, -130); ctx.curve_to(60, -60, 30, -30, 0, -30)
    ctx.curve_to(-30, -30, -60, -60, -60, -130); ctx.close_path(); col(ctx, '#f2c14e'); ctx.fill()
    for sgn in (-1, 1):
        ctx.new_path(); ctx.arc(sgn * 62, -100, 24, 0, 2 * math.pi); ctx.set_line_width(9); col(ctx, '#d4af37'); ctx.stroke()
    rect(ctx, -40, -122, 14, 70, '#fff3c4', 0.5)
    sparkle(ctx, 40, -120, 14, '#fff', 0.5 + 0.5 * math.sin(t * 5 + k))
    ctx.restore()


def scoreboard(ctx, t, tg, rows, appear):
    fill_rrect(ctx, 160, 560, 760, 520, 18, '#0b0b0b', 0.92)
    for k, (what, who) in enumerate(rows):
        if tg < appear[k]:
            continue
        p = ease_out_back(clamp((tg - appear[k]) / 0.35))
        y = 640 + k * 110
        ctx.save(); ctx.translate(540, y); ctx.scale(p, p)
        text(ctx, what, -150, 0, 40, '#fff')
        text(ctx, who, 210, 0, 44, GOLD if who.startswith('K') else BLUE, outline='#000', ow=5)
        ctx.restore()


def letter(ctx, x, y, w, h, tg, appear):
    fill_rrect(ctx, x - w / 2 + 8, y - h / 2 + 10, w, h, 6, '#000000', 0.35)
    fill_rrect(ctx, x - w / 2, y - h / 2, w, h, 6, '#fdfaf2')
    text(ctx, 'DEAR ...', x - w / 2 + 90, y - h / 2 + 50, 30, '#1d3557', family='Permanent Marker')
    for i in range(8):
        p = clamp((tg - appear - i * 0.6) / 0.5)
        ly = y - h / 2 + 110 + i * 38
        ww = (w - 80) * (0.55 + 0.45 * ((i * 37) % 10) / 10) * p
        line(ctx, x - w / 2 + 40, ly, x - w / 2 + 40 + ww, ly, 5, '#1d3557', 0.8)


def denim_dust(ctx, t):
    particles(ctx, t, n=18, seed=77, c='#a8dadc', a=0.4)


# ------------------------------------------------------------------ scenes
def s_hook(ctx, t, tg):
    stadium(ctx, t)
    draw_person(ctx, KDOT, O_KDOT, 540, 1150, 420, 'front', t, 'mic', 'happy', talk=tg > 10.9, phase=0.2)
    crowd_backs(ctx, t, 31, acts=('hands_up', 'cheer'))
    if tg < 7.2:
        label(ctx, 'NEW ORLEANS', 'FEBRUARY 2025 · THE SUPER BOWL', tg, 0.2, y=620, until=4.0)
        if tg > 4.1:
            label(ctx, '100+ MILLION', 'WATCHING', tg, 4.1, y=620)
    elif tg < 14.6:
        if tg < 10.9:
            stamp(ctx, 'HE SMILES', tg, 7.2, y=620, size=84, red=(-1,))
        else:
            label(ctx, 'ONE SONG', 'THE WHOLE STADIUM SINGS ALONG', tg, 10.9, y=620)
    elif tg < 18.5:
        stamp(ctx, 'A DISS TRACK', tg, 14.6, y=620, size=84, red=(-1,), until=16.4)
        if tg > 16.4:
            stamp(ctx, 'AIMED AT DRAKE', tg, 16.4, y=620, size=84, red=(-1,))
    elif tg < 22.6:
        label(ctx, 'TWO FRIENDS', 'THE BIGGEST RAP WAR OF A GENERATION', tg, 18.5, y=620)
    else:
        for k in range(3):
            xx = 420 + k * 120 - ((tg * 220) % 120)
            poly(ctx, [(xx, 760), (xx + 60, 720), (xx + 60, 800)], GOLD, 0.9)
        stamp(ctx, 'BACK TO 2011', tg, 22.6, y=620, size=96, red=(-1,))


def s_takecare(ctx, t, tg):
    studio(ctx, t)
    if tg < 35.9:
        draw_person(ctx, DRAKE, O_DRAKE, 540, 1560, 560, 'front', t, 'cheer_one', 'happy', phase=0.2)
        label(ctx, '2011', 'DRAKE = THE HOTTEST NEW STAR IN RAP', tg, 27.0, y=LY, until=31.4)
        if tg > 31.5:
            album_plain(ctx, 820, 760, 0.9, 'TAKE CARE', '#3d2b1f', '#b08d57')
            label(ctx, 'A SONG ON HIS ALBUM', 'FOR A YOUNG RAPPER FROM COMPTON', tg, 31.5, y=LY)
    elif tg < 50.2:
        draw_person(ctx, KDOT, O_KDOT, 380, 1560, 500, 'r', t, 'mic', 'serious', talk=True, phase=0.2)
        draw_person(ctx, DRAKE, O_DRAKE, 780, 1560, 540, 'l', t, 'clap', 'happy', phase=0.5)
        if tg < 43.9:
            label(ctx, '"BURIED ALIVE INTERLUDE"', 'KENDRICK RAPS ALONE · ABOUT FAME', tg, 35.9, y=LY)
        else:
            label(ctx, '"A REAL GOOD DUDE"', 'KENDRICK OPENED SHOWS ON DRAKE\'S TOUR', tg, 44.0, y=LY)
    else:
        draw_person(ctx, KDOT, O_KDOT, 540, 1560, 520, 'front', t, 'stand', 'serious', phase=0.2)
        radial_glow(ctx, 540, 900, 300, RED, 0.25 + 0.15 * math.sin(t * 5))
        stamp(ctx, 'A WARNING', tg, 50.2, y=LY, size=90, red=(-1,), until=52.0)
        if tg > 52.0:
            stamp(ctx, 'NOBODY HEARD IT', tg, 52.0, y=LY, size=80, red=(-1,))


def s_control(ctx, t, tg):
    if tg < 72.4:
        studio(ctx, t)
        if tg < 59.6:
            draw_person(ctx, SEAN, O_SEAN, 540, 1560, 520, 'front', t, 'mic', 'happy', talk=True, phase=0.2)
            label(ctx, 'AUGUST 2013', 'BIG SEAN DROPS "CONTROL"', tg, 54.5, y=LY)
        else:
            draw_person(ctx, KDOT, O_KDOT, 540, 1560, 540, 'front', t, 'point', 'angry', talk=True, phase=0.2)
            if tg < 66.4:
                label(ctx, 'KENDRICK CALLS THEM OUT', 'BY NAME · DRAKE IS ON THE LIST', tg, 59.6, y=LY)
            elif tg < 70.6:
                label(ctx, '"GOT LOVE FOR YOU ALL"', 'BUT HE WANTS TO WIN', tg, 66.4, y=LY)
            else:
                for k in range(10):
                    big_phone(ctx, 200 + (k % 5) * 170, 760 + (k // 5) * 180 - 20 * abs(math.sin(t * 5 + k)), 0.35, t, '')
                stamp(ctx, 'THE INTERNET EXPLODES', tg, 70.6, y=LY, size=64, red=(-1,))
    elif tg < 82.5:
        studio(ctx, t)
        draw_person(ctx, DRAKE, O_DRAKE, 540, 1560, 560, 'front', t, 'shrug', 'happy', talk=True, phase=0.2)
        if tg < 78.1:
            label(ctx, 'DRAKE SHRUGS IT OFF', '"AN AMBITIOUS THOUGHT"', tg, 73.3, y=LY)
        else:
            label(ctx, 'HIS WORDS', 'NO WAY HE\'S BEATING ME', tg, 78.1, y=LY)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#caf0f8'), (1, '#0077b6')])
        snow(ctx, t)
        rect(ctx, 535, 600, 10, 1000, '#fff', 0.8)
        draw_person(ctx, DRAKE, O_DRAKE, 300, 1560, 480, 'r', t, 'stand', 'serious', phase=0.2, gaze=(1.2, 0))
        draw_person(ctx, KDOT, O_KDOT, 780, 1560, 460, 'l', t, 'stand', 'serious', phase=0.5, gaze=(-1.2, 0))
        if tg < 85.6:
            stamp(ctx, 'A COLD WAR', tg, 82.5, y=LY, size=96, red=(-1,))
        else:
            label(ctx, '10 YEARS OF SNEAK DISSES', 'BOTH SAID: NO BEEF', tg, 85.6, y=LY)


def s_bigthree(ctx, t, tg):
    stadium(ctx, t, glow=BLUE)
    podium(ctx, 540, 1250, 220, 260, 1, GOLD)
    podium(ctx, 300, 1320, 220, 190, 2, '#adb5bd')
    podium(ctx, 780, 1370, 220, 140, 3, '#cd7f32')
    draw_person(ctx, DRAKE, O_DRAKE, 540, 1250, 400, 'front', t, 'cheer_one', 'happy', phase=0.2)
    draw_person(ctx, COLE, O_COLE, 300, 1320, 380, 'front', t, 'mic', 'happy', talk=tg < 99.5, phase=0.4)
    if tg < 100.3:
        draw_person(ctx, KDOT, O_KDOT, 780, 1370, 360, 'front', t, 'stand', 'neutral', phase=0.6)
        if tg < 96.3:
            label(ctx, 'OCTOBER 2023', 'DRAKE + J. COLE: "FIRST PERSON SHOOTER"', tg, 90.3, y=LY)
        else:
            label(ctx, '"THE BIG THREE"', 'COLE · DRAKE · KENDRICK', tg, 96.3, y=LY)
    else:
        draw_person(ctx, KDOT, O_KDOT, 780, 1370, 360, 'l', t, 'stand', 'serious', phase=0.6, alpha=0.6)
        stamp(ctx, 'KENDRICK WAITS', tg, 100.3, y=LY, size=84, red=(-1,))


def s_likethat(ctx, t, tg):
    if tg < 120.5:
        studio(ctx, t)
        if tg < 110.2:
            draw_person(ctx, FUTURE, O_FUTURE, 360, 1560, 500, 'r', t, 'mic', 'serious', talk=True, phase=0.2)
            draw_person(ctx, METRO, O_METRO, 740, 1560, 520, 'l', t, 'desk', 'serious', phase=0.5)
            label(ctx, 'MARCH 22, 2024', 'FUTURE + METRO BOOMIN · NEW ALBUM', tg, 102.9, y=LY)
        else:
            draw_person(ctx, KDOT, O_KDOT, 540, 1560, 560, 'front', t, 'mic', 'angry', talk=True, phase=0.2)
            if tg < 114.9:
                label(ctx, '"LIKE THAT"', 'KENDRICK SHOWS UP · NO WARNING', tg, 110.2, y=LY)
            elif tg < 118.3:
                stamp(ctx, 'IT\'S JUST BIG ME', tg, 114.9, y=LY, size=80, red=(-2, -1))
            else:
                chart_board(ctx, 540, 640, t, ['LIKE THAT', '· · ·', '· · ·'], hi=0)
    elif tg < 131.5:
        stage_rig(ctx, t)
        crowd_backs(ctx, t, 55, acts=('clap', 'stand'))
        if tg < 124.0:
            draw_person(ctx, COLE, O_COLE, 540, 1150, 420, 'front', t, 'mic', 'angry', talk=True, phase=0.2)
            label(ctx, 'J. COLE FIRES BACK', '"7 MINUTE DRILL"', tg, 120.5, y=LY)
        else:
            draw_person(ctx, COLE, O_COLE, 540, 1150, 420, 'front', t, 'mic', 'sad', talk=True, phase=0.2)
            label(ctx, '2 DAYS LATER · HIS OWN FESTIVAL', 'HE APOLOGIZES + PULLS THE SONG', tg, 124.0, y=LY)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000000')])
        moving_beams(ctx, t, n=3, top=240, bottom=1500, a=0.1)
        ring_ropes(ctx, t)
        draw_person(ctx, DRAKE, O_DRAKE, 330, 1560, 500, 'r', t, 'guard', 'angry', phase=0.2)
        draw_person(ctx, KDOT, O_KDOT, 750, 1560, 470, 'l', t, 'guard', 'angry', phase=0.6)
        stamp(ctx, 'TWO MEN LEFT', tg, 131.5, y=LY, size=90, red=(-1,))


def s_pushups(ctx, t, tg):
    studio(ctx, t)
    if tg < 142.4:
        draw_person(ctx, DRAKE, O_DRAKE, 540, 1560, 540, 'front', t, 'point', 'happy', talk=True, phase=0.2)
        draw_person(ctx, KDOT, O_KDOT, 860, 1560, 360, 'l', t, 'stand', 'neutral', phase=0.5)
        line(ctx, 960, 1560, 960, 1180, 4, GOLD)
        line(ctx, 940, 1180, 980, 1180, 4, GOLD)
        label(ctx, 'APRIL 2024 · "PUSH UPS"', 'JOKES ABOUT HEIGHT + POP SONGS', tg, 134.8, y=LY)
    elif tg < 153.0:
        draw_person(ctx, DRAKE, O_DRAKE, 300, 1560, 500, 'r', t, 'phone', 'happy', phase=0.2)
        for k, nm in enumerate(('A.I. VOICE', 'A.I. VOICE')):
            x = 640 + k * 220
            draw_person(ctx, Person('#9d4edd', 'short', '#3c096c'), O_(shirt='#7b2cbf', pants='#3c096c', shoes='#fff', tag=nm),
                        x, 1560 - 10 * math.sin(t * 3 + k), 430, 'front', t, 'mic', 'neutral', talk=True, phase=k, alpha=0.55)
        for k in range(8):
            rect(ctx, 560 + (k * 47) % 420, 700 + (k * 131 + int(t * 120)) % 700, 30, 4, '#c77dff', 0.6)
        if tg < 148.6:
            label(ctx, '"TAYLOR MADE FREESTYLE"', 'A.I. VOICES · LIKE SNOOP + TUPAC', tg, 142.4, y=LY)
        else:
            label(ctx, 'TUPAC\'S VOICE', 'AGAINST A WEST COAST RAPPER', tg, 148.6, y=LY)
    else:
        courtroom_bg(ctx, t)
        fill_rrect(ctx, 600, 700, 300, 380, 8, '#f8f9fa')
        for k in range(6):
            rect(ctx, 630, 760 + k * 45, 240 - (k % 3) * 40, 10, '#adb5bd')
        text(ctx, 'LEGAL', 750, 1030, 34, RED)
        draw_person(ctx, DRAKE, O_DRAKE, 330, 1560, 500, 'r', t, 'shrug', 'worried', phase=0.2)
        if tg < 158.0:
            label(ctx, 'TUPAC\'S ESTATE THREATENS TO SUE', 'TAKEN DOWN A WEEK LATER', tg, 153.0, y=LY)
        else:
            stamp(ctx, 'KENDRICK: SILENT', tg, 158.0, y=LY, size=78, red=(-1,))


def s_euphoria(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3c096c'), (1, '#10002b')])
    particles(ctx, t, n=30, seed=61, c='#e0aaff', a=0.5)
    moving_beams(ctx, t, n=4, top=240, bottom=1500, colors=('#c77dff', '#ff006e', '#3a86ff', '#ffbe0b'), a=0.1)
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    draw_person(ctx, KDOT, O_KDOT, 540, 1560, 580, 'front', t, 'mic', 'angry', talk=True, phase=0.2)
    if tg < 166.2:
        label(ctx, 'APRIL 30 · "EUPHORIA"', 'OVER SIX MINUTES LONG', tg, 161.2, y=LY)
    elif tg < 171.6:
        label(ctx, 'HE GOES AFTER', 'THE RAPPING · THE PARENTING · THE A.I. VERSE', tg, 166.2, y=LY)
    else:
        for k in range(6):
            big_phone(ctx, 170 + k * 148, 700 + 20 * math.sin(t * 4 + k), 0.3, t, '')
        stamp(ctx, 'THE WORLD IS WATCHING', tg, 171.6, y=LY, size=56, red=(-1,))


def s_may3(ctx, t, tg):
    if tg < 186.8:
        vgrad(ctx, 0, 0, W, H, [(0, '#0b132b'), (1, '#000000')])
        night_city(ctx, t, 1150, seed=4)
        rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
        if tg < 179.9:
            clock48(ctx, 540, 820, 170, t)
            label(ctx, 'MAY 3RD', 'THE WILDEST 48 HOURS IN RAP', tg, 174.1, y=LY)
        else:
            big_phone(ctx, 760, 860, 1.1, t, '6:16 IN L.A.', 'POSTED ONLINE')
            draw_person(ctx, KDOT, O_KDOT, 320, 1560, 500, 'r', t, 'phone', 'serious', phase=0.2)
            label(ctx, '"6:16 IN L.A."', 'YOUR OWN CAMP IS TALKING TO ME', tg, 179.9, y=LY)
    elif tg < 193.8:
        studio(ctx, t)
        draw_person(ctx, DRAKE, O_DRAKE, 540, 1560, 560, 'front', t, 'mic', 'angry', talk=True, phase=0.2)
        label(ctx, 'THAT NIGHT · "FAMILY MATTERS"', 'SERIOUS CLAIMS · KENDRICK\'S SIDE DENIED THEM', tg, 186.8, y=LY)
    elif tg < 206.1:
        vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000000')])
        rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
        letter(ctx, 760, 830, 320, 440, tg, 194.5)
        draw_person(ctx, KDOT, O_KDOT, 330, 1560, 520, 'r', t, 'write', 'serious', phase=0.2)
        if tg < 196.6:
            stamp(ctx, '20 MINUTES LATER', tg, 193.8, y=LY, size=76, red=(-1,))
        elif tg < 201.1:
            label(ctx, '"MEET THE GRAHAMS"', 'A LETTER TO DRAKE\'S FAMILY', tg, 196.6, y=LY)
        else:
            label(ctx, 'EVEN MORE SERIOUS ALLEGATIONS', 'DRAKE DENIED EVERY ONE', tg, 201.1, y=LY)
    else:
        studio(ctx, t)
        turntables(ctx, 540, 1180, t)
        draw_person(ctx, MUSTARD, O_MUSTARD, 540, 1560, 520, 'front', t, 'dance', 'happy', phase=0.2)
        lowrider_hop(ctx, 220, 1800, 260, '#7b2cbf', t, facing=1, period=1.2)
        if tg < 209.8:
            label(ctx, 'THE NEXT NIGHT', 'ONE MORE SONG', tg, 206.1, y=LY)
        elif tg < 213.3:
            label(ctx, 'PRODUCED BY DJ MUSTARD', 'A WEST COAST PARTY BEAT', tg, 209.8, y=LY)
        else:
            stamp(ctx, 'NOT LIKE US', tg, 213.3, y=LY, size=100, red=(-2, -1))


def s_notlikeus(ctx, t, tg):
    if tg < 226.0:
        vgrad(ctx, 0, 0, W, H, [(0, '#081c15'), (1, '#000000')])
        if tg < 219.8:
            mansion_map(ctx, 540, 860, 760, 600, t, tg, 215.5)
            label(ctx, 'THE COVER', 'A SATELLITE PHOTO + PINS', tg, 215.4, y=LY)
        else:
            chart_board(ctx, 540, 700, t, ['NOT LIKE US', '· · ·', '· · ·', '· · ·'], hi=0)
            draw_person(ctx, KDOT, O_KDOT, 540, 1560, 420, 'front', t, 'victory', 'happy', phase=0.2)
            label(ctx, 'DEBUTS AT #1', 'BREAKS RECORDS DRAKE USED TO HOLD', tg, 219.8, y=LY)
    elif tg < 233.2:
        studio(ctx, t)
        draw_person(ctx, DRAKE, O_DRAKE, 540, 1560, 560, 'front', t, 'mic', 'worried', talk=tg < 229.5, phase=0.2)
        for k in range(12):
            fill_ellipse(ctx, 180 + (k * 71) % 720, 700 + ((k * 97 + int(t * 90)) % 500), 14, 14, RED, 0.7)
        if tg < 230.1:
            label(ctx, '"THE HEART PART 6"', 'DRAKE DENIES IT ALL', tg, 226.0, y=LY)
        else:
            stamp(ctx, 'FANS PICKED A SIDE', tg, 230.1, y=LY, size=66, red=(-2, -1))
    else:
        studio(ctx, t)
        turntables(ctx, 540, 1180, t)
        draw_person(ctx, METRO, O_METRO, 540, 1560, 540, 'front', t, 'dance', 'happy', phase=0.2)
        for k in range(5):
            x = 200 + k * 170
            text(ctx, '$', x, 700 + 40 * math.sin(t * 3 + k), 70, '#06d6a0', outline='#000', ow=6)
        label(ctx, 'METRO BOOMIN: "BBL DRIZZY"', '$10,000 FOR THE BEST VERSE', tg, 233.2, y=LY)


def s_popout(ctx, t, tg):
    stage_rig(ctx, t)
    vgrad(ctx, 0, 0, W, 240, [(0, '#000', 0.0), (1, '#000', 0.0)])
    if tg < 248.2:
        draw_person(ctx, KDOT, O_KDOT, 540, 1150, 440, 'front', t, 'mic', 'happy', talk=True, phase=0.2)
        if tg < 244.9:
            label(ctx, 'JUNETEENTH 2024', 'THE FORUM · INGLEWOOD', tg, 241.1, y=LY)
        else:
            label(ctx, '"THE POP OUT"', 'A ONE-NIGHT CONCERT', tg, 244.9, y=LY)
    else:
        draw_person(ctx, DRE, O_DRE, 330, 1150, 420, 'front', t, 'clap', 'happy', phase=0.4)
        draw_person(ctx, KDOT, O_KDOT, 720, 1150, 420, 'front', t, 'dance', 'happy', phase=0.2)
        if tg < 252.1:
            label(ctx, 'DR. DRE COMES OUT', 'THEN: "NOT LIKE US"', tg, 248.2, y=LY)
        else:
            stamp(ctx, '5 TIMES IN A ROW', tg, 252.1, y=LY, size=68, red=(-1,))
    crowd_backs(ctx, t, 63, acts=('dance', 'hands_up', 'cheer'))
    lowrider_lane(ctx, t, 1805, n=2, L=280, seed=9)


def s_court(ctx, t, tg):
    courtroom_bg(ctx, t)
    if tg < 260.9:
        draw_person(ctx, DRAKE, O_DRAKE, 540, 1560, 540, 'front', t, 'walk', 'serious', phase=0.2)
        stamp(ctx, 'TO THE COURTROOM', tg, 257.0, y=640, size=74, red=(-1,))
    else:
        fill_rrect(ctx, 610, 640, 300, 420, 8, '#f8f9fa')
        for k in range(7):
            rect(ctx, 640, 700 + k * 45, 240 - (k % 3) * 40, 10, '#adb5bd')
        text(ctx, 'PETITION', 760, 1010, 36, RED)
        draw_person(ctx, LAWYER, O_LAWYER, 760, 1560, 500, 'l', t, 'idle_talk', 'serious', talk=True, phase=0.5)
        draw_person(ctx, DRAKE, O_DRAKE, 330, 1560, 520, 'r', t, 'point', 'angry', talk=tg < 268.4, phase=0.2)
        if tg < 268.4:
            label(ctx, 'NOVEMBER 2024', 'DRAKE VS HIS OWN LABEL, UNIVERSAL', tg, 261.0, y=640)
        elif tg < 273.8:
            label(ctx, 'CLAIM: ILLEGAL TACTICS', 'UNIVERSAL DENIES IT', tg, 268.4, y=640)
        else:
            label(ctx, 'JANUARY 2025', 'A DEFAMATION LAWSUIT', tg, 273.8, y=640)


def s_grammys(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3d2b1f'), (1, '#0b0b0b')])
    spots(ctx, [300, 540, 780], 1150, 260, t)
    rect(ctx, 0, 1150, W, H - 1150, '#7a1f2b')
    if tg < 286.7:
        for k in range(5):
            if tg > 280.3 + k * 0.9:
                gramophone(ctx, 220 + k * 160, 860, 0.9, t, k)
        draw_person(ctx, KDOT, O_KDENIM, 540, 1560, 500, 'front', t, 'victory', 'happy', phase=0.2)
        if tg < 280.3:
            label(ctx, 'FEBRUARY 2, 2025', 'THE GRAMMYS', tg, 276.6, y=LY)
        else:
            label(ctx, '5 FOR 5', 'RECORD + SONG OF THE YEAR', tg, 280.3, y=LY)
    else:
        denim_dust(ctx, t)
        draw_person(ctx, KDOT, O_KDENIM, 540, 1560, 600, 'front', t, 'walk', 'happy', phase=0.2)
        label(ctx, 'ALL DENIM', 'FANS: A "CANADIAN TUXEDO"', tg, 286.7, y=LY)


def s_superbowl(ctx, t, tg):
    stadium(ctx, t, glow=RED)
    draw_person(ctx, KDOT, O_KDOT, 540, 1150, 440, 'front', t, 'mic', 'happy', talk=True, phase=0.2)
    crowd_backs(ctx, t, 71, acts=('hands_up', 'cheer'))
    if tg < 293.5:
        label(ctx, 'ONE WEEK LATER', 'THE SUPER BOWL', tg, 291.0, y=LY)
    elif tg < 299.6:
        label(ctx, '"YOU KNOW THEY LOVE TO SUE"', 'KENDRICK, ON STAGE', tg, 293.5, y=LY)
    else:
        stamp(ctx, 'HE PLAYS IT ANYWAY', tg, 299.6, y=LY, size=60, red=(-1,))


def s_verdict(ctx, t, tg):
    if tg < 309.9:
        courtroom_bg(ctx, t)
        draw_person(ctx, JUDGE_P, O_JUDGE, 540, 1420, 560, 'front', t, 'gavel' if tg < 305 else 'stand', 'serious', phase=0.2)
        bench(ctx, 540, 1180, 620)
        if tg < 306.3:
            label(ctx, 'OCTOBER 2025', 'A JUDGE THROWS OUT THE LAWSUIT', tg, 301.9, y=640)
        else:
            stamp(ctx, 'OPINION, NOT FACT', tg, 306.3, y=640, size=72, red=(-1,))
    else:
        studio(ctx, t)
        draw_person(ctx, DRAKE, O_DRAKE, 360, 1560, 520, 'r', t, 'mic', 'serious', talk=True, phase=0.2)
        album_plain(ctx, 780, 780, 0.9, 'ICEMAN', '#caf0f8', '#0077b6', '#03045e')
        if tg < 311.1:
            label(ctx, 'DRAKE APPEALS', '', tg, 309.9, y=LY)
        else:
            label(ctx, '2026 · "ICEMAN"', 'HE\'S STILL TALKING ABOUT IT', tg, 311.1, y=LY)


def s_whowon(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000000')])
    moving_beams(ctx, t, n=3, top=240, bottom=1500, a=0.08)
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    if tg < 319.1:
        draw_person(ctx, DRAKE, O_DRAKE, 300, 1560, 480, 'r', t, 'shrug', 'neutral', phase=0.2)
        draw_person(ctx, KDOT, O_KDOT, 780, 1560, 460, 'l', t, 'shrug', 'neutral', phase=0.5)
        stamp(ctx, 'WHO REALLY WON?', tg, 317.0, y=LY, size=66, red=(-1,))
    else:
        scoreboard(ctx, t, tg, [('THE CHARTS', 'KENDRICK'), ('THE GRAMMYS', 'KENDRICK'), ('SUPER BOWL', 'KENDRICK'),
                                ('STREAMS', 'DRAKE')], [319.2, 320.8, 322.4, 324.4])
        draw_person(ctx, KDOT, O_KDOT, 300, 1560, 360, 'front', t, 'cheer_one' if tg < 324.4 else 'stand', 'happy', phase=0.2)
        draw_person(ctx, DRAKE, O_DRAKE, 780, 1560, 380, 'front', t, 'cheer_one' if tg >= 324.4 else 'stand',
                    'happy' if tg >= 324.4 else 'neutral', phase=0.5)


def s_callback(ctx, t, tg):
    studio(ctx, t)
    if tg < 334.5:
        album_plain(ctx, 800, 740, 0.8, 'TAKE CARE', '#3d2b1f', '#b08d57')
        draw_person(ctx, KDOT, O_KDOT, 420, 1560, 480, 'r', t, 'mic', 'serious', talk=True, phase=0.2, alpha=0.85)
        for k in range(0, H, 9):
            rect(ctx, 0, k, W, 2, '#000', 0.08)
        label(ctx, 'REMEMBER 2011?', 'RAPPING ABOUT FAME LIKE A TRAP', tg, 328.4, y=LY)
    else:
        stadium(ctx, t)
        draw_person(ctx, KDOT, O_KDOT, 540, 1150, 460, 'front', t, 'victory', 'happy', phase=0.2)
        crowd_backs(ctx, t, 83, acts=('hands_up', 'cheer'))
        stamp(ctx, '13 YEARS LATER', tg, 334.6, y=LY, size=80, red=(-1,), until=337.4)
        if tg > 337.4:
            label(ctx, 'HE BEAT THE BIGGEST STAR', 'IN THE GAME', tg, 337.4, y=LY)


def s_outro(ctx, t, tg):
    stage_rig(ctx, t)
    outro_lines(ctx, t, GOLD, RED)
    lowrider_hop(ctx, 540, 1600, 320, '#111111', t, facing=1, period=1.4)


SLIDES = [
    dict(name='01_super_bowl', title='THE SUPER BOWL', start=0.0, end=26.8, fn=s_hook, trivia=True),
    dict(name='02_take_care', title='2011', start=26.8, end=54.2, fn=s_takecare),
    dict(name='03_control', title='CONTROL', start=54.2, end=90.0, fn=s_control),
    dict(name='04_big_three', title='THE BIG THREE', start=90.0, end=102.5, fn=s_bigthree),
    dict(name='05_like_that', title='LIKE THAT', start=102.5, end=134.4, fn=s_likethat),
    dict(name='06_push_ups', title='PUSH UPS', start=134.4, end=161.0, fn=s_pushups),
    dict(name='07_euphoria', title='EUPHORIA', start=161.0, end=173.9, fn=s_euphoria),
    dict(name='08_may_3rd', title='MAY 3RD', start=173.9, end=215.1, fn=s_may3),
    dict(name='09_not_like_us', title='NOT LIKE US', start=215.1, end=240.9, fn=s_notlikeus),
    dict(name='10_the_pop_out', title='THE POP OUT', start=240.9, end=256.6, fn=s_popout),
    dict(name='11_courtroom', title='THE COURTROOM', start=256.6, end=276.3, fn=s_court),
    dict(name='12_grammys', title='THE GRAMMYS', start=276.3, end=290.7, fn=s_grammys),
    dict(name='13_halftime', title='HALFTIME', start=290.7, end=301.6, fn=s_superbowl),
    dict(name='14_the_verdict', title='THE VERDICT', start=301.6, end=317.0, fn=s_verdict),
    dict(name='15_who_won', title='WHO WON?', start=317.0, end=328.2, fn=s_whowon),
    dict(name='16_full_circle', title='FULL CIRCLE', start=328.2, end=340.2, fn=s_callback),
    dict(name='17_stay_tuned', title='STAY TUNED', start=340.2, end=343.63, fn=s_outro),
]
