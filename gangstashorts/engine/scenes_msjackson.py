"""Scenes for: The true story behind OutKast's 'Ms. Jackson' (long-form A, ~2:09)."""
from batch2_common import *
from scenes_nwa import label, stamp
from scenes_eminem import chip

PREFIX = 'gangstashorts_ms_jackson'
LOOP_BORDER = 'flush'
STYLE_25D = True
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#ffcc00', red='#e63946', black='#0b0b0b')
RED = '#e63946'
GOLD = '#ffcc00'
LY = 470

# approximate looks only, no real likeness, no logos
ANDRE = Person('#6b3e26', 'long', '#f1e3b0', build=0.95)           # era: bright blond wig, colorful outfits
BADU = Person('#5a3424', 'bun', '#0d0907', female=True, earrings='#ffcc00', build=0.95)
BIGBOI = Person('#6b3e26', 'cornrows', '#0d0907', facial='goatee', build=1.05)
GRANDMA = Person('#6b3e26', 'gray_short', '#c9c9c9', female=True, glasses=True, build=1.05, age=1)
KID = Person('#6b3e26', 'short', '#0d0907', build=0.7)

O_ANDRE = O_(shirt='#ffbe0b', jacket='#7b2cbf', pants='#e63946', shoes='#fff', tag='ANDRÉ 3000', tex={'jacket': 'satin'})
O_BADU = O_(shirt='#2a9d8f', dress='#9c6644', pants='#9c6644', shoes='#111', tag='ERYKAH BADU', chain='gold', hat=('headwrap', '#e9c46a'))
O_BIGBOI = O_(shirt='#111111', pants='#1d3557', shoes='#fff', tag='BIG BOI', fit='baggy', chain='gold')
O_GRANDMA = O_(shirt='#f1faee', jacket='#a8dadc', pants='#6c757d', shoes='#111', tag='GRANDMA', collar=True)
O_KID = O_(shirt='#3a86ff', pants='#1d3557', shoes='#fff', tag='SEVEN', fit='baggy')


# ------------------------------------------------------------------ helpers
def big_text(ctx, s, x, y, size, tg, appear, c=None):
    if tg < appear:
        return
    p = ease_out_back(clamp((tg - appear) / 0.35))
    ctx.save(); ctx.identity_matrix(); ctx.translate(x, y); ctx.scale(p, p)
    text(ctx, s, 0, 0, size, c or GOLD, outline='#000', ow=10, shadow=True)
    ctx.restore()


def living_room(ctx, t, wall='#fefae0'):
    vgrad(ctx, 0, 0, W, H, [(0, wall), (1, '#e9edc9')])
    for k in range(3):
        fill_rrect(ctx, 200 + k * 240, 560, 160, 200, 6, '#ccd5ae')
        fill_rrect(ctx, 215 + k * 240, 575, 130, 170, 4, ['#f4a261', '#90e0ef', '#e9c46a'][k], 0.6)
    rect(ctx, 0, 1150, W, H - 1150, '#bc6c25')
    fill_rrect(ctx, 220, 1090, 640, 90, 30, '#6d597a')


def guitar(ctx, x, y, s, t, ang=0.5):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    fill_ellipse(ctx, 0, 0, 60 * s, 75 * s, '#bc6c25')
    fill_ellipse(ctx, 0, -60 * s, 45 * s, 52 * s, '#bc6c25')
    fill_ellipse(ctx, 0, -10 * s, 16 * s, 16 * s, '#3d2b1f')
    rect(ctx, -8 * s, -230 * s, 16 * s, 170 * s, '#6d4c41')
    ctx.restore()


def notes(ctx, t, n=6, seed=3):
    for k in range(n):
        x = 200 + (k * 131 + t * 40) % 700
        y = 900 - ((t * 60 + k * 90) % 500)
        fill_ellipse(ctx, x, y, 14, 10, GOLD, 0.9)
        line(ctx, x + 12, y, x + 12, y - 50, 4, GOLD, 0.9)


def album_bw(ctx, x, y, s, t):
    fill_rrect(ctx, x - 170 * s, y - 170 * s, 340 * s, 340 * s, 8, '#111')
    for k in range(7):
        rect(ctx, x - 150 * s, y - 150 * s + k * 42 * s, 300 * s, 20 * s, '#e9ecef' if k % 2 else '#6c757d', 0.9)
    text(ctx, 'STANKONIA', x, y + 120 * s, fit_size(ctx, 'STANKONIA', 280 * s, 44 * s), '#fff', outline='#000', ow=4)


def chart(ctx, x, y, t, tg, appear):
    fill_rrect(ctx, x - 300, y - 220, 600, 440, 14, '#111')
    text(ctx, 'BILLBOARD HOT 100', x, y - 175, 36, GOLD)
    rows = [('#1', 'MS. JACKSON', GOLD), ('#2', '...', '#adb5bd'), ('#3', '...', '#adb5bd'), ('#4', '...', '#adb5bd')]
    for k, (n_, nm, c) in enumerate(rows):
        yy = y - 100 + k * 80
        p = ease_out_back(clamp((tg - appear - k * 0.15) / 0.4))
        if p <= 0:
            continue
        fill_rrect(ctx, x - 270, yy - 30, 540 * p, 60, 8, '#222' if k else '#3c096c')
        text(ctx, n_, x - 220, yy, 32, c)
        text(ctx, nm, x + 30, yy, 32, c)


def trophy(ctx, x, y, s, t):
    radial_glow(ctx, x, y - 120 * s, 200 * s, GOLD, 0.25)
    fill_rrect(ctx, x - 60 * s, y - 20 * s, 120 * s, 40 * s, 6 * s, '#3d2b1f')
    poly(ctx, [(x - 15 * s, y - 20 * s), (x + 15 * s, y - 20 * s), (x + 8 * s, y - 120 * s), (x - 8 * s, y - 120 * s)], GOLD)
    fill_ellipse(ctx, x, y - 160 * s, 70 * s, 50 * s, GOLD)     # gramophone-style horn
    fill_ellipse(ctx, x, y - 160 * s, 45 * s, 30 * s, shade(GOLD, 0.7))
    sparkle(ctx, x + 50 * s, y - 200 * s + 10 * math.sin(t * 3), 10 * s, '#fff', 0.8)


def car_back(ctx, x, y, t, sticker=True):
    fill_rrect(ctx, x - 260, y - 220, 520, 230, 30, '#a8dadc')
    fill_rrect(ctx, x - 200, y - 200, 400, 90, 14, '#1d3557', 0.85)
    for dx in (-210, 210):
        fill_rrect(ctx, x + dx - 40, y - 80, 80, 40, 8, RED)
    fill_ellipse(ctx, x - 170, y + 20, 50, 50, '#111'); fill_ellipse(ctx, x + 170, y + 20, 50, 50, '#111')
    if sticker:
        fill_rrect(ctx, x - 150, y - 60, 300, 56, 8, '#fff')
        text(ctx, 'MS. JACKSON', x, y - 32, 32, RED)


# ------------------------------------------------------------------ scenes
def s_hook(ctx, t, tg):
    living_room(ctx, t)
    if tg < 5.5:
        fill_rrect(ctx, 380, 760, 320, 220, 10, '#fdfaf2')
        text(ctx, "I'M SORRY", 540, 850, 48, RED)
        for k in range(3):
            line(ctx, 420, 900 + k * 22, 660, 900 + k * 22, 3, '#adb5bd')
        if tg < 3.4:
            label(ctx, 'ONE OF THE BIGGEST', 'APOLOGY SONGS EVER MADE', tg, 0.2, y=620)
        else:
            stamp(ctx, 'NOT FOR A GIRLFRIEND', tg, 3.5, y=720, size=70, red=(-1,))
    else:
        draw_person(ctx, GRANDMA, O_GRANDMA, 540, 1620, 480, 'front', t, 'stand', 'serious', phase=0.2)
        if tg < 7.2:
            stamp(ctx, 'FOR HER MOTHER', tg, 5.6, y=720, size=86, red=(-1,))
        else:
            stamp(ctx, '"MS. JACKSON"', tg, 7.3, y=720, size=96, red=(1,))
            chip(ctx, 'OUTKAST', 540, 830, tg, 7.8, bg=GOLD, fg='#111', size=36)


def s_atlanta(ctx, t, tg):
    if tg < 34.0:
        vgrad(ctx, 0, 0, W, H, [(0, '#ffafcc'), (1, '#ffc8dd')])
        for k in range(5):
            rect(ctx, 150 + k * 170, 700 - (k % 2) * 120, 140, 450 + (k % 2) * 120, '#cdb4db')
        rect(ctx, 0, 1150, W, H - 1150, '#6c757d')
        cars_pass(ctx, t, 1280, n=1, L=260, seed=3)
        if tg < 29.0:
            draw_person(ctx, ANDRE, O_ANDRE, 340, 1620, 480, 'r', t, 'idle_talk' if tg < 21.9 else 'stand', 'happy' if tg < 21.9 else 'sad', talk=tg < 21.9, phase=0.2)
            draw_person(ctx, BADU, O_BADU, 740, 1620, 450, 'l', t, 'stand', 'happy' if tg < 21.9 else 'serious', phase=0.6)
            if 18.3 < tg < 21.9:
                draw_person(ctx, KID, O_KID, 540, 1620, 260, 'front', t, 'stand', 'happy', phase=0.4)
            if tg < 13.6:
                label(ctx, 'ATLANTA', 'THE LATE 1990s', tg, 11.3, y=LY)
            elif tg < 18.3:
                label(ctx, 'ANDRÉ 3000 + ERYKAH BADU', 'IN LOVE', tg, 13.7, y=LY)
            elif tg < 21.9:
                label(ctx, '1997', 'A SON TOGETHER: SEVEN', tg, 18.4, y=LY)
            elif tg < 25.6:
                stamp(ctx, 'THE RELATIONSHIP ENDS', tg, 22.0, y=LY + 40, size=70, red=(-1,))
            else:
                label(ctx, 'LIKE MANY BREAKUPS', 'IT GETS COMPLICATED', tg, 25.7, y=LY)
        else:
            draw_person(ctx, ANDRE, O_ANDRE, 240, 1620, 450, 'r', t, 'stand', 'serious', phase=0.2)
            draw_person(ctx, KID, O_KID, 540, 1620, 280, 'front', t, 'stand', 'serious', phase=0.4)
            draw_person(ctx, BADU, O_BADU, 840, 1620, 430, 'l', t, 'stand', 'serious', phase=0.6)
            draw_person(ctx, GRANDMA, O_GRANDMA, 540, 1360, 330, 'front', t, 'stand', 'serious', phase=0.3)
            label(ctx, 'TWO PARENTS · ONE LITTLE BOY', 'AND A GRANDMOTHER IN THE MIDDLE', tg, 29.1, y=LY)
    else:
        living_room(ctx, t)
        guitar(ctx, 580, 1300, 1.0, t)
        notes(ctx, t)
        draw_person(ctx, ANDRE, O_ANDRE, 440, 1620, 480, 'r', t, 'stand', 'serious', phase=0.2)
        if tg < 38.0:
            label(ctx, 'ANDRÉ SAID:', 'IT STARTED AS AN ACOUSTIC GUITAR SONG AT HOME', tg, 34.1, y=LY)
        else:
            stamp(ctx, 'WHO WAS HE TALKING TO?', tg, 38.1, y=LY + 40, size=62, red=(-1,))


def s_song(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3c096c'), (1, '#10002b')])
    moving_beams(ctx, t, n=4, top=240, bottom=1300, a=0.1)
    rect(ctx, 0, 1150, W, H - 1150, '#240046')
    if tg < 51.5:
        album_bw(ctx, 540, 830, 1.0, t)
        if tg < 47.5:
            label(ctx, 'OCTOBER 2000', 'OUTKAST RELEASE "STANKONIA"', tg, 40.6, y=LY)
        else:
            label(ctx, 'THE SECOND SINGLE', '"MS. JACKSON"', tg, 47.6, y=LY)
    elif tg < 65.1:
        notes(ctx, t)
        draw_person(ctx, ANDRE, O_ANDRE, 540, 1620, 520, 'front', t, 'mic', 'sad' if tg < 58 else 'happy', talk=True, phase=0.2)
        if tg < 54.5:
            stamp(ctx, '"I\'M SORRY, MS. JACKSON"', tg, 51.6, y=LY + 40, size=58, red=(-2, -1))
        elif tg < 57.3:
            label(ctx, 'NOT ANGRY', 'APOLOGIZING', tg, 54.6, y=LY)
        elif tg < 62.2:
            for k, (nm, ap) in enumerate((('FOR THE BREAKUP', 57.3), ('FOR THE DRAMA', 58.6), ('FOR THE FAMILY', 59.8))):
                chip(ctx, nm, 540, 450 + k * 70, tg, ap, bg=[GOLD, '#fff', RED][k], fg='#111' if k < 2 else '#fff', size=32)
        else:
            label(ctx, 'A PROMISE', 'HE\'LL ALWAYS BE THERE FOR HIS SON', tg, 62.3, y=LY)
    else:
        draw_person(ctx, ANDRE, O_ANDRE, 320, 1620, 480, 'r', t, 'clap', 'happy', phase=0.2)
        draw_person(ctx, BIGBOI, O_BIGBOI, 760, 1620, 470, 'l', t, 'mic', 'happy', talk=True, phase=0.6)
        if tg < 69.7:
            label(ctx, 'BIG BOI RAPS TOO', 'ABOUT A STRUGGLE FROM HIS OWN LIFE', tg, 65.2, y=LY)
        else:
            label(ctx, 'HOW HIGH DID IT GO?', 'GUESS BEFORE I SAY IT', tg, 69.8, y=LY)
            n = 3 - int(clamp(tg - 69.8, 0, 2.39) / 0.8)
            fill_ellipse(ctx, 870, 700, 60, 60, RED)
            text(ctx, str(n), 870, 700, 70, '#fff')


def s_number1(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1d3557'), (1, '#0b0b0b')])
    rect(ctx, 0, 1150, W, H - 1150, '#343a40')
    if tg < 84.4:
        chart(ctx, 540, 900, t, tg, 72.3)
        if tg < 74.0:
            label(ctx, 'FEBRUARY 2001', None, tg, 72.3, y=LY)
        elif tg < 78.4:
            stamp(ctx, '#1 ON THE HOT 100', tg, 74.1, y=LY + 30, size=74, red=(0,))
        elif tg < 81.6:
            label(ctx, 'OUTKAST\'S FIRST', 'NUMBER ONE POP SINGLE', tg, 78.5, y=LY)
        else:
            label(ctx, '#1 IN OTHER COUNTRIES TOO', None, tg, 81.7, y=LY)
    else:
        trophy(ctx, 540, 1100, 1.2, t)
        draw_person(ctx, ANDRE, O_ANDRE, 260, 1620, 440, 'r', t, 'cheer_one', 'happy', phase=0.2)
        draw_person(ctx, BIGBOI, O_BIGBOI, 820, 1620, 440, 'l', t, 'cheer_one', 'happy', phase=0.6)
        if tg < 90.3:
            label(ctx, '2002 GRAMMYS', 'BEST RAP PERFORMANCE BY A DUO OR GROUP', tg, 84.5, y=LY)
        else:
            stamp(ctx, 'A BREAKUP SONG FOR GRANDMA', tg, 90.4, y=LY + 40, size=58, red=(-1,))


def s_mother(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#caf0f8'), (1, '#90e0ef')])
    rect(ctx, 0, 1150, W, H - 1150, '#6c757d')
    car_back(ctx, 600, 1180, t, sticker=tg > 101.8)
    draw_person(ctx, GRANDMA, O_GRANDMA, 240, 1620, 470, 'r', t, 'point' if tg > 103 else 'stand', 'happy', phase=0.2)
    if tg < 99.1:
        stamp(ctx, 'ALMOST NOBODY KNOWS', tg, 96.6, y=LY + 40, size=70, red=(-1,))
    elif tg < 101.8:
        label(ctx, 'WHAT DID ERYKAH BADU\'S', 'MOTHER THINK?', tg, 99.2, y=LY)
    elif tg < 107.2:
        label(ctx, 'ACCORDING TO ERYKAH BADU', 'HER MOM GOT THE BUMPER STICKER', tg, 101.9, y=LY)
    elif tg < 110.8:
        label(ctx, 'NOT AN INSULT', None, tg, 107.3, y=LY)
    else:
        stamp(ctx, 'A TRIBUTE', tg, 110.9, y=LY + 40, size=96, red=(-1,))


def s_ending(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#ffbe0b'), (1, '#e85d04')])
    particles(ctx, t, n=20, seed=61, c='#fff', a=0.4)
    rect(ctx, 0, 1150, W, H - 1150, '#6d4c41')
    draw_person(ctx, ANDRE, O_ANDRE, 300, 1620, 470, 'r', t, 'mic', 'happy', talk=tg > 122, phase=0.2)
    draw_person(ctx, GRANDMA, O_GRANDMA, 780, 1620, 450, 'l', t, 'clap', 'happy', phase=0.6)
    notes(ctx, t)
    if tg < 117.8:
        label(ctx, 'NOT FOR A GIRLFRIEND', 'FOR HER MOTHER', tg, 112.8, y=LY)
    elif tg < 122.4:
        label(ctx, '20+ YEARS LATER', 'THE WORLD STILL KNOWS THE WORDS', tg, 117.9, y=LY)
    else:
        stamp(ctx, '"I\'M SORRY, MS. JACKSON"', tg, 122.5, y=LY + 40, size=58, red=(-2, -1))


def s_outro(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#111111'), (1, '#0b0b0b')])
    moving_beams(ctx, t, n=3, top=240, bottom=1600, a=0.08)
    particles(ctx, t, n=20, seed=53, c=GOLD, a=0.35)
    album_bw(ctx, 540, 1250, 0.5, t)
    outro_lines(ctx, t, GOLD, RED)


SLIDES = [
    dict(name='01_the_apology', title='THE APOLOGY', start=0.0, end=11.2, fn=s_hook, trivia=True),
    dict(name='02_atlanta', title='ATLANTA', start=11.2, end=40.5, fn=s_atlanta),
    dict(name='03_the_song', title='THE SONG', start=40.5, end=72.2, fn=s_song),
    dict(name='04_number_one', title='NUMBER ONE', start=72.2, end=96.5, fn=s_number1),
    dict(name='05_her_mother', title='HER MOTHER', start=96.5, end=112.7, fn=s_mother),
    dict(name='06_still_sorry', title='STILL SORRY', start=112.7, end=124.8, fn=s_ending),
    dict(name='07_stay_tuned', title='STAY TUNED', start=124.8, end=128.63, fn=s_outro),
]
