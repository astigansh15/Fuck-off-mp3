"""Scenes for: Empire State of Mind vs California Gurls, New York vs California anthems (long-form, ~3:26)."""
from batch2_common import *
from scenes_nwa import label, stamp, night_city
from scenes_dk import stadium, studio, chart_board, gramophone, big_phone, scoreboard

PREFIX = 'gangstashorts_ny_vs_ca'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#f2c14e', red='#e63946', black='#0b0b0b')
RED = '#e63946'
GOLD = '#f2c14e'
NYB = '#3a86ff'
CAO = '#ff8c42'
LY = 470

# silhouettes / approximate looks only, no real likeness
JAYZ = Person('#5a3424', 'edgeup', '#0d0907', build=1.0, heritage='black')
ALICIA = Person('#c68642', 'braids_long', '#1a1110', female=True, lashes=True, build=0.85)
KATY = Person('#f6d7c3', 'long', '#0d0907', female=True, lashes=True, build=0.85, lips='#d62828', heritage='white')
SNOOP = Person('#5a3424', 'braids_long', '#0d0907', facial='goatee', build=0.85, heritage='black')
ANGELA = Person('#6b3e26', 'curly', '#0d0907', female=True, lashes=True, build=0.9)
JANET = Person('#a67b5b', 'bun', '#3b2314', female=True, lashes=True, build=0.9)
BOSS = Person('#4f2c1d', 'bald', '#0d0907', facial='beard', build=1.4)
MJB = Person('#a67b5b', 'short', '#e9c46a', female=True, lashes=True, build=0.9, heritage='black')

O_JAYZ = O_(shirt='#111111', jacket='#2b2d42', pants='#111', shoes='#fff', tag='JAY-Z', fit='baggy')
O_ALICIA = O_(shirt='#f1faee', jacket='#111111', pants='#111', shoes='#111', tag='ALICIA KEYS')
O_KATY = O_(shirt='#ff70a6', pants='#3a86ff', shoes='#ffd166', tag='KATY PERRY')
O_SNOOP = O_(shirt='#1d3557', jacket='#457b9d', pants='#111', shoes='#fff', tag='SNOOP DOGG', fit='baggy', acc=('shades',))
O_ANGELA = O_(shirt='#e63946', pants='#111', shoes='#fff', tag='ANGELA')
O_JANET = O_(shirt='#2a9d8f', pants='#111', shoes='#fff', tag='JANET')
O_BOSS = O_(shirt='#f1faee', jacket='#111', pants='#111', shoes='#111', tag='PUBLISHING BOSS', collar=True, sleeves='long')
O_MJB = O_(shirt='#ffd166', pants='#111', shoes='#111', tag='MARY J. BLIGE', acc=('shades',))


# ------------------------------------------------------------------ props
def london(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#495057'), (1, '#212529')])
    night_city(ctx, t, 1150, c='#343a40', win='#ffd166', seed=12)
    # generic clock tower
    rect(ctx, 760, 520, 90, 630, '#3d405b')
    poly(ctx, [(760, 520), (805, 420), (850, 520)], '#3d405b')
    fill_ellipse(ctx, 805, 590, 34, 34, '#f1faee')
    a = t * 0.8
    line(ctx, 805, 590, 805 + 24 * math.cos(a), 590 + 24 * math.sin(a), 4, '#111')
    rect(ctx, 0, 1150, W, H - 1150, '#2b2d42')
    rng = random.Random(3)
    for k in range(60):
        x = rng.uniform(140, 940)
        y = 240 + (rng.uniform(0, 1400) + t * 600) % 1400
        line(ctx, x, y, x - 6, y + 26, 2, '#adb5bd', 0.6)


def brooklyn(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#8ecae6'), (1, '#ffd6a5')])
    birds(ctx, t, n=4, y0=380, seed=8)
    fill_rrect(ctx, 220, 520, 640, 640, 4, '#9c6644')
    for r in range(5):
        for c in range(5):
            fill_rrect(ctx, 260 + c * 120, 560 + r * 110, 70, 70, 4, '#ffd166' if (r + c + int(t)) % 4 == 0 else '#344e41')
    fill_rrect(ctx, 470, 1020, 140, 140, 4, '#3d2b1f')
    fill_rrect(ctx, 400, 960, 280, 50, 6, '#111')
    text(ctx, '560 STATE ST', 540, 985, 30, GOLD)
    rect(ctx, 0, 1150, W, H - 1150, '#6c757d')
    cars_pass(ctx, t, 1270, n=2, L=240, seed=6)
    pigeons(ctx, t, 1815, n=3, x0=700, dx=60, seed=4)


def mailbox_letter(ctx, x, y, t, tg, appear):
    fill_rrect(ctx, x - 70, y - 160, 140, 200, 30, '#1d3557')
    rect(ctx, x - 50, y - 120, 100, 14, '#111')
    p = clamp((tg - appear) / 1.2)
    fill_rrect(ctx, x - 40 - 200 * (1 - p), y - 200 - 120 * (1 - p), 80, 50, 4, '#fdfaf2', 1 - 0.8 * p)


def bbq(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#ffb703'), (1, '#fb8500')])
    rect(ctx, 0, 1150, W, H - 1150, '#588157')
    fill_ellipse(ctx, 760, 1100, 110, 40, '#111')
    rect(ctx, 650, 1100, 220, 16, '#343a40')
    for k in (-1, 1):
        line(ctx, 760 + k * 70, 1110, 760 + k * 100, 1300, 8, '#343a40')
    for k in range(4):
        y = 1040 - ((t * 60 + k * 70) % 280)
        fill_ellipse(ctx, 760 + 20 * math.sin(t + k), y, 40 + k * 6, 26, '#f8f9fa', 0.35)
    speaker_stack(ctx, 230, 1150, t, h=300)
    for k in range(3):
        text(ctx, '♪', 330 + k * 60, 820 - ((t * 80 + k * 50) % 200), 46, '#fff')


def piano(ctx, x, y, w, t):
    fill_rrect(ctx, x - w / 2, y - 120, w, 160, 10, '#111')
    for k in range(14):
        kx = x - w / 2 + 20 + k * (w - 40) / 14
        rect(ctx, kx, y - 20, (w - 40) / 14 - 4, 60, '#f8f9fa')
        if k % 7 not in (2, 6):
            rect(ctx, kx + (w - 40) / 14 * 0.65, y - 20, 14, 34, '#111')
    line(ctx, x - w / 2 + 30, y + 40, x - w / 2 + 30, y + 200, 10, '#111')
    line(ctx, x + w / 2 - 30, y + 40, x + w / 2 - 30, y + 200, 10, '#111')


def ny_skyline(ctx, t, tint='#14213d'):
    vgrad(ctx, 0, 0, W, H, [(0, '#03045e'), (1, '#000000')])
    night_city(ctx, t, 1150, c=tint, win='#ffd166', seed=21)
    # generic tall art-deco spire
    rect(ctx, 500, 460, 80, 690, tint)
    poly(ctx, [(500, 460), (540, 330), (580, 460)], tint)
    line(ctx, 540, 330, 540, 250, 4, '#adb5bd')
    radial_glow(ctx, 540, 250, 30, RED, 0.6 + 0.4 * math.sin(t * 4))
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')


def ca_beach(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#ff9f1c'), (0.55, '#ffbf69'), (1, '#2ec4b6')])
    fill_ellipse(ctx, 540, 820, 170, 170, '#ffd166')
    for k in range(4):
        y = 900 + k * 40
        rect(ctx, 0, y + 6 * math.sin(t * 2 + k), W, 18, '#2ec4b6', 0.6)
    rect(ctx, 0, 1150, W, H - 1150, '#e9c46a')
    for x in (200, 880):
        line(ctx, x, 1150, x + 30, 700, 16, '#6f4518')
        for k in range(6):
            a = -math.pi / 2 + (k - 2.5) * 0.5 + 0.08 * math.sin(t * 2 + k)
            line(ctx, x + 30, 700, x + 30 + 130 * math.cos(a), 700 + 130 * math.sin(a) + 50, 12, '#2d6a4f')
    lowrider_lane(ctx, t, 1805, n=2, L=280, seed=11)


def us_map(ctx, t, tg, appear):
    fill_rrect(ctx, 150, 620, 780, 440, 20, '#1b263b')
    pts = [(200, 760), (330, 690), (600, 680), (820, 700), (880, 760), (860, 900), (700, 990), (420, 1000), (250, 930)]
    poly(ctx, pts, '#2a9d8f', 0.8)
    fill_ellipse(ctx, 840, 740, 14, 14, NYB)
    text(ctx, 'NY', 840, 700, 30, '#fff')
    fill_ellipse(ctx, 240, 880, 14, 14, CAO)
    text(ctx, 'CA', 240, 840, 30, '#fff')
    p = clamp((tg - appear) / 1.5)
    x = 840 + (240 - 840) * p
    y = 740 + (880 - 740) * p - 120 * math.sin(math.pi * p)
    line(ctx, 840, 740, x, y, 6, GOLD)
    text(ctx, '3,000 MILES', 540, 1020, 36, GOLD)


def laptop(ctx, x, y, s, t, typed):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    fill_rrect(ctx, -200, -150, 400, 260, 12, '#adb5bd')
    fill_rrect(ctx, -185, -135, 370, 230, 6, '#f8f9fa')
    fill_rrect(ctx, -160, -110, 320, 40, 20, '#fff')
    rrect(ctx, -160, -110, 320, 40, 20); ctx.set_line_width(2); col(ctx, '#adb5bd'); ctx.stroke()
    text(ctx, typed, -140, -90, 18, '#111', align='left')
    for k in range(4):
        rect(ctx, -160, -40 + k * 30, 260 - k * 30, 10, '#ced4da')
    fill_rrect(ctx, -230, 110, 460, 24, 6, '#6c757d')
    ctx.restore()


def candy_world(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#ffafcc'), (1, '#cdb4db')])
    for k in range(6):
        x = 180 + k * 145
        y = 760 + 30 * math.sin(t * 2 + k)
        fill_ellipse(ctx, x, y, 50, 50, ['#ff006e', '#ffbe0b', '#3a86ff', '#8338ec', '#06d6a0', '#fb5607'][k])
        for r in range(3):
            ctx.new_path(); ctx.arc(x, y, 12 + r * 12, 0, 2 * math.pi); ctx.set_line_width(4); col(ctx, '#fff', 0.7); ctx.stroke()
        line(ctx, x, y + 50, x, y + 260, 8, '#f8f9fa')
    for k in range(5):
        fill_ellipse(ctx, 200 + k * 170, 560 + 20 * math.sin(t + k), 90, 40, '#fff', 0.8)
    rect(ctx, 0, 1150, W, H - 1150, '#ff8fab')


# ------------------------------------------------------------------ scenes
def s_hook(ctx, t, tg):
    if tg < 15.7:
        london(ctx, t)
        draw_person(ctx, ANGELA, O_ANGELA, 360, 1560, 460, 'r', t, 'write', 'sad', phase=0.2)
        draw_person(ctx, JANET, O_JANET, 640, 1560, 450, 'l', t, 'stand', 'sad', phase=0.5)
        if tg < 3.1:
            label(ctx, 'LONDON', 'FEBRUARY 2009', tg, 0.1, y=620)
        elif tg < 7.6:
            label(ctx, 'TWO BROOKLYN SONGWRITERS', 'FAR FROM HOME · HOMESICK', tg, 3.1, y=620)
        elif tg < 10.7:
            label(ctx, 'A LOVE LETTER', 'TO NEW YORK', tg, 7.6, y=620)
        else:
            stamp(ctx, 'NOBODY WANTED IT', tg, 10.7, y=620, size=74, red=(-1,), until=12.8)
            if tg > 12.8:
                label(ctx, 'A YEAR LATER', 'THE BIGGEST SONG IN AMERICA', tg, 12.8, y=620)
    elif tg < 21.4:
        vgrad(ctx, 0, 0, W, H, [(0, '#14213d'), (1, '#000')])
        rect(ctx, 0, 240, 540, 1600, NYB, 0.25)
        rect(ctx, 540, 240, 540, 1600, CAO, 0.25)
        draw_person(ctx, JAYZ, O_JAYZ, 300, 1560, 480, 'r', t, 'mic', 'happy', phase=0.2)
        draw_person(ctx, KATY, O_KATY, 780, 1560, 450, 'l', t, 'mic', 'happy', phase=0.5)
        stamp(ctx, 'COAST VS COAST', tg, 15.7, y=620, size=80, red=(-1,), until=18.4)
        if tg > 18.4:
            label(ctx, 'NOT WITH GUNS', 'WITH ANTHEMS', tg, 18.4, y=620)
    else:
        london(ctx, t)
        for k in range(3):
            xx = 420 + k * 120 - ((tg * 220) % 120)
            poly(ctx, [(xx, 760), (xx + 60, 720), (xx + 60, 800)], GOLD, 0.9)
        draw_person(ctx, ANGELA, O_ANGELA, 540, 1560, 480, 'front', t, 'write', 'neutral', phase=0.2)
        stamp(ctx, 'BACK TO THAT SONG', tg, 21.4, y=620, size=72, red=(-1,))


def s_writers(ctx, t, tg):
    brooklyn(ctx, t)
    if tg < 35.5:
        draw_person(ctx, ANGELA, O_ANGELA, 260, 1560, 440, 'r', t, 'point', 'happy', talk=True, phase=0.2)
        draw_person(ctx, JANET, O_JANET, 820, 1560, 430, 'l', t, 'clap', 'happy', phase=0.5)
        if tg < 28.3:
            label(ctx, 'THE WRITERS', 'ANGELA HUNTE + JANET SEWELL-ULEPIC', tg, 24.4, y=LY)
        else:
            draw_person(ctx, JAYZ, O_JAYZ, 540, 1150, 260, 'front', t, 'stand', 'neutral', phase=0.4, alpha=0.7)
            label(ctx, 'THE TWIST', 'SAME BUILDING AS JAY-Z', tg, 28.3, y=LY)
    else:
        mailbox_letter(ctx, 760, 1560, t, tg, 35.6)
        draw_person(ctx, ANGELA, O_ANGELA, 360, 1560, 460, 'r', t, 'stand' if tg > 38.7 else 'point', 'sad' if tg > 38.7 else 'happy',
                    phase=0.2)
        if tg < 38.7:
            label(ctx, 'SENT TO ROC NATION', "JAY-Z'S LABEL", tg, 35.6, y=LY)
        elif tg < 40.7:
            stamp(ctx, 'NO THANKS', tg, 38.7, y=LY, size=96, red=(-1,))
        else:
            label(ctx, 'THEY FIGURE', "IT'S OVER", tg, 40.7, y=LY)


def s_bbq(ctx, t, tg):
    if tg < 58.2:
        bbq(ctx, t)
        if tg < 49.4:
            draw_person(ctx, BOSS, O_BOSS, 520, 1560, 520, 'front', t, 'dance', 'happy', phase=0.2)
            label(ctx, 'SUMMER 2009 · A BARBECUE', 'A PUBLISHING BOSS FALLS IN LOVE', tg, 42.2, y=LY)
        else:
            studio(ctx, t)
            draw_person(ctx, JAYZ, O_JAYZ, 540, 1560, 540, 'front', t, 'cheer_one' if tg < 54.3 else 'write', 'happy', phase=0.2)
            if tg < 54.3:
                stamp(ctx, 'JAY-Z SAYS YES', tg, 49.4, y=LY, size=84, red=(-1,))
            else:
                label(ctx, 'KEEPS THE HOOK', 'WRITES BRAND NEW VERSES', tg, 54.3, y=LY)
    else:
        studio(ctx, t)
        if tg < 65.0:
            draw_person(ctx, JAYZ, O_JAYZ, 330, 1560, 500, 'r', t, 'shrug', 'neutral', phase=0.2)
            draw_person(ctx, MJB, O_MJB, 780, 1560, 440, 'l', t, 'stand', 'neutral', phase=0.5, alpha=0.9)
            if tg < 60.7:
                stamp(ctx, 'WHO SINGS IT?', tg, 58.3, y=LY, size=76, red=(-1,))
            else:
                label(ctx, 'ALMOST: MARY J. BLIGE', '"TWO SECONDS AWAY"', tg, 60.7, y=LY)
        else:
            piano(ctx, 720, 1250, 380, t)
            draw_person(ctx, ALICIA, O_ALICIA, 720, 1560, 460, 'front', t, 'stand', 'happy', phase=0.5)
            draw_person(ctx, JAYZ, O_JAYZ, 280, 1560, 480, 'r', t, 'point', 'happy', phase=0.2)
            for k in range(3):
                text(ctx, '♪', 640 + k * 70, 1000 - ((t * 80 + k * 50) % 200), 46, '#fff')
            label(ctx, 'HE HEARS THE PIANO', 'AND THINKS OF ALICIA KEYS', tg, 65.0, y=LY)


def s_empire(ctx, t, tg):
    if tg < 81.0:
        studio(ctx, t)
        draw_person(ctx, ALICIA, O_ALICIA, 540, 1560, 520, 'front', t, 'mic', 'sad' if tg < 75.0 else 'happy', talk=True, phase=0.2)
        if tg < 75.0:
            for k in range(3):
                fill_ellipse(ctx, 620 + k * 30, 1080 - ((t * 40 + k * 30) % 120), 10, 10, '#caf0f8', 0.8)
            label(ctx, 'ALICIA WAS SICK', "JAY-Z WASN'T SATISFIED", tg, 70.4, y=LY)
        elif tg < 78.1:
            label(ctx, 'SHE CAME BACK', 'AND SANG IT AGAIN', tg, 75.0, y=LY)
        else:
            stamp(ctx, 'THE VERSION WE KNOW', tg, 78.1, y=LY, size=66, red=(-1,))
    elif tg < 98.9:
        ny_skyline(ctx, t)
        cars_pass(ctx, t, 1270, n=3, L=240, seed=14, kinds=('sedan', 'sedan', 'cadillac', 'sedan'))
        if tg < 90.0:
            draw_person(ctx, JAYZ, O_JAYZ, 360, 1560, 500, 'r', t, 'mic', 'happy', talk=True, phase=0.2)
            draw_person(ctx, ALICIA, O_ALICIA, 760, 1560, 450, 'l', t, 'mic', 'happy', talk=True, phase=0.5)
            if tg < 83.4:
                label(ctx, '"EMPIRE STATE OF MIND"', 'JAY-Z + ALICIA KEYS · 2009', tg, 81.0, y=LY)
            else:
                label(ctx, 'THE CITY, NAME BY NAME', 'THE KNICKS · THE BLOCKS · STATE STREET', tg, 83.4, y=LY)
        else:
            chart_board(ctx, 540, 640, t, ['EMPIRE STATE OF MIND', '· · ·', '· · ·'], hi=0)
            draw_person(ctx, JAYZ, O_JAYZ, 540, 1560, 440, 'front', t, 'victory', 'happy', phase=0.2)
            if tg < 93.3:
                label(ctx, '#1 FOR 5 WEEKS', '', tg, 90.0, y=LY)
            elif tg < 96.2:
                label(ctx, "JAY-Z'S FIRST #1", 'AS THE LEAD ARTIST', tg, 93.3, y=LY)
            else:
                label(ctx, 'THE LAST #1 HIT', 'OF THE 2000s', tg, 96.2, y=LY)
    else:
        stadium(ctx, t, glow=NYB)
        fill_rrect(ctx, 240, 560, 600, 320, 14, '#111')
        ctx.save(); rrect(ctx, 255, 575, 570, 290, 8); ctx.clip()
        night_city(ctx, t, 865, c='#1d3557', win='#ffd166', seed=22)
        ctx.restore()
        draw_person(ctx, JAYZ, O_JAYZ, 420, 1150, 360, 'front', t, 'mic', 'happy', talk=True, phase=0.2)
        draw_person(ctx, ALICIA, O_ALICIA, 660, 1150, 340, 'front', t, 'mic', 'happy', talk=True, phase=0.5)
        crowd_backs(ctx, t, 33, acts=('hands_up', 'cheer'))
        if tg < 101.0:
            for k in range(2):
                gramophone(ctx, 420 + k * 240, 1000, 0.6, t, k)
            label(ctx, '2 GRAMMYS', '', tg, 98.9, y=LY)
        else:
            label(ctx, 'EVERY SHOW', 'THE SCREEN FILLS WITH NEW YORK', tg, 101.0, y=LY)


def s_katy(ctx, t, tg):
    if tg < 109.7:
        vgrad(ctx, 0, 0, W, H, [(0, '#14213d'), (1, '#000')])
        us_map(ctx, t, tg, 105.8)
        draw_person(ctx, KATY, O_KATY, 540, 1560, 380, 'front', t, 'stand', 'neutral', phase=0.2)
        label(ctx, '3,000 MILES AWAY', 'SOMEONE WAS LISTENING', tg, 105.8, y=LY)
    elif tg < 120.4:
        vgrad(ctx, 0, 0, W, H, [(0, '#0b132b'), (1, '#000000')])
        night_city(ctx, t, 1150, c='#3c096c', win='#ffd166', seed=31)
        rect(ctx, 0, 1150, W, H - 1150, '#2b2b2b')
        draw_car(ctx, 540, 1450, 560, '#111', facing=1, t=t, kind='cadillac', speed=200,
                 occupants=((KATY, O_KATY, 0.55, 'r', 'happy'),))
        if tg < 114.0:
            label(ctx, 'MARCH 2010', 'HOME FROM AN OSCAR PARTY', tg, 109.8, y=LY)
        else:
            big_phone(ctx, 540, 800, 0.9, t, 'ONE MORE SONG', 'TEXT TO HER LABEL')
            label(ctx, '"THE ALBUM ISN\'T FINISHED"', 'A SONG ABOUT CALIFORNIA', tg, 114.0, y=LY)
    else:
        ca_beach(ctx, t)
        draw_person(ctx, KATY, O_KATY, 540, 1560, 500, 'front', t, 'point', 'happy', talk=True, phase=0.2)
        if tg < 124.8:
            label(ctx, 'HER WORDS', 'AN ANSWER TO "EMPIRE STATE OF MIND"', tg, 120.4, y=LY)
        else:
            stamp(ctx, 'CALI NEEDS ONE', tg, 124.8, y=LY, size=72, red=(-1,))


def s_snoop(ctx, t, tg):
    if tg < 135.4:
        studio(ctx, t)
        laptop(ctx, 540, 820, 1.1, t, 'west coast rappers' if tg > 132.1 else '')
        draw_person(ctx, KATY, O_KATY, 540, 1560, 460, 'back', t, 'desk', 'neutral', phase=0.2)
        if tg < 132.1:
            label(ctx, 'A CALIFORNIA ANTHEM', 'NEEDS A CALIFORNIA RAPPER', tg, 128.5, y=LY)
        else:
            label(ctx, 'SHE LOOKED IT UP', 'ON WIKIPEDIA', tg, 132.1, y=LY)
    elif tg < 145.4:
        ca_beach(ctx, t)
        draw_person(ctx, SNOOP, O_SNOOP, 360, 1560, 560, 'r', t, 'mic', 'happy', talk=True, phase=0.2)
        draw_person(ctx, KATY, O_KATY, 760, 1560, 460, 'l', t, 'dance', 'happy', phase=0.5)
        if tg < 141.3:
            label(ctx, 'SNOOP DOGG', 'LONG BEACH, CALIFORNIA', tg, 135.5, y=LY)
        else:
            stamp(ctx, 'CALIFORNIA GURLS', tg, 141.3, y=LY, size=62, red=(-1,), until=143.2)
            if tg > 143.2:
                label(ctx, 'SPELLED WITH A "U"', 'G · U · R · L · S', tg, 143.2, y=LY)
    else:
        ca_beach(ctx, t)
        fill_rrect(ctx, 600, 640, 300, 380, 8, '#f8f9fa')
        for k in range(6):
            rect(ctx, 630, 700 + k * 45, 240 - (k % 3) * 40, 10, '#adb5bd')
        text(ctx, 'LEGAL', 750, 990, 34, RED)
        # surfboard
        ctx.save(); ctx.translate(300, 1200); ctx.rotate(-0.3)
        fill_ellipse(ctx, 0, 0, 40, 220, '#fb5607'); rect(ctx, -4, -200, 8, 400, '#fff', 0.8)
        ctx.restore()
        label(ctx, 'THE BEACH BOYS\' PUBLISHER', 'ALLEGEDLY THREATENED TO SUE', tg, 145.5, y=LY)


def s_release(ctx, t, tg):
    if tg < 164.1:
        if tg < 157.9:
            vgrad(ctx, 0, 0, W, H, [(0, '#0b132b'), (1, '#000000')])
            rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
            big_phone(ctx, 540, 820, 1.2, t, 'LEAKED!', 'ONLINE · EARLY')
            draw_person(ctx, KATY, O_KATY, 260, 1560, 420, 'r', t, 'shrug', 'worried', phase=0.2)
            label(ctx, 'MAY 2010 · IT LEAKS', 'RELEASED WEEKS EARLY', tg, 151.3, y=LY)
        else:
            ca_beach(ctx, t)
            chart_board(ctx, 540, 640, t, ['CALIFORNIA GURLS', '· · ·', '· · ·'], hi=0)
            draw_person(ctx, KATY, O_KATY, 380, 1560, 420, 'front', t, 'victory', 'happy', phase=0.2)
            draw_person(ctx, SNOOP, O_SNOOP, 700, 1560, 480, 'front', t, 'cheer_one', 'happy', phase=0.5)
            label(ctx, '#1 FOR 6 WEEKS', 'ONE MORE THAN NEW YORK', tg, 158.0, y=LY)
    elif tg < 173.8:
        candy_world(ctx, t)
        draw_person(ctx, KATY, O_KATY, 330, 1560, 460, 'r', t, 'dance', 'happy', phase=0.2)
        draw_person(ctx, SNOOP, O_SNOOP, 760, 1560, 520, 'l', t, 'stand', 'happy', phase=0.5)
        # candy crown
        poly(ctx, [(700, 1010), (720, 960), (745, 1000), (760, 950), (775, 1000), (800, 960), (820, 1010)], GOLD)
        if tg < 167.7:
            label(ctx, "KATY'S 2ND #1", "SNOOP'S 3RD", tg, 164.1, y=LY)
        else:
            label(ctx, '"CANDYFORNIA"', 'SNOOP = THE CANDY KING', tg, 167.7, y=LY)
    else:
        ca_beach(ctx, t)
        draw_person(ctx, KATY, O_KATY, 380, 1560, 440, 'front', t, 'dance', 'happy', phase=0.2)
        draw_person(ctx, SNOOP, O_SNOOP, 700, 1560, 500, 'front', t, 'dance', 'happy', phase=0.5)
        label(ctx, 'BILLBOARD: #1', 'GREATEST SUMMER SONGS OF ALL TIME', tg, 173.9, y=LY)


def s_whowon(ctx, t, tg):
    if tg < 194.8:
        vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000000')])
        rect(ctx, 0, 240, 540, 1600, NYB, 0.18)
        rect(ctx, 540, 240, 540, 1600, CAO, 0.18)
        rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
        if tg < 182.5:
            draw_person(ctx, JAYZ, O_JAYZ, 300, 1560, 480, 'r', t, 'shrug', 'neutral', phase=0.2)
            draw_person(ctx, KATY, O_KATY, 780, 1560, 440, 'l', t, 'shrug', 'neutral', phase=0.5)
            stamp(ctx, 'WHO WON?', tg, 179.9, y=LY, size=96, red=(-1,))
        else:
            scoreboard(ctx, t, tg, [('GRAMMYS', 'NY 2 · CA 0'), ('WEEKS AT #1', 'NY 5 · CA 6'), ('DIAMOND', 'BOTH')],
                       [182.6, 186.4, 190.5])
            draw_person(ctx, JAYZ, O_JAYZ, 300, 1560, 380, 'front', t, 'cheer_one' if tg < 186.4 else 'clap', 'happy', phase=0.2)
            draw_person(ctx, KATY, O_KATY, 780, 1560, 360, 'front', t, 'cheer_one' if tg > 186.4 else 'clap', 'happy', phase=0.5)
    else:
        london(ctx, t)
        for k in range(0, H, 9):
            rect(ctx, 0, k, W, 2, '#000', 0.08)
        draw_person(ctx, ANGELA, O_ANGELA, 360, 1560, 460, 'r', t, 'write', 'happy', phase=0.2)
        draw_person(ctx, JANET, O_JANET, 640, 1560, 450, 'l', t, 'clap', 'happy', phase=0.5)
        if tg < 197.6:
            label(ctx, 'REMEMBER LONDON?', 'TWO HOMESICK SONGWRITERS', tg, 194.9, y=LY)
        else:
            stamp(ctx, 'BOTH COASTS SING', tg, 197.6, y=LY, size=76, red=(-1,))


def s_outro(ctx, t, tg):
    stage_rig(ctx, t)
    outro_lines(ctx, t, GOLD, RED)
    lowrider_hop(ctx, 540, 1600, 320, '#111111', t, facing=1, period=1.4)


SLIDES = [
    dict(name='01_london', title='LONDON, 2009', start=0.0, end=24.3, fn=s_hook, trivia=True),
    dict(name='02_the_writers', title='THE WRITERS', start=24.3, end=42.1, fn=s_writers),
    dict(name='03_the_hook', title='THE HOOK', start=42.1, end=70.2, fn=s_bbq),
    dict(name='04_empire', title='EMPIRE STATE', start=70.2, end=105.6, fn=s_empire),
    dict(name='05_the_answer', title='THE ANSWER', start=105.6, end=128.3, fn=s_katy),
    dict(name='06_west_coast', title='WEST COAST', start=128.3, end=151.1, fn=s_snoop),
    dict(name='07_summer_2010', title='SUMMER 2010', start=151.1, end=179.7, fn=s_release),
    dict(name='08_who_won', title='WHO WON?', start=179.7, end=202.3, fn=s_whowon),
    dict(name='09_stay_tuned', title='STAY TUNED', start=202.3, end=206.15, fn=s_outro),
]
