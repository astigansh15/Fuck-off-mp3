"""Scenes for: Why Snoop Dogg is still relevant (long-form A, ~2:51)."""
from batch2_common import *
from scenes_nwa import label, stamp, night_city, courtroom_bg
from scenes_eminem import chip

PREFIX = 'gangstashorts_snoop'
LOOP_BORDER = 'flush'
STYLE_25D = True
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#ffcc00', red='#e63946', black='#0b0b0b')
RED = '#e63946'
GOLD = '#ffcc00'
LY = 470

# approximate looks only, no real likeness, no logos
SNOOP = Person('#6b3e26', 'braids_long', '#0d0907', facial='goatee', build=0.85, heritage='black')
WARREN = Person('#6b3e26', 'short', '#0d0907', facial='mustache', build=1.0, heritage='black')
DRE = Person('#6b3e26', 'short', '#0d0907', facial='goatee', build=1.15, heritage='black')
MARTHA = Person('#f1c27d', 'short', '#e9d8a6', female=True, build=1.0, age=1, heritage='white')
JUDGE = Person('#f1c27d', 'gray_short', '#9a9a9a', glasses=True, build=1.15, age=1)
FAN = Person('#c68642', 'short', '#1a1a1a', build=1.0)

O_SNOOP_90 = O_(shirt='#1d3557', jacket='#457b9d', pants='#1d3557', shoes='#fff', tag='SNOOP DOGG', fit='baggy',
                tex={'jacket': 'paisley', 'pants': 'denim'})
O_SNOOP_KID = O_(shirt='#f1faee', pants='#1d3557', shoes='#fff', tag='CALVIN BROADUS', fit='baggy', tex={'pants': 'denim'})
O_SNOOP_LION = O_(shirt='#2d6a4f', jacket='#ffbe0b', pants='#111', shoes='#fff', tag='SNOOP LION', fit='baggy')
O_SNOOP_CHEF = O_(shirt='#ffffff', jacket='#ffffff', pants='#111', shoes='#111', tag='SNOOP DOGG', sleeves='long', collar=True)
O_SNOOP_SUIT = O_(shirt='#111111', jacket='#6a040f', pants='#111', shoes='#111', tag='SNOOP DOGG', chain='gold', collar=True,
                  tex={'jacket': 'satin'})
O_SNOOP_OLY = O_(shirt='#f1faee', jacket='#1d3557', pants='#1d3557', shoes='#fff', tag='SNOOP DOGG', chain='gold', sleeves='long')
O_WARREN = O_(shirt='#e9c46a', pants='#1d3557', shoes='#fff', tag='WARREN G', fit='baggy', hat=('cap', '#111'))
O_DRE = O_(shirt='#111111', pants='#111', shoes='#fff', tag='DR. DRE', fit='baggy', hat=('cap', '#111'))
O_MARTHA = O_(shirt='#f1faee', jacket='#a8dadc', pants='#f1faee', shoes='#111', tag='MARTHA STEWART', collar=True)
O_JUDGE = judge_robe('JUDGE')
O_FAN = O_(shirt='#457b9d', pants='#111', shoes='#fff', fit='baggy')


# ------------------------------------------------------------------ helpers
def big_text(ctx, s, x, y, size, tg, appear, c=None):
    if tg < appear:
        return
    p = ease_out_back(clamp((tg - appear) / 0.35))
    ctx.save(); ctx.identity_matrix(); ctx.translate(x, y); ctx.scale(p, p)
    text(ctx, s, 0, 0, size, c or GOLD, outline='#000', ow=10, shadow=True)
    ctx.restore()


def long_beach(ctx, t, sky=('#ffb703', '#fb8500')):
    vgrad(ctx, 0, 0, W, H, [(0, sky[0]), (1, sky[1])])
    fill_ellipse(ctx, 820, 560, 90, 90, '#fff3b0', 0.9)
    for x in (170, 920):
        line(ctx, x, 540, x, 1150, 12, '#6d4c41')
        for a in range(6):
            line(ctx, x, 540, x + 150 * math.cos(a + 0.1 * math.sin(t)), 540 + 60 * math.sin(a), 14, '#2d6a4f')
    for k in range(3):
        rect(ctx, 260 + k * 200, 860, 170, 290, ['#e9c46a', '#f4a261', '#2a9d8f'][k])
        rect(ctx, 260 + k * 200, 840, 170, 30, '#6d4c41')
        fill_rrect(ctx, 290 + k * 200, 920, 60, 70, 4, '#fdfaf2')
    rect(ctx, 0, 1150, W, H - 1150, '#3a3a3a')


def album_square(ctx, x, y, s, title, c1, c2, t=0.0):
    fill_rrect(ctx, x - 160 * s, y - 160 * s, 320 * s, 320 * s, 10 * s, c1)
    vgrad(ctx, x - 150 * s, y - 150 * s, 300 * s, 300 * s, [(0, c1), (1, c2)])
    text(ctx, title, x, y + 110 * s, fit_size(ctx, title, 280 * s, 40 * s), '#fff', outline='#000', ow=4)
    sparkle(ctx, x + 120 * s, y - 120 * s + 6 * math.sin(t * 3), 10 * s, '#fff', 0.8)


def chart(ctx, x, y, t, tg, appear):
    fill_rrect(ctx, x - 300, y - 230, 600, 460, 14, '#111')
    text(ctx, 'BILLBOARD 200', x, y - 185, 38, GOLD)
    rows = [('#1', 'DOGGYSTYLE', GOLD), ('#2', '...', '#adb5bd'), ('#3', '...', '#adb5bd'), ('#4', '...', '#adb5bd')]
    for k, (n, nm, c) in enumerate(rows):
        yy = y - 110 + k * 85
        p = ease_out_back(clamp((tg - appear - k * 0.15) / 0.4))
        if p <= 0:
            continue
        fill_rrect(ctx, x - 270, yy - 32, 540 * p, 64, 8, '#222' if k else '#3c096c')
        text(ctx, n, x - 220, yy, 34, c)
        text(ctx, nm, x + 30, yy, 34, c)


def kitchen(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#fefae0'), (1, '#e9edc9')])
    for k in range(6):
        rect(ctx, 150 + k * 130, 500, 110, 200, '#ccd5ae')
    rect(ctx, 0, 1150, W, H - 1150, '#d4a373')
    fill_rrect(ctx, 160, 1080, 760, 110, 10, '#6c584c')
    fill_ellipse(ctx, 540, 1060, 120, 30, '#495057')
    for k in range(5):
        fill_ellipse(ctx, 470 + k * 35, 1000 - (t * 40 + k * 20) % 120, 18, 12, '#ffffff', 0.5)


def beach(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#48cae4'), (1, '#ade8f4')])
    fill_ellipse(ctx, 800, 560, 90, 90, '#fff3b0', 0.95)
    rect(ctx, 0, 980, W, 170, '#0096c7')
    for k in range(10):
        fill_ellipse(ctx, ((k * 113 + t * 50) % 1100) - 20, 1010 + (k % 3) * 40, 45, 6, '#ade8f4', 0.6)
    rect(ctx, 0, 1150, W, H - 1150, '#f6bd60')
    line(ctx, 170, 640, 230, 1150, 14, '#6d4c41')
    for a in range(6):
        line(ctx, 170, 640, 170 + 150 * math.cos(a + 0.1 * math.sin(t)), 640 + 60 * math.sin(a), 14, '#2d6a4f')


def paris(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#ffafcc'), (1, '#cdb4db')])
    # lattice tower silhouette
    poly(ctx, [(540, 440), (470, 820), (420, 1150), (660, 1150), (610, 820)], '#3d405b')
    poly(ctx, [(500, 1150), (540, 980), (580, 1150)], '#cdb4db')
    rect(ctx, 455, 820, 170, 18, '#2b2d42')
    rect(ctx, 0, 1150, W, H - 1150, '#a2d2ff')
    birds(ctx, t, n=4, y0=520, seed=5, c='#3d405b')


def torch(ctx, x, y, s, t):
    fill_rrect(ctx, x - 14 * s, y - 20 * s, 28 * s, 160 * s, 8, GOLD)
    for k in range(4):
        fh = (60 + 20 * math.sin(t * 9 + k)) * s
        poly(ctx, [(x - 26 * s + k * 14 * s, y - 20 * s), (x - 10 * s + k * 8 * s, y - 20 * s - fh), (x + 10 * s + k * 4 * s, y - 20 * s)],
             ['#f77f00', '#fcbf49', '#d62828', '#fcbf49'][k], 0.9)
    radial_glow(ctx, x, y - 70 * s, 120 * s, '#f77f00', 0.35)


def voice_chair(ctx, x, y, s, t, tg, appear):
    ang = clamp((tg - appear) / 0.8) * math.pi
    sc = abs(math.cos(ang))
    fill_rrect(ctx, x - 160 * s * max(0.15, sc), y - 260 * s, 320 * s * max(0.15, sc), 300 * s, 30 * s, '#e63946' if ang < math.pi / 2 else '#111')
    fill_rrect(ctx, x - 40 * s, y + 40 * s, 80 * s, 110 * s, 8, '#495057')


def soccer(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#03045e'), (1, '#000')])
    for r in range(5):
        for k in range(15):
            fill_ellipse(ctx, 100 + k * 62, 480 + r * 55, 14, 10, ['#fff', '#1d3557', '#fff'][(k + r) % 3], 0.6)
    moving_beams(ctx, t, n=4, top=240, bottom=1150, a=0.1)
    rect(ctx, 0, 1150, W, H - 1150, '#2d6a4f')
    for k in range(6):
        rect(ctx, 0, 1180 + k * 120, W, 4, '#fff', 0.5)
    bx = 540 + 220 * math.sin(t * 1.4)
    fill_ellipse(ctx, bx, 1300, 26, 26, '#fff')
    fill_ellipse(ctx, bx, 1300, 10, 10, '#111')


# ------------------------------------------------------------------ scenes
def s_hook(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3c096c'), (1, '#10002b')])
    moving_beams(ctx, t, n=4, top=240, bottom=1300, a=0.1)
    particles(ctx, t, n=22, seed=5, c=GOLD, a=0.4)
    rect(ctx, 0, 1150, W, H - 1150, '#240046')
    draw_person(ctx, SNOOP, O_SNOOP_SUIT, 540, 1640, 640, 'front', t, 'stand' if tg < 15 else 'waves', 'happy', phase=0.2)
    if tg < 7.5:
        big_text(ctx, '30+ YEARS', 540, 720, 120, tg, 0.2)
        chip(ctx, 'AND BIGGER THAN EVER', 540, 830, tg, 3.5, bg=RED, fg='#fff', size=32)
    elif tg < 15.3:
        roles = [('GANGSTA RAPPER', 7.6), ('REGGAE SINGER', 9.0), ('TV HOST', 10.0), ('OLYMPIC TORCHBEARER', 11.0), ('SOCCER CLUB OWNER', 12.6)]
        for k, (r, ap) in enumerate(roles):
            chip(ctx, r, 540, 470 + k * 72, tg, ap, bg=[GOLD, '#2d6a4f', '#fff', RED, '#1d3557'][k], fg='#111' if k in (0, 2) else '#fff', size=30)
    elif tg < 17.6:
        stamp(ctx, 'SNOOP DOGG', tg, 15.4, y=720, size=110, red=(1,))
    elif tg < 22.3:
        label(ctx, 'HOW DOES HE STAY RELEVANT', 'FOR THREE DECADES?', tg, 17.7, y=620)
    else:
        stamp(ctx, 'BACK TO THE START', tg, 22.4, y=720, size=80, red=(-1,))


def s_longbeach(ctx, t, tg):
    long_beach(ctx, t)
    lowrider_lane(ctx, t, 1280, n=2, L=280, seed=7)
    if tg < 34.8:
        draw_person(ctx, SNOOP, O_SNOOP_KID, 380, 1600, 520, 'r', t, 'mic' if tg > 27 else 'walk', 'happy', talk=tg > 27, phase=0.2)
        if tg > 31.4:
            draw_person(ctx, WARREN, O_WARREN, 760, 1600, 450, 'l', t, 'point', 'happy', phase=0.6)
            fill_rrect(ctx, 820, 1290, 70, 44, 4, '#111')
            fill_rrect(ctx, 832, 1298, 46, 18, 3, '#e9c46a')
        if tg < 27.0:
            label(ctx, 'LONG BEACH, CALIFORNIA', 'THE EARLY 1990s', tg, 23.9, y=LY)
        elif tg < 31.4:
            label(ctx, 'CALVIN BROADUS', 'TALL, SKINNY, RAPPING WITH FRIENDS', tg, 27.1, y=LY)
        else:
            label(ctx, 'WARREN G PASSES HIS TAPE', 'TO HIS STEPBROTHER...', tg, 31.5, y=LY)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#2b2d42'), (1, '#0b0b0b')])
        studio_gear(ctx, t, floor=1150)
        draw_person(ctx, DRE, O_DRE, 330, 1600, 480, 'r', t, 'clap' if tg > 37 else 'stand', 'happy', phase=0.2)
        draw_person(ctx, SNOOP, O_SNOOP_90, 760, 1600, 540, 'l', t, 'mic', 'happy', talk=True, phase=0.6)
        if tg < 37.4:
            stamp(ctx, 'DR. DRE', tg, 34.9, y=LY + 40, size=100, red=(1,))
        elif tg < 42.7:
            label(ctx, 'THAT SLOW, SMOOTH VOICE', 'ON DRE\'S "THE CHRONIC" (1992)', tg, 37.5, y=LY)
        else:
            stamp(ctx, 'WHO IS THAT VOICE?', tg, 42.8, y=LY + 40, size=76, red=(-1,))


def s_doggystyle(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1d3557'), (1, '#0b0b0b')])
    rect(ctx, 0, 1150, W, H - 1150, '#343a40')
    if tg < 58.7:
        if tg < 52.6:
            album_square(ctx, 540, 820, 1.1, 'DOGGYSTYLE', '#2b9348', '#007f5f', t)
            label(ctx, 'NOVEMBER 1993', 'DEBUT ALBUM · DEATH ROW RECORDS', tg, 46.5, y=LY)
        else:
            chart(ctx, 540, 860, t, tg, 52.7)
            if tg > 55.8:
                stamp(ctx, 'DEBUTS AT #1', tg, 55.9, y=LY + 10, size=76, red=(-1,))
        draw_person(ctx, SNOOP, O_SNOOP_90, 860, 1600, 470, 'l', t, 'cheer_one' if tg > 53 else 'stand', 'happy', phase=0.2)
    else:
        courtroom_bg(ctx, t)
        draw_person(ctx, JUDGE, O_JUDGE, 540, 1220, 360, 'front', t, 'stand', 'serious', phase=0.3)
        draw_person(ctx, SNOOP, O_SNOOP_SUIT, 300, 1600, 470, 'r', t, 'stand', 'serious', phase=0.2)
        if tg < 60.5:
            label(ctx, 'BUT FAME BRINGS TROUBLE', None, tg, 58.8, y=LY)
        elif tg < 64.0:
            label(ctx, 'CHARGED IN A MURDER CASE', 'HE GOES TO TRIAL', tg, 60.6, y=LY)
        elif tg < 66.7:
            stamp(ctx, '1996: ACQUITTED', tg, 64.1, y=LY + 40, size=84, red=(-1,))
        else:
            label(ctx, 'THE CASE THAT ALMOST ENDED IT', 'CAME RIGHT BEFORE HIS BIGGEST YEARS', tg, 66.8, y=LY)


def s_changes(ctx, t, tg):
    if tg < 79.0:
        vgrad(ctx, 0, 0, W, H, [(0, '#ffb703'), (1, '#e85d04')])
        rect(ctx, 0, 1150, W, H - 1150, '#6d4c41')
        draw_person(ctx, SNOOP, O_SNOOP_90, 540, 1600, 520, 'front', t, 'shrug', 'happy', phase=0.2)
        if tg < 77.6:
            label(ctx, 'GANGSTA RAPPER ->', 'EVERYBODY\'S FAVORITE UNCLE?', tg, 73.2, y=LY)
        else:
            stamp(ctx, 'HE KEEPS CHANGING', tg, 77.7, y=LY + 40, size=78, red=(-1,))
    elif tg < 92.9:
        beach(ctx, t)
        draw_person(ctx, SNOOP, O_SNOOP_LION, 560, 1600, 520, 'front', t, 'mic', 'happy', talk=True, phase=0.2)
        if tg < 85.0:
            label(ctx, '2012 · JAMAICA', 'SNOOP DOGG BECOMES SNOOP LION', tg, 79.1, y=LY)
        elif tg < 89.6:
            label(ctx, 'A REGGAE ALBUM', 'FANS ARE SHOCKED', tg, 85.1, y=LY)
        else:
            stamp(ctx, 'NOBODY EXPECTED THIS...', tg, 89.7, y=LY + 40, size=66, red=(-1,))
    else:
        kitchen(ctx, t)
        draw_person(ctx, SNOOP, O_SNOOP_CHEF, 330, 1600, 520, 'r', t, 'idle_talk', 'happy', talk=True, phase=0.2)
        draw_person(ctx, MARTHA, O_MARTHA, 760, 1600, 450, 'l', t, 'clap' if tg > 99 else 'stand', 'happy', phase=0.6)
        if tg < 94.6:
            stamp(ctx, 'HE STARTS COOKING', tg, 93.0, y=LY + 40, size=78, red=(-1,))
        elif tg < 99.1:
            label(ctx, '2016', 'A COOKING SHOW WITH MARTHA STEWART', tg, 94.7, y=LY)
        else:
            stamp(ctx, 'AND PEOPLE LOVE IT', tg, 99.2, y=LY + 40, size=78, red=(-1,))


def s_deathrow(ctx, t, tg):
    if tg < 112.0:
        vgrad(ctx, 0, 0, W, H, [(0, '#03045e'), (1, '#000')])
        for r in range(6):
            for k in range(15):
                on = (int(t * 4) + k * 5 + r) % 9 == 0
                fill_ellipse(ctx, 100 + k * 62, 480 + r * 55, 14, 10, '#fff' if on else '#1d3557', 0.9)
        moving_beams(ctx, t, n=5, top=240, bottom=1200, a=0.12)
        rect(ctx, 0, 1150, W, H - 1150, '#2d6a4f')
        draw_person(ctx, DRE, O_DRE, 340, 1600, 470, 'front', t, 'point', 'happy', phase=0.2)
        draw_person(ctx, SNOOP, O_SNOOP_90, 740, 1600, 520, 'front', t, 'mic', 'happy', talk=True, phase=0.6)
        if tg < 108.9:
            label(ctx, 'FEBRUARY 2022', None, tg, 105.6, y=LY)
        else:
            label(ctx, 'SUPER BOWL HALFTIME', 'WITH DR. DRE', tg, 109.0, y=LY)
    else:
        night_city(ctx, t, y=1150, seed=13)
        rect(ctx, 0, 1150, W, H - 1150, '#1b1b1b')
        fill_rrect(ctx, 250, 640, 580, 510, 8, '#212529')
        fill_rrect(ctx, 290, 680, 500, 110, 10, '#111')
        text(ctx, 'DEATH ROW RECORDS', 540, 735, 44, GOLD)
        fill_rrect(ctx, 480, 960, 120, 190, 4, '#6d4c41')
        draw_person(ctx, SNOOP, O_SNOOP_SUIT, 540, 1600, 520, 'front', t, 'cheer_one' if tg > 118 else 'stand', 'happy', phase=0.2)
        if tg < 118.0:
            label(ctx, 'THAT SAME WEEK', 'HE BUYS THE DEATH ROW RECORDS BRAND', tg, 112.1, y=LY)
        elif tg < 121.8:
            stamp(ctx, 'THE LABEL IS HIS NOW', tg, 118.1, y=LY + 40, size=72, red=(-1,))
        else:
            label(ctx, 'BET YOU CAN\'T GUESS', 'WHERE HE SHOWED UP NEXT', tg, 121.9, y=LY)


def s_olympics(ctx, t, tg):
    if tg < 139.0:
        paris(ctx, t)
        if tg < 133.3:
            torch(ctx, 680, 1080, 1.0, t)
            draw_person(ctx, SNOOP, O_SNOOP_OLY, 560, 1600, 520, 'cheer_one', t, 'cheer_one', 'happy', phase=0.2) if False else \
                draw_person(ctx, SNOOP, O_SNOOP_OLY, 560, 1600, 520, 'front', t, 'cheer_one', 'happy', phase=0.2)
            if tg < 127.6:
                label(ctx, 'THE PARIS OLYMPICS', 'SUMMER 2024', tg, 124.2, y=LY)
            else:
                label(ctx, 'OLYMPIC TORCHBEARER', '+ NBC SPECIAL CORRESPONDENT', tg, 127.7, y=LY)
        else:
            crowd_backs(ctx, t, 53, acts=('cheer', 'hands_up'))
            draw_person(ctx, SNOOP, O_SNOOP_OLY, 540, 1400, 440, 'front', t, 'dance', 'happy', phase=0.2)
            stamp(ctx, 'VIRAL ALMOST EVERY DAY', tg, 133.4, y=LY + 40, size=66, red=(-1,))
    elif tg < 141.7:
        vgrad(ctx, 0, 0, W, H, [(0, '#e63946'), (1, '#370617')])
        moving_beams(ctx, t, n=4, top=240, bottom=1300, a=0.12)
        rect(ctx, 0, 1150, W, H - 1150, '#111')
        voice_chair(ctx, 540, 1100, 1.0, t, tg, 139.1)
        draw_person(ctx, SNOOP, O_SNOOP_SUIT, 540, 1600, 440, 'front', t, 'point', 'happy', phase=0.2)
        label(ctx, 'FALL 2024', 'A COACH ON THE VOICE', tg, 139.1, y=LY)
    else:
        soccer(ctx, t)
        draw_person(ctx, SNOOP, O_SNOOP_SUIT, 380, 1600, 480, 'r', t, 'cheer', 'happy', phase=0.2)
        label(ctx, 'CO-OWNER', 'SWANSEA CITY · A SOCCER CLUB IN WALES', tg, 141.8, y=LY)


def s_ending(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#ffbe0b'), (1, '#e85d04')])
    particles(ctx, t, n=20, seed=61, c='#fff', a=0.4)
    rect(ctx, 0, 1150, W, H - 1150, '#6d4c41')
    outfit = [O_SNOOP_90, O_SNOOP_LION, O_SNOOP_CHEF, O_SNOOP_OLY, O_SNOOP_SUIT]
    k = min(4, int(max(0, tg - 153.3) / 0.9)) if tg > 153.3 else 4
    draw_person(ctx, SNOOP, outfit[k], 540, 1600, 540, 'front', t, 'waves' if tg < 157 else 'cheer_one', 'happy', phase=0.2)
    if tg < 153.3:
        label(ctx, 'WHY IS SNOOP STILL RELEVANT?', 'HE NEVER STAYED IN ONE LANE', tg, 147.7, y=LY)
    elif tg < 157.2:
        for j, (r, ap) in enumerate((('RAPPER', 153.3), ('ACTOR', 153.9), ('CHEF', 154.8), ('COACH', 155.7), ('OWNER', 156.6))):
            chip(ctx, r, 540, 450 + j * 70, tg, ap, bg=[GOLD, '#fff', '#2d6a4f', RED, '#1d3557'][j], fg='#111' if j in (0, 1) else '#fff', size=32)
    elif tg < 161.5:
        stamp(ctx, 'ALWAYS SNOOP', tg, 157.3, y=LY + 40, size=96, red=(-1,))
    else:
        label(ctx, 'REMEMBER THAT VOICE?', '30 YEARS LATER, STILL EVERYWHERE', tg, 161.6, y=LY)


def s_outro(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#111111'), (1, '#0b0b0b')])
    moving_beams(ctx, t, n=3, top=240, bottom=1600, a=0.08)
    particles(ctx, t, n=20, seed=53, c=GOLD, a=0.35)
    album_square(ctx, 540, 1250, 0.5, 'SNOOP', '#2b9348', '#007f5f', t)
    outro_lines(ctx, t, GOLD, RED)


SLIDES = [
    dict(name='01_30_years', title='30+ YEARS', start=0.0, end=23.8, fn=s_hook, trivia=True),
    dict(name='02_long_beach', title='LONG BEACH', start=23.8, end=46.4, fn=s_longbeach),
    dict(name='03_doggystyle', title='DOGGYSTYLE', start=46.4, end=73.1, fn=s_doggystyle),
    dict(name='04_always_changing', title='ALWAYS CHANGING', start=73.1, end=105.5, fn=s_changes),
    dict(name='05_death_row', title='DEATH ROW', start=105.5, end=124.1, fn=s_deathrow),
    dict(name='06_paris', title='THE OLYMPICS', start=124.1, end=147.6, fn=s_olympics),
    dict(name='07_still_snoop', title='STILL SNOOP', start=147.6, end=167.6, fn=s_ending),
    dict(name='08_stay_tuned', title='STAY TUNED', start=167.6, end=170.94, fn=s_outro),
]
