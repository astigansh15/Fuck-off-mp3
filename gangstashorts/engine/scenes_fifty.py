"""Scenes for: Every 50 Cent beef (long-form, ~5:24)."""
from batch2_common import *
from scenes_nwa import label, stamp, night_city, museum, counter, ban_sign, police_lights, bench, courtroom_bg

PREFIX = 'gangstashorts_fifty_beefs'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#f2c14e', red='#e63946', black='#0b0b0b')
RED = '#e63946'
GOLD = '#f2c14e'

FIFTY = Person('#4f2c1d', 'buzz', '#0d0907', facial='goatee', build=1.35, heritage='black')
JA = Person('#6b3e26', 'buzz', '#0d0907', facial='goatee', build=1.05, heritage='black')
EM = Person('#f1c27d', 'buzz', '#d9b45a', build=1.0, heritage='white')
DRE = Person('#4f2c1d', 'short', '#0d0907', facial='goatee', build=1.2, heritage='black')
FATJOE = Person('#c68642', 'short', '#141010', facial='goatee', build=1.9, heritage='latino')
GAME = Person('#6b3e26', 'cornrows', '#0d0907', facial='beard', build=1.2, heritage='black')
KANYE = Person('#5a3424', 'short', '#0d0907', facial='beard', build=1.05, heritage='black')
ROSS = Person('#4f2c1d', 'bald', '#0d0907', facial='beard', build=1.8, heritage='black')
CAM = Person('#6b3e26', 'cornrows', '#0d0907', build=1.0, heritage='black')
FLOYD = Person('#5a3424', 'bald', '#0d0907', build=0.95, heritage='black')
JAYZ = Person('#5a3424', 'edgeup', '#0d0907', build=1.0, heritage='black')
DIDDY = Person('#4f2c1d', 'bald', '#0d0907', facial='goatee', build=1.05, heritage='black')
DJ = Person('#c68642', 'short', '#141010', build=1.1)
SHADOW = Person('#1a1a1a', 'short', '#0a0a0a', build=1.2)

O_FIFTY = O_(shirt='#111111', pants='#2b2d42', shoes='#fff', tag='50 CENT', chain='silver', fit='baggy', tex={'pants': 'denim'})
O_JA = O_(shirt='#7a1f2b', pants='#111', shoes='#fff', tag='JA RULE', chain='gold', fit='baggy')
O_EM = O_(shirt='#f1faee', jacket='#1d1d1d', pants='#3d5a80', shoes='#fff', tag='EMINEM', fit='baggy', tex={'pants': 'denim'})
O_DRE = O_(shirt='#111111', pants='#1d1d1d', shoes='#fff', tag='DR. DRE', fit='baggy')
O_FATJOE = O_(shirt='#1d3557', pants='#111', shoes='#fff', tag='FAT JOE', chain='gold', fit='baggy')
O_GAME = O_(shirt='#e63946', pants='#1d3557', shoes='#fff', tag='THE GAME', fit='baggy', tex={'pants': 'denim'})
O_KANYE = O_(shirt='#f1faee', jacket='#7a5c3a', pants='#2b2d42', shoes='#fff', tag='KANYE', acc=('shades',))
O_ROSS = O_(shirt='#111111', pants='#111', shoes='#111', tag='RICK ROSS', chain='gold', fit='baggy', acc=('shades',))
O_CAM = O_(shirt='#ff8fab', jacket='#ff8fab', pants='#ff8fab', shoes='#fff', tag="CAM'RON", fit='baggy')
O_FLOYD = O_(shirt='#f1faee', pants='#111', shoes='#fff', tag='FLOYD', chain='gold')
O_JAYZ = O_(shirt='#2b2d42', pants='#111', shoes='#fff', tag='JAY-Z')
O_DIDDY = O_(shirt='#f1faee', jacket='#111', pants='#111', shoes='#111', tag='DIDDY', acc=('shades',))
O_DJ = O_(shirt='#3a86ff', pants='#111', shoes='#fff', tag='RADIO HOST', fit='regular')
O_SHADOW = O_(shirt='#111111', pants='#111111', shoes='#111', fit='baggy')
O_COP = police_uniform()
O_CO = O_(shirt='#6c757d', pants='#343a40', shoes='#111', hat=('police', '#343a40'), tag='CORRECTIONS', collar=True, sleeves='long',
          acc=('duty_belt', 'badge'))


def arena(ctx, t, empty_front=True):
    stage_rig(ctx, t, floor=1000)
    for r in range(5):
        for c in range(8):
            y = 1180 + r * 90
            x = 200 + c * 95
            empty = empty_front and r < 2
            fill_rrect(ctx, x, y, 70, 60, 10, '#7a1f2b' if not empty else '#b5838d')
            if not empty:
                P, O = crowd_person(random.Random(r * 10 + c))
                draw_person(ctx, P, O, x + 35, y + 60, 150, 'back', t, 'cheer' if (r + c) % 3 else 'clap', 'happy',
                            phase=r + c, upper_only=True)


def phone_deal(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    fill_rrect(ctx, -90, -170, 180, 340, 22, '#111')
    fill_rrect(ctx, -78, -150, 156, 300, 12, '#f1faee')
    fill_rrect(ctx, -60, -120, 120, 60, 8, '#2a9d8f')
    text(ctx, 'DEAL!', 0, -90, 28, '#fff')
    text(ctx, '200', 0, -20, 44, '#111')
    text(ctx, 'TICKETS', 0, 20, 22, '#111')
    text(ctx, '≈ $3,000', 0, 70, 30, RED)
    ctx.restore()


def street(ctx, t, seed=1, day=False):
    if day:
        vgrad(ctx, 0, 0, W, 1150, [(0, '#8ecae6'), (1, '#ffd6a5')])
        birds(ctx, t, n=5, y0=400, seed=seed)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#0b132b'), (1, '#000000')])
    night_city(ctx, t, 1150, c='#14213d' if not day else '#6c757d', win='#ffd166', seed=seed)
    rect(ctx, 0, 1150, W, H - 1150, '#2b2b2b')
    rect(ctx, 0, 1190, W, 6, '#ffd166', 0.6)
    cars_pass(ctx, t, 1270, n=2, L=260, seed=seed)
    pigeons(ctx, t, 1815, n=3, x0=650, dx=60, seed=seed)


def radio_studio(ctx, t):
    studio_gear(ctx, t)
    fill_rrect(ctx, 380, 420, 320, 70, 10, '#111')
    on = int(t * 2) % 2
    text(ctx, 'ON AIR', 540, 455, 38, RED if on else '#5a1a1a')


def potato(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y + 8 * math.sin(t * 4)); ctx.scale(s, s)
    fill_ellipse(ctx, 0, 0, 110, 150, '#c68642')
    fill_ellipse(ctx, -38, -40, 20, 24, '#fff'); fill_ellipse(ctx, 38, -40, 20, 24, '#fff')
    fill_ellipse(ctx, -38, -36, 9, 9, '#111'); fill_ellipse(ctx, 38, -36, 9, 9, '#111')
    fill_ellipse(ctx, 0, 10, 22, 16, RED)
    fill_rrect(ctx, -40, 50, 80, 22, 10, '#ff8fab')
    for k in (-1, 1):
        fill_ellipse(ctx, k * 112, 0, 18, 34, '#ff8fab')
    fill_rrect(ctx, -70, -175, 140, 30, 6, '#111'); fill_rrect(ctx, -45, -230, 90, 60, 6, '#111')
    ctx.restore()


def hospital(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#caf0f8'), (1, '#90e0ef')])
    rect(ctx, 0, 1150, W, H - 1150, '#e9ecef')
    fill_rrect(ctx, 230, 1080, 560, 120, 16, '#f8f9fa')
    rect(ctx, 230, 1060, 40, 260, '#adb5bd'); rect(ctx, 750, 1060, 40, 260, '#adb5bd')
    fill_rrect(ctx, 760, 700, 140, 110, 10, '#111')
    ctx.move_to(770, 760)
    for i in range(30):
        y = 760 + (-40 if i % 10 == 5 else 0)
        ctx.line_to(770 + i * 4, y + 6 * math.sin(t * 8 + i))
    ctx.set_line_width(3); col(ctx, '#06d6a0'); ctx.stroke()
    line(ctx, 700, 520, 700, 1050, 6, '#adb5bd')
    fill_rrect(ctx, 660, 520, 80, 110, 14, '#e0fbfc', 0.8)


# ------------------------------------------------------------------ scenes
def s_hook(ctx, t, tg):
    arena(ctx, t, empty_front=True)
    if tg < 7.2:
        draw_person(ctx, JA, O_JA, 540, 1000, 380, 'front', t, 'mic', 'talk', talk=True, phase=0.2)
        label(ctx, 'ARLINGTON, TEXAS', 'OCTOBER 2018', tg, 0.2, y=620, until=4.8)
        if tg > 4.9:
            label(ctx, 'THE FRONT ROWS', 'ABOUT TO SIT EMPTY', tg, 4.9, y=620)
    elif tg < 19.9:
        phone_deal(ctx, 540, 760, 1.2, t)
        draw_person(ctx, FIFTY, O_FIFTY, 260, 1560, 520, 'r', t, 'phone', 'happy', talk=tg > 15, phase=0.2)
        label(ctx, '50 CENT BOUGHT THEM', 'DISCOUNTED · ON A DEAL SITE', tg, 7.3, y=620, until=14.9)
        if tg > 15.0:
            label(ctx, 'HIS WORDS', 'HE WANTED JA RULE TO SEE EMPTY SEATS', tg, 15.0, y=620)
    elif tg < 26.9:
        draw_person(ctx, FIFTY, O_FIFTY, 540, 1560, 560, 'front', t, 'cheer', 'happy', phase=0.2)
        if tg < 22.7:
            stamp(ctx, 'THAT\'S A LIFESTYLE', tg, 19.9, y=620, size=74, red=(-1,))
        else:
            stamp(ctx, 'BEEF → BUSINESS', tg, 22.7, y=620, size=84, red=(-1,))
    else:
        for k in range(3):
            x = 420 + k * 120 - ((tg * 220) % 120)
            poly(ctx, [(x, 760), (x + 60, 720), (x + 60, 800)], GOLD, 0.9)
        stamp(ctx, 'BACK TO 1999', tg, 26.9, y=620, size=96, red=(-1,))


def s_rob(ctx, t, tg):
    street(ctx, t, seed=3, day=True)
    if tg < 42.8:
        draw_car(ctx, 700, 1450, 380, '#264653', facing=-1, t=t, kind='sedan', speed=0)
        draw_person(ctx, FIFTY, O_FIFTY, 330, 1560, 520, 'r', t, 'write', 'serious', phase=0.2)
        label(ctx, 'QUEENS, NEW YORK', 'CURTIS JACKSON · 1999', tg, 30.6, y=470, until=36.9)
        if tg > 37.0:
            vinyl45(ctx, 760, 760, 120, t, label=GOLD, txt='')
            label(ctx, '"HOW TO ROB"', 'WRITTEN IN A HALF-HOUR CAR RIDE', tg, 37.1, y=470)
    else:
        for k, (P, O, tag) in enumerate(((JAYZ, O_JAYZ, None), (SHADOW, O_(shirt='#ffbe0b', pants='#111', shoes='#fff', tag='WU-TANG'), None),
                                         (SHADOW, O_(shirt='#3a86ff', pants='#111', shoes='#fff', tag='BIG PUN'), None))):
            draw_person(ctx, P if k == 0 else Person(['#5a3424', '#6b3e26', '#c68642'][k], 'short', '#111', build=1.2 + 0.3 * (k == 2)), O,
                        260 + k * 270, 1560, 500, 'front', t, 'point', 'angry', talk=True, phase=k * 0.4)
        if tg < 49.8:
            label(ctx, 'THE INDUSTRY ANSWERS', 'JAY-Z, WU-TANG, BIG PUN AND MORE', tg, 42.9, y=470)
        elif tg < 53.8:
            stamp(ctx, 'NOW EVERYBODY KNOWS', tg, 49.9, y=470, size=70, red=(-1,))
        else:
            stamp(ctx, 'AT A PRICE', tg, 53.9, y=470, size=90, red=(-1,))


def s_stab(ctx, t, tg):
    studio_gear(ctx, t)
    if tg < 73.5:
        draw_person(ctx, FIFTY, O_FIFTY, 360, 1560, 540, 'r', t, 'push' if tg < 65.5 else 'clutch', 'angry' if tg < 65.5 else 'pain',
                    phase=0.2)
        for k, x in enumerate((640, 780)):
            draw_person(ctx, SHADOW, O_(shirt='#7a1f2b', pants='#111', shoes='#111', tag='MURDER INC.'), x, 1560, 520, 'l', t, 'push',
                        'angry', phase=k)
        if tg < 65.5:
            label(ctx, 'MARCH 2000', 'THE HIT FACTORY STUDIO, NEW YORK', tg, 57.4, y=470)
        elif tg < 68.6:
            label(ctx, 'STABBED', '3 STITCHES', tg, 65.6, y=470)
        else:
            label(ctx, 'BLACK CHILD LATER SAID HE DID IT', 'CLAIMED SELF-DEFENSE', tg, 68.7, y=470)
    elif tg < 84.1:
        draw_person(ctx, FIFTY, O_FIFTY, 330, 1560, 520, 'r', t, 'idle_talk', 'angry', talk=True, phase=0.2)
        draw_person(ctx, JA, O_JA, 750, 1560, 500, 'l', t, 'idle_talk', 'angry', talk=True, phase=0.5)
        fill_rrect(ctx, 190, 560, 330, 150, 20, '#fff')
        text(ctx, '50: "HE BLAMED ME', 355, 610, 22, '#111'); text(ctx, 'FOR A ROBBERY"', 355, 650, 22, '#111')
        fill_rrect(ctx, 560, 760, 330, 150, 20, '#fff')
        text(ctx, 'JA: "HE WAS', 725, 810, 22, '#111'); text(ctx, 'JEALOUS"', 725, 850, 22, '#111')
        label(ctx, 'HOW DID IT START?', 'DEPENDS WHO YOU ASK', tg, 73.6, y=470)
    else:
        draw_person(ctx, FIFTY, O_FIFTY, 540, 1560, 540, 'front', t, 'stand', 'worried', phase=0.2)
        stamp(ctx, 'IT GOT WORSE', tg, 84.2, y=470, size=96, red=(-1,))


def s_nine(ctx, t, tg):
    if tg < 104.8:
        street(ctx, t, seed=9)
        fill_rrect(ctx, 600, 820, 300, 330, 6, '#6c584c')
        poly(ctx, [(580, 820), (750, 720), (920, 820)], '#3d2b1f')
        fill_rrect(ctx, 720, 1000, 60, 150, 4, '#2b1a10')
        draw_car(ctx, 380, 1330, 380, '#e9ecef', facing=1, t=t, kind='sedan', speed=0)
        label(ctx, 'MAY 24, 2000', 'SOUTH JAMAICA, QUEENS', tg, 87.6, y=470, until=94.8)
        if tg > 94.9:
            fl = (int(t * 6) % 3 == 0) and tg < 99.4
            if fl:
                rect(ctx, 0, 0, W, H, '#ffffff', 0.25)
            counter(ctx, '{} SHOTS', min(9, int((tg - 94.9) * 3) + 1), 540, 470, 90, c=RED)
        if tg > 99.4:
            draw_person(ctx, FIFTY, O_FIFTY, 540, 1600, 520, 'front', t, 'stand', 'pain', phase=0.2, alpha=0.95)
            for (dx, dy) in ((-120, -300), (-90, -230), (60, -230), (-40, -150), (40, -150), (-30, -60), (30, -60), (0, -330), (20, -400)):
                fill_ellipse(ctx, 540 + dx * 0.9, 1600 + dy * 1.2, 12, 12, RED, 0.9)
            label(ctx, 'HAND · ARM · HIP · LEGS', 'CHEST · FACE', tg, 99.5, y=640)
    else:
        hospital(ctx, t)
        draw_person(ctx, FIFTY, O_(shirt='#a8dadc', pants='#a8dadc', shoes='#fff', tag='50 CENT'), 470, 1150, 380, 'front', t, 'slump',
                    'pain', phase=0.2, upper_only=True)
        if tg < 109.1:
            label(ctx, '13 DAYS IN THE HOSPITAL', 'WEEKS ON A WALKER', tg, 104.9, y=470)
        elif tg < 113.1:
            label(ctx, 'THE MAN ACCUSED OF SHOOTING HIM', 'KILLED 3 WEEKS LATER', tg, 109.2, y=470)
        elif tg < 117.3:
            fill_rrect(ctx, 240, 1300, 280, 220, 6, '#fdfaf2')
            text(ctx, 'CONTRACT', 380, 1340, 26, '#111')
            line(ctx, 250, 1310, 510, 1510, 8, RED)
            label(ctx, 'COLUMBIA DROPS HIM', 'HIS ALBUM IS CANCELED', tg, 113.2, y=470)
        else:
            stamp(ctx, 'A PURPOSE', tg, 117.4, y=470, size=100, red=(-1,))


def s_comeback(ctx, t, tg):
    if tg < 125.9:
        street(ctx, t, seed=12)
        for k in range(6):
            fill_rrect(ctx, 260 + k * 90, 1180 - 30 * math.sin(t * 3 + k), 70, 50, 6, ['#111', '#e63946', '#f1faee'][k % 3])
        draw_person(ctx, FIFTY, O_FIFTY, 540, 1560, 540, 'front', t, 'sign', 'serious', sign_text='MIXTAPES', phase=0.2)
        label(ctx, 'BACK TO THE STREETS', 'WITH MIXTAPES', tg, 122.6, y=470)
    elif tg < 137.7:
        studio_gear(ctx, t)
        if tg < 130.6:
            draw_person(ctx, EM, O_EM, 540, 1560, 540, 'front', t, 'desk', 'shock', phase=0.2)
            label(ctx, 'DETROIT · 2002', 'EMINEM HEARS A MIXTAPE', tg, 126.0, y=470)
        else:
            for k, (P, O, x) in enumerate(((EM, O_EM, 300), (FIFTY, O_FIFTY, 540), (DRE, O_DRE, 780))):
                draw_person(ctx, P, O, x, 1560, 500, 'front', t, 'cheer_one' if k == 1 else 'clap', 'happy', phase=k * 0.4)
            if tg < 132.4:
                label(ctx, 'SIGNED', 'EMINEM + DR. DRE', tg, 130.7, y=470)
            else:
                vinyl45(ctx, 540, 720, 120, t, label='#c0c0c0', txt='')
                label(ctx, 'GET RICH OR DIE TRYIN\'', '2003 · #1 ALBUM', tg, 132.5, y=470)
    else:
        stage_rig(ctx, t)
        draw_person(ctx, FIFTY, O_FIFTY, 540, 1150, 460, 'front', t, 'mic', 'happy', talk=True, phase=0.2)
        crowd_backs(ctx, t, 61, acts=('hands_up', 'cheer'))
        if tg < 140.2:
            label(ctx, '"IN DA CLUB"', 'EVERYWHERE', tg, 137.8, y=470)
        elif tg < 144.8:
            stamp(ctx, 'A PLATFORM', tg, 140.3, y=470, size=96, red=(-1,))
        else:
            label(ctx, 'JA RULE + IRV GOTTI LATER ADMITTED', 'THE FEUD TOOK A TOLL ON JA', tg, 144.9, y=470)


def s_fatjoe(ctx, t, tg):
    stage_rig(ctx, t)
    crowd_backs(ctx, t, 71, acts=('cheer', 'clap'))
    if tg < 157.2:
        draw_person(ctx, FIFTY, O_FIFTY, 320, 1150, 440, 'r', t, 'point', 'angry', talk=True, phase=0.2)
        draw_person(ctx, FATJOE, O_FATJOE, 760, 1150, 440, 'l', t, 'stand', 'serious', phase=0.5)
        draw_person(ctx, JA, O_JA, 900, 1150, 360, 'l', t, 'stand', 'serious', phase=0.7, alpha=0.7)
        label(ctx, 'FAT JOE', 'WORKED WITH JA RULE', tg, 151.2, y=470)
    elif tg < 169.2:
        draw_person(ctx, FATJOE if tg < 165.5 else FIFTY, O_FATJOE if tg < 165.5 else O_FIFTY, 540, 1150, 460, 'front', t, 'mic', 'happy',
                    talk=True, phase=0.2)
        if tg < 165.5:
            label(ctx, '2005 MTV VMAs', 'FAT JOE JOKES ABOUT "POLICE PROTECTION"', tg, 157.3, y=470)
        else:
            label(ctx, 'LATER THAT NIGHT', '50 FIRES BACK ON THE SAME STAGE', tg, 165.6, y=470)
    elif tg < 174.2:
        fill_ellipse(ctx, 540, 760, 160, 70, '#f1faee')
        fill_rrect(ctx, 400, 700, 120, 80, 30, '#f1faee')
        rect(ctx, 380, 800, 320, 26, '#e63946')
        ban_sign(ctx, 540, 760, 150, tg, 169.4)
        label(ctx, 'A BIG SNEAKER DEAL', 'REPORTEDLY LOST OVER THE DRAMA', tg, 169.3, y=470)
    else:
        for k in range(3):
            x = 340 + k * 200
            rect(ctx, x - 14, 640, 28, 140, '#fdfaf2')
            fill_ellipse(ctx, x, 625 + 4 * math.sin(t * 5 + k), 10, 20, '#ffb703')
        draw_person(ctx, FIFTY, O_FIFTY, 400, 1150, 440, 'r', t, 'push', 'happy', phase=0.2)
        draw_person(ctx, FATJOE, O_FATJOE, 680, 1150, 440, 'l', t, 'push', 'happy', phase=0.5)
        if tg < 181.0:
            label(ctx, '2012 · PEACE', 'AT A MEMORIAL FOR CHRIS LIGHTY', tg, 174.3, y=470)
        else:
            stamp(ctx, 'CLOSE FRIENDS', tg, 181.1, y=470, size=90, red=(-1,))


def s_game(ctx, t, tg):
    if tg < 200.5:
        radio_studio(ctx, t)
        draw_person(ctx, DJ, O_DJ, 300, 1150, 420, 'r', t, 'desk', 'shock', phase=0.2)
        draw_person(ctx, FIFTY, O_FIFTY, 700, 1150, 460, 'l', t, 'idle_talk', 'angry', talk=True, phase=0.4)
        if tg < 189.7:
            draw_person(ctx, GAME, O_GAME, 880, 1560, 420, 'l', t, 'stand', 'happy', phase=0.6, alpha=0.8)
            label(ctx, 'THE GAME', "SIGNED THROUGH 50'S LABEL AND DR. DRE'S", tg, 183.6, y=470)
        elif tg < 194.5:
            label(ctx, '50: "I WROTE 6 SONGS"', 'ON HIS DEBUT · THE GAME DENIED IT', tg, 189.8, y=470)
        else:
            label(ctx, '2005 · LIVE ON HOT 97', 'THE GAME IS KICKED OUT OF G-UNIT', tg, 194.6, y=470)
    elif tg < 210.7:
        street(ctx, t, seed=15)
        police_lights(ctx, t, 0.2)
        draw_car(ctx, 780, 1330, 340, '#111', facing=-1, t=t, kind='police', speed=0, sirens=True)
        if tg < 207.4:
            draw_person(ctx, Person('#e0ac69', 'short', '#5a3b1e', build=1.15), O_COP, 360, 1560, 540, 'r', t, 'point', 'serious',
                        talk=True, phase=0.2)
            label(ctx, 'THAT NIGHT, OUTSIDE THE STATION', "AN ASSOCIATE OF THE GAME IS SHOT IN THE LEG", tg, 200.6, y=470)
        else:
            fill_rrect(ctx, 400, 1100, 280, 160, 8, '#5a3714')
            for k in range(5):
                line(ctx, 440 + k * 50, 1100, 450 + k * 50, 1010, 6, '#222')
                fill_ellipse(ctx, 450 + k * 50, 1000, 14, 18, '#333')
            draw_person(ctx, FIFTY, O_FIFTY, 330, 1560, 500, 'r', t, 'push', 'serious', phase=0.2)
            draw_person(ctx, GAME, O_GAME, 750, 1560, 480, 'l', t, 'push', 'serious', phase=0.5)
            label(ctx, 'DAYS LATER', 'A PRESS CONFERENCE FOR PEACE', tg, 207.5, y=470)
    elif tg < 214.8:
        stage_rig(ctx, t)
        draw_person(ctx, GAME, O_GAME, 540, 1150, 460, 'front', t, 'mic', 'angry', talk=True, phase=0.2)
        crowd_backs(ctx, t, 81, acts=('hands_up', 'cheer'))
        stamp(ctx, '"G-UNOT"', tg, 211.0, y=470, size=96, red=(0,))
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#ffd166'), (1, '#f4a261')])
        particles(ctx, t, n=20, seed=83, c='#fff', a=0.5)
        potato(ctx, 540, 820, 1.4, t)
        draw_person(ctx, FIFTY, O_FIFTY, 300, 1560, 500, 'r', t, 'point', 'happy', talk=True, phase=0.2)
        if tg < 218.6:
            label(ctx, '50\'S VIDEO', 'THE GAME AS A MR. POTATO HEAD', tg, 214.9, y=470)
        else:
            label(ctx, 'THE WAR', 'WENT ON FOR 12 YEARS', tg, 218.7, y=470)


def s_kanye(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#2b2d42'), (1, '#0b0b0b')])
    moving_beams(ctx, t, n=3, top=240, bottom=1150, a=0.08)
    for k in range(2):
        x = 200 + k * 430
        fill_rrect(ctx, x, 520, 250, 520, 10, '#3d2b1f')
        for r in range(4):
            for c in range(3):
                fill_rrect(ctx, x + 18 + c * 76, 540 + r * 125, 64, 100, 4, ['#111', '#7a5c3a', '#c0c0c0'][(r + c + k) % 3])
    rect(ctx, 0, 1150, W, H - 1150, '#2b2b2b')
    draw_person(ctx, FIFTY, O_FIFTY, 330, 1560, 520, 'r', t, 'point', 'serious', talk=tg < 229, phase=0.2)
    draw_person(ctx, KANYE, O_KANYE, 750, 1560, 500, 'l', t, 'cheer' if tg > 234.1 else 'stand', 'happy', phase=0.5)
    if tg < 229.6:
        label(ctx, 'SEPTEMBER 2007', 'SAME RELEASE DAY: CURTIS VS GRADUATION', tg, 221.2, y=470)
    elif tg < 235.7:
        counter(ctx, '{:,}', int(691000 * clamp((tg - 229.7) / 1.5)), 330, 470, 70)
        text(ctx, 'FIRST WEEK', 330, 530, 26, '#fff')
        if tg > 234.1:
            chip(ctx, 'KANYE SOLD MORE', 760, 470, tg, 234.2, bg=GOLD, fg='#111', size=30)
    else:
        for k in range(6):
            f = ((tg - 235.7) * 0.8 + k * 0.15) % 1
            fill_ellipse(ctx, 300 + k * 90, 600 + f * 500, 14, 14, GOLD, 1 - f)
        label(ctx, 'MANY SAY IT MARKED', 'THE END OF THE BLING ERA', tg, 235.8, y=470)


def s_ross(ctx, t, tg):
    if tg < 252.5:
        vgrad(ctx, 0, 0, W, H, [(0, '#3a0ca3'), (1, '#10002b')])
        rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
        fill_rrect(ctx, 240, 520, 600, 400, 20, '#3d2b1f')
        fill_rrect(ctx, 260, 540, 560, 360, 10, '#ffd166')
        ctx.save()
        rrect(ctx, 260, 540, 560, 360, 10); ctx.clip()
        if tg < 249.5:
            draw_person(ctx, ROSS, O_CO, 540, 900, 320, 'front', t, 'guard', 'serious', phase=0.2)
            text(ctx, '"OFFICER RICKY"', 540, 580, 30, '#111')
        else:
            fill_rrect(ctx, 380, 760, 320, 90, 20, '#5a3714')
            for k in range(5):
                fill_ellipse(ctx, 420 + k * 60, 750, 22, 22, ['#e63946', '#fff', '#ffbe0b'][k % 3])
            text(ctx, 'MOCK FUNERAL', 540, 600, 30, '#111')
        ctx.restore()
        draw_person(ctx, ROSS if tg > 249.5 else FIFTY, O_ROSS if tg > 249.5 else O_FIFTY, 540, 1560, 520, 'front', t, 'point', 'happy',
                    talk=True, phase=0.3)
        if tg < 243.2:
            label(ctx, 'RICK ROSS', 'COMES AT 50', tg, 240.9, y=470)
        elif tg < 249.5:
            label(ctx, '50\'S CARTOONS', "POINT TO ROSS'S PAST AS A CORRECTIONS OFFICER", tg, 243.3, y=470)
        else:
            label(ctx, "ROSS'S VIDEO", "STAGES 50'S MOCK FUNERAL", tg, 249.6, y=470)
    else:
        courtroom_bg(ctx, t)
        particles(ctx, t, n=14, seed=91, c='#ffe8a3', a=0.25)
        bench(ctx, 540, 900, 440)
        draw_person(ctx, Person('#f1c27d', 'gray_short', '#9a9a9a', glasses=True, build=1.15, age=1), judge_robe('JUDGE'), 540, 960, 420,
                    'front', t, 'gavel_once' if 256 < tg < 257.2 else 'idle_talk', 'serious', phase=0.1, upper_only=True)
        draw_person(ctx, FIFTY, O_(shirt='#f1faee', jacket='#111', pants='#111', shoes='#111', tie='#7a1f2b', tag='50 CENT'), 540, 1600, 540,
                    'back', t, 'stand', 'serious', phase=0.2)
        label(ctx, 'A JURY ORDERS 50 TO PAY $5 MILLION', "TO ROSS'S EX-GIRLFRIEND · INVASION OF PRIVACY", tg, 252.6, y=470)


def s_list(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000000')])
    moving_beams(ctx, t, n=4, top=240, bottom=1500, a=0.08)
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    if tg < 264.0:
        draw_person(ctx, FIFTY, O_FIFTY, 540, 1560, 560, 'front', t, 'shrug', 'happy', phase=0.2)
        stamp(ctx, 'IT NEVER STOPPED', tg, 262.3, y=470, size=80, red=(-1,))
    elif tg < 267.7:
        draw_person(ctx, CAM, O_CAM, 540, 1560, 540, 'front', t, 'idle_talk', 'happy', talk=True, phase=0.2)
        label(ctx, "CAM'RON · 2007", 'PEACE YEARS LATER', tg, 264.1, y=470)
    elif tg < 273.6:
        draw_person(ctx, FLOYD, O_FLOYD, 380, 1560, 480, 'r', t, 'guard', 'serious', phase=0.2)
        for k in (-1, 1):
            fill_ellipse(ctx, 380 + 70 + k * 20, 1180, 30, 30, RED)
        fill_rrect(ctx, 640, 1050, 200, 260, 8, '#5a189a')
        text(ctx, 'BOOK', 740, 1180, 34, GOLD)
        draw_person(ctx, FIFTY, O_FIFTY, 760, 1560, 420, 'l', t, 'point', 'happy', talk=True, phase=0.5, alpha=0.9)
        label(ctx, 'FLOYD MAYWEATHER', 'DARED TO READ A HARRY POTTER BOOK FOR CHARITY', tg, 267.8, y=470)
    elif tg < 277.3:
        vgrad(ctx, 0, 1000, W, 830, [(0, '#52b788'), (1, '#2d6a4f')])
        line(ctx, 780, 1300, 780, 1050, 6, '#fff')
        poly(ctx, [(780, 1050), (860, 1080), (780, 1110)], RED)
        fill_ellipse(ctx, 780, 1300, 30, 10, '#1b4332')
        draw_person(ctx, JAYZ, O_JAYZ, 420, 1560, 520, 'front', t, 'stand', 'serious', phase=0.2)
        label(ctx, 'JAY-Z', 'HIS ALBUM = "GOLF COURSE MUSIC"', tg, 273.7, y=470)
    else:
        fill_rrect(ctx, 240, 560, 600, 380, 20, '#111')
        fill_rrect(ctx, 260, 580, 560, 340, 10, '#1d1d1d')
        text(ctx, 'DOCUMENTARY', 540, 750, 44, RED)
        draw_person(ctx, DIDDY, O_DIDDY, 540, 1560, 500, 'front', t, 'stand', 'serious', phase=0.2)
        label(ctx, 'DIDDY · SINCE 2006', '50 PRODUCED A NETFLIX DOCUMENTARY ABOUT HIM', tg, 277.4, y=470)


def s_friends(ctx, t, tg):
    if tg < 300.5:
        vgrad(ctx, 0, 0, W, H, [(0, '#ffb703'), (1, '#fb8500')])
        particles(ctx, t, n=24, seed=95, c='#fff', a=0.5)
        rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
        for k, (P, O, x) in enumerate(((FATJOE, O_FATJOE, 230), (CAM, O_CAM, 400), (FIFTY, O_FIFTY, 560), (FLOYD, O_FLOYD, 720),
                                       (GAME, O_GAME, 860))):
            draw_person(ctx, P, O, x, 1560, 440 if P is not FATJOE else 470, 'front', t, 'cheer_one' if k == 2 else 'clap', 'happy',
                        phase=k * 0.3)
        if tg < 288.8:
            stamp(ctx, 'THE STRANGEST PART', tg, 287.1, y=470, size=74, red=(-1,))
        elif tg < 296.0:
            label(ctx, 'MANY ENEMIES', 'BECAME FRIENDS AGAIN', tg, 288.9, y=470)
        else:
            label(ctx, '50 KEPT WINNING', 'TV HITS · BUSINESS DEALS', tg, 296.1, y=470)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#03045e'), (1, '#000000')])
        for k in range(12):
            radial_glow(ctx, 180 + k * 65, 450 + (k % 2) * 40, 40, '#ffffff', 0.3 + 0.2 * math.sin(t * 6 + k))
        moving_beams(ctx, t, n=4, top=380, bottom=1150, a=0.12)
        rect(ctx, 140, 1150, 800, 40, '#1b263b')
        # upside down 50, like the halftime moment
        draw_person(ctx, FIFTY, O_FIFTY, 540, 760, 420, 'front', t, 'mic', 'happy', talk=True, phase=0.2, rot=math.pi)
        draw_person(ctx, EM, O_EM, 300, 1150, 400, 'front', t, 'mic', 'happy', phase=0.4)
        draw_person(ctx, DRE, O_DRE, 780, 1150, 400, 'front', t, 'clap', 'happy', phase=0.6)
        crowd_backs(ctx, t, 97, acts=('hands_up', 'cheer'))
        label(ctx, 'SUPER BOWL HALFTIME · 2022', 'WITH EMINEM + DR. DRE', tg, 300.6, y=470)


def s_callback(ctx, t, tg):
    arena(ctx, t, empty_front=True)
    draw_person(ctx, JA, O_JA, 540, 1000, 360, 'front', t, 'shrug', 'worried', phase=0.2)
    draw_person(ctx, FIFTY, O_FIFTY, 300, 1560, 420, 'r', t, 'cheer', 'happy', phase=0.4)
    fill_rrect(ctx, 360, 1380, 60, 80, 6, RED)
    for k in range(5):
        fill_ellipse(ctx, 372 + k * 10, 1380 - 6 * math.sin(t * 8 + k), 8, 8, '#fff')
    if tg < 309.4:
        stamp(ctx, 'REMEMBER THOSE SEATS?', tg, 306.9, y=470, size=66, red=(-1,))
    elif tg < 314.7:
        label(ctx, 'MOST RAPPERS LOSE MONEY ON BEEF', '50 TURNED IT INTO A SHOW', tg, 309.5, y=470)
    else:
        stamp(ctx, 'BEST SEATS IN THE HOUSE', tg, 314.8, y=470, size=60, red=(-2, -1))


def s_outro(ctx, t, tg):
    stage_rig(ctx, t)
    outro_lines(ctx, t, GOLD, RED)
    lowrider_hop(ctx, 540, 1600, 320, '#111111', t, facing=1, period=1.4)


SLIDES = [
    dict(name='01_empty_seats', title='OCTOBER 2018', start=0.0, end=30.5, fn=s_hook, trivia=True),
    dict(name='02_how_to_rob', title='HOW TO ROB', start=30.5, end=57.3, fn=s_rob),
    dict(name='03_hit_factory', title='THE HIT FACTORY', start=57.3, end=87.5, fn=s_stab),
    dict(name='04_nine_shots', title='MAY 24, 2000', start=87.5, end=122.5, fn=s_nine),
    dict(name='05_the_comeback', title='THE COMEBACK', start=122.5, end=151.1, fn=s_comeback),
    dict(name='06_fat_joe', title='FAT JOE', start=151.1, end=183.5, fn=s_fatjoe),
    dict(name='07_the_game', title='THE GAME', start=183.5, end=221.1, fn=s_game),
    dict(name='08_kanye', title='KANYE', start=221.1, end=240.8, fn=s_kanye),
    dict(name='09_rick_ross', title='RICK ROSS', start=240.8, end=262.2, fn=s_ross),
    dict(name='10_never_stopped', title='NEVER STOPPED', start=262.2, end=287.0, fn=s_list),
    dict(name='11_still_winning', title='STILL WINNING', start=287.0, end=306.8, fn=s_friends),
    dict(name='12_best_seats', title='BEST SEATS', start=306.8, end=318.9, fn=s_callback),
    dict(name='13_stay_tuned', title='STAY TUNED', start=318.9, end=323.55, fn=s_outro),
]
