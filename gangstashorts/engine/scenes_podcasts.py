"""Scenes for: How rappers took over podcasts (long-form A, ~3:43)."""
from batch2_common import *
from scenes_nwa import label, stamp, night_city, courtroom_bg, bench
from scenes_dk import big_phone, chart_board, gramophone

PREFIX = 'gangstashorts_rap_podcasts'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#f2c14e', red='#e63946', black='#0b0b0b')
RED = '#e63946'
GOLD = '#f2c14e'
LY = 470

# approximate looks only, no real likeness
COLE = Person('#a67b5b', 'locs', '#0d0907', facial='beard', build=1.0)
CAM = Person('#6b3e26', 'cornrows', '#0d0907', build=1.0, heritage='black')
MASE = Person('#5a3424', 'short', '#0d0907', build=1.0, heritage='black')
JOE = Person('#a67b5b', 'short', '#0d0907', facial='beard', build=1.1, heritage='black')
NORE = Person('#c68642', 'bald', '#0d0907', facial='goatee', build=1.35, heritage='latino')
EFN = Person('#e0ac69', 'short', '#2b1a10', facial='beard', build=1.1, heritage='latino')
GILLIE = Person('#6b3e26', 'short', '#0d0907', facial='beard', build=1.05, heritage='black')
WALLO = Person('#4f2c1d', 'bald', '#0d0907', facial='goatee', build=1.25, heritage='black')
FATJOE = Person('#c68642', 'short', '#141010', facial='goatee', build=1.9, heritage='latino')
JADA = Person('#5a3424', 'short', '#0d0907', facial='goatee', build=1.0, heritage='black')
CUBE = Person('#5a3424', 'curly', '#0d0907', build=1.2, heritage='black')
COACH = Person('#4f2c1d', 'short', '#3d3d3d', facial='goatee', build=1.1, age=1)

O_COLE = O_(shirt='#6c757d', pants='#111', shoes='#fff', tag='J. COLE', fit='baggy')
O_CAM = O_(shirt='#ff8fab', jacket='#ff8fab', pants='#ff8fab', shoes='#fff', tag="CAM'RON", fit='baggy')
O_MASE = O_(shirt='#f1faee', jacket='#1d3557', pants='#1d3557', shoes='#fff', tag='MASE', fit='baggy')
O_JOE = O_(shirt='#111111', pants='#111', shoes='#fff', tag='JOE BUDDEN', fit='baggy', hat=('cap', '#111'))
O_NORE = O_(shirt='#2a9d8f', pants='#111', shoes='#fff', tag='N.O.R.E.', fit='baggy', chain='gold')
O_EFN = O_(shirt='#e9c46a', pants='#111', shoes='#fff', tag='DJ EFN', fit='baggy')
O_GILLIE = O_(shirt='#003049', pants='#111', shoes='#fff', tag='GILLIE', fit='baggy', hat=('cap', '#003049'))
O_WALLO = O_(shirt='#2d6a4f', pants='#111', shoes='#fff', tag='WALLO', fit='baggy')
O_FATJOE = O_(shirt='#1d3557', pants='#111', shoes='#fff', tag='FAT JOE', chain='gold', fit='baggy')
O_JADA = O_(shirt='#111111', pants='#111', shoes='#fff', tag='JADAKISS', fit='baggy')
O_CUBE = O_(shirt='#111111', pants='#1f2a44', shoes='#111', tag='ICE CUBE', fit='baggy')
O_COACH = O_(shirt='#ffbe0b', pants='#111', shoes='#fff', tag='DEION SANDERS', hat=('cap', '#111'))
O_JUDGE = judge_robe('JUDGE')


# ------------------------------------------------------------------ podcast set
def pod_set(ctx, t, wall='#1d1d2b', neon='#ff006e', sign='ON AIR'):
    vgrad(ctx, 0, 0, W, H, [(0, wall), (1, '#000000')])
    for k in range(7):
        rect(ctx, 150 + k * 120, 430, 90, 640, '#2b2d42', 0.55)   # acoustic panels
    on = int(t * 2) % 2
    w = max(360, text_w(ctx, sign, 58) + 80)
    radial_glow(ctx, 540, 800, 300, neon, 0.22 if on else 0.10)
    fill_rrect(ctx, 540 - w / 2, 740, w, 120, 16, '#111')
    rrect(ctx, 540 - w / 2, 740, w, 120, 16); ctx.set_line_width(5); col(ctx, neon, 0.9 if on else 0.4); ctx.stroke()
    text(ctx, sign, 540, 800, 58, neon if on else shade(neon, 0.5))
    for k in range(40):
        hgt = 10 + 40 * abs(math.sin(t * 6 + k * 0.7))
        rect(ctx, 200 + k * 17, 980 - hgt / 2, 10, hgt, neon, 0.45)
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')


def pod_table(ctx, t, seats=2, drinks=False):
    fill_rrect(ctx, 140, 1300, 800, 70, 12, '#3d2b1f')
    xs = [300, 780] if seats == 2 else [240, 540, 840]
    for x in xs:
        # boom arm + mic
        line(ctx, x + (60 if x < 540 else -60), 1300, x + (60 if x < 540 else -60), 1180, 8, '#111')
        line(ctx, x + (60 if x < 540 else -60), 1180, x, 1150, 8, '#111')
        fill_rrect(ctx, x - 16, 1120, 32, 56, 12, '#495057')
        if drinks:
            fill_rrect(ctx, x + (90 if x < 540 else -120), 1250, 30, 50, 4, '#ffd166', 0.85)
            fill_rrect(ctx, x + (90 if x < 540 else -120), 1240, 30, 12, 3, '#fff', 0.8)


def hosts(ctx, t, pair, talking=0, h=430, xs=(300, 780)):
    for k, ((P, O), x) in enumerate(zip(pair, xs)):
        draw_person(ctx, P, O, x, 1560, h, 'r' if x < 540 else 'l', t, 'idle_talk' if talking == k else 'clap', 'happy',
                    talk=talking == k, phase=k * 0.4)


def headset(ctx, x, y, s=1.0):
    ctx.new_path(); ctx.arc(x, y, 40 * s, math.pi, 2 * math.pi); ctx.set_line_width(8 * s); col(ctx, '#111'); ctx.stroke()


def waveform(ctx, t, y=1000):
    for k in range(40):
        hgt = 20 + 60 * abs(math.sin(t * 6 + k * 0.7))
        rect(ctx, 200 + k * 17, y - hgt / 2, 10, hgt, GOLD, 0.7)


# ------------------------------------------------------------------ scenes
def s_hook(ctx, t, tg):
    if tg < 5.0:
        pod_set(ctx, t)
        pod_table(ctx, t)
        hosts(ctx, t, [(CAM, O_CAM), (COLE, O_COLE)], talking=0)
        label(ctx, 'MARCH 2026', "J. COLE ON CAM'RON'S PODCAST", tg, 0.1, y=620)
    elif tg < 21.3:
        courtroom_bg(ctx, t)
        fill_rrect(ctx, 610, 700, 300, 380, 8, '#f8f9fa')
        for k in range(6):
            rect(ctx, 640, 760 + k * 45, 240 - (k % 3) * 40, 10, '#adb5bd')
        text(ctx, 'LAWSUIT', 760, 1030, 34, RED)
        draw_person(ctx, CAM, O_CAM, 280, 1560, 470, 'r', t, 'point', 'serious', talk=True, phase=0.2)
        if tg < 8.5:
            stamp(ctx, 'MONTHS EARLIER: A LAWSUIT', tg, 5.1, y=620, size=50, red=(-1,))
        elif tg < 15.2:
            label(ctx, "CAM'RON'S CLAIM", 'A PROMISED FAVOR · A VERSE OR A SHOW', tg, 8.5, y=620)
        elif tg < 19.1:
            label(ctx, 'COLE DENIED IT', 'BUT HE SHOWED UP ON THE SHOW', tg, 15.2, y=620)
        else:
            stamp(ctx, 'SETTLED BY MAY', tg, 19.1, y=620, size=74, red=(-1,))
    else:
        pod_set(ctx, t)
        pod_table(ctx, t)
        hosts(ctx, t, [(CAM, O_CAM), (COLE, O_COLE)], talking=int(t) % 2)
        if tg < 26.7:
            stamp(ctx, 'TO COURT FOR A GUEST', tg, 21.3, y=620, size=58, red=(-1,))
        elif tg < 32.7:
            label(ctx, 'THE PODCAST MIC', 'BIGGER THAN THE BOOTH?', tg, 26.7, y=620)
        else:
            for k in range(3):
                xx = 420 + k * 120 - ((tg * 220) % 120)
                poly(ctx, [(xx, 760), (xx + 60, 720), (xx + 60, 800)], GOLD, 0.9)
            stamp(ctx, 'BACK TO 2015', tg, 32.7, y=620, size=90, red=(-1,))


def s_budden(ctx, t, tg):
    if tg < 52.9:
        pod_set(ctx, t, wall='#14213d', neon='#3a86ff', sign='REC')
        pod_table(ctx, t, seats=3)
        draw_person(ctx, JOE, O_JOE, 540, 1560, 470, 'front', t, 'idle_talk', 'happy', talk=True, phase=0.2)
        for k, x in enumerate((240, 840)):
            draw_person(ctx, crowd_person(random.Random(30 + k))[0], O_(shirt='#6c757d', pants='#111', shoes='#fff', tag='CO-HOST'),
                        x, 1560, 400, 'r' if x < 540 else 'l', t, 'clap', 'happy', phase=k * 0.5)
        if tg < 44.5:
            label(ctx, 'NEW JERSEY · FEB 2015', 'JOE BUDDEN STARTS A LITTLE AUDIO SHOW', tg, 36.3, y=LY)
        elif tg < 47.6:
            label(ctx, '"I\'LL NAME THIS PODCAST LATER"', '', tg, 44.5, y=LY)
        else:
            waveform(ctx, t, y=880)
            label(ctx, 'ONE HOUR', 'AUDIO ONLY', tg, 47.6, y=LY)
    elif tg < 69.5:
        studio_gear(ctx, t)
        draw_person(ctx, JOE, O_JOE, 330, 1560, 500, 'r', t, 'mic', 'angry', talk=True, phase=0.2)
        draw_person(ctx, Person('#a67b5b', 'edgeup', '#0d0907', facial='beard', build=1.15),
                    O_(shirt='#111', jacket='#2b2d42', pants='#111', shoes='#fff', tag='DRAKE', chain='gold'),
                    790, 1560, 500, 'l', t, 'stand', 'serious', phase=0.5, alpha=0.8)
        if tg < 57.9:
            label(ctx, '2016', 'A DISS TRACK AT DRAKE', tg, 53.0, y=LY)
        elif tg < 61.5:
            label(ctx, 'A CO-HOST SIDES WITH DRAKE', 'AND LEAVES THE SHOW', tg, 57.9, y=LY)
        elif tg < 66.2:
            fill_rrect(ctx, 420, 600, 240, 160, 14, '#111')
            fill_ellipse(ctx, 540, 680, 50, 50, '#495057'); fill_ellipse(ctx, 540, 680, 26, 26, '#111')
            fill_ellipse(ctx, 640, 620, 10, 10, RED if int(t * 2) % 2 else '#5a1a1a')
            label(ctx, 'THE CAMERAS TURN ON', 'THE SHOW EXPLODES', tg, 61.5, y=LY)
        else:
            label(ctx, 'THE NEW YORK TIMES:', '"THE HOWARD STERN OF HIP HOP"', tg, 66.2, y=LY)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#1b4332'), (1, '#000000')])
        rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
        draw_person(ctx, JOE, O_JOE, 330, 1560, 500, 'r', t, 'point' if tg < 79.3 else 'cheer_one', 'happy', phase=0.2)
        if tg < 75.7:
            big_phone(ctx, 760, 820, 1.0, t, 'PODCAST', 'STREAMING DEAL · 2018')
            label(ctx, '2018 · A STREAMING DEAL', 'THE SAME YEAR HE QUITS RAPPING', tg, 69.5, y=LY)
        elif tg < 83.2:
            for k in range(6):
                text(ctx, '$', 640 + (k % 3) * 100, 760 + (k // 3) * 140 + 20 * math.sin(t * 3 + k), 80, '#06d6a0', outline='#000', ow=6)
            label(ctx, '2020 · HE WALKS AWAY OVER MONEY', 'FANS PAY HIM DIRECTLY ON PATREON', tg, 75.7, y=LY)
        else:
            stamp(ctx, 'HE WAS THE LABEL', tg, 83.2, y=LY, size=80, red=(-1,))


def s_champs(ctx, t, tg):
    if tg < 121.7:
        pod_set(ctx, t, wall='#3d2b1f', neon='#ffbe0b', sign='DRINK CHAMPS')
        pod_table(ctx, t, drinks=True)
        hosts(ctx, t, [(NORE, O_NORE), (EFN, O_EFN)], talking=int(t * 0.7) % 2)
        if tg < 91.7:
            label(ctx, 'MEANWHILE, IN QUEENS', '', tg, 87.5, y=LY)
        elif tg < 97.7:
            label(ctx, 'MARCH 2016', 'N.O.R.E. + DJ EFN START "DRINK CHAMPS"', tg, 91.7, y=LY)
        elif tg < 106.7:
            for k in range(4):
                fill_rrect(ctx, 300 + k * 140, 760 - 10 * abs(math.sin(t * 3 + k)), 50, 90, 6, '#ffd166', 0.85)
            label(ctx, 'FAMOUS RAPPERS · REAL STORIES', 'THE MORE THEY POUR, THE MORE THEY TALK', tg, 97.7, y=LY)
        elif tg < 113.3:
            label(ctx, 'SECRETS NO MAGAZINE COULD GET', 'ON REVOLT BY THE END OF 2016', tg, 106.7, y=LY)
        elif tg < 116.4:
            label(ctx, '5,000,000+', 'LISTENS A MONTH', tg, 113.3, y=LY)
        else:
            gramophone(ctx, 540, 860, 0.9, t)
            label(ctx, '2022 BET HIP HOP AWARDS', 'BEST HIP HOP PLATFORM', tg, 116.4, y=LY)
    else:
        pod_set(ctx, t, wall='#003049', neon='#2ec4b6', sign='ON AIR')
        pod_table(ctx, t)
        if tg < 131.9:
            hosts(ctx, t, [(GILLIE, O_GILLIE), (WALLO, O_WALLO)], talking=int(t * 0.7) % 2)
            if tg < 124.1:
                label(ctx, 'THEN PHILADELPHIA', '', tg, 121.8, y=LY)
            elif tg < 129.6:
                label(ctx, '2017 · GILLIE + COUSIN WALLO', '"MILLION DOLLAZ WORTH OF GAME"', tg, 124.1, y=LY)
            else:
                stamp(ctx, 'WALLO: 20 YEARS INSIDE', tg, 129.6, y=LY, size=60, red=(-1,))
        else:
            draw_person(ctx, WALLO, O_WALLO, 300, 1560, 440, 'r', t, 'idle_talk', 'happy', talk=True, phase=0.2)
            draw_person(ctx, CUBE if tg < 133.5 else COACH, O_CUBE if tg < 133.5 else O_COACH, 780, 1560, 440, 'l', t,
                        'idle_talk', 'happy', talk=True, phase=0.5)
            pod_table(ctx, t)
            if tg < 135.2:
                label(ctx, 'NOW ACROSS FROM', 'ICE CUBE · DEION SANDERS', tg, 131.9, y=LY)
            else:
                stamp(ctx, 'CELL TO THE MIC', tg, 135.2, y=LY, size=80, red=(-1,))


def s_legends(ctx, t, tg):
    if tg < 163.8:
        if tg < 150.4:
            pod_set(ctx, t, wall='#240046', neon='#c77dff', sign='ON AIR')
            draw_person(ctx, FATJOE, O_FATJOE, 540, 1560, 520, 'front', t, 'idle_talk', 'happy', talk=True, phase=0.2)
            if tg < 141.3:
                stamp(ctx, 'THE LEGENDS WANT IN', tg, 139.0, y=LY, size=66, red=(-1,))
            elif tg < 144.4:
                label(ctx, '2018', 'FAT JOE LAUNCHES A SHOW ON TIDAL', tg, 141.3, y=LY)
            else:
                fill_rrect(ctx, 260, 560, 560, 340, 14, '#111')
                fill_rrect(ctx, 280, 580, 520, 300, 6, '#5a189a')
                text(ctx, 'FAT JOE TALKS', 540, 730, 50, '#fff')
                label(ctx, '2024', 'HIS OWN TV TALK SHOW', tg, 144.4, y=LY)
        elif tg < 158.1:
            pod_set(ctx, t, wall='#240046', neon='#c77dff', sign='PREMIERE')
            draw_person(ctx, FATJOE, O_FATJOE, 330, 1560, 500, 'r', t, 'shrug', 'happy', phase=0.2)
            draw_person(ctx, Person('#4f2c1d', 'buzz', '#0d0907', facial='goatee', build=1.35),
                        O_(shirt='#111', pants='#2b2d42', shoes='#fff', tag='50 CENT', chain='silver', fit='baggy'),
                        790, 1560, 520, 'l', t, 'stand', 'serious', phase=0.5, alpha=0.8)
            label(ctx, 'THE TWIST', 'IT FOLLOWED A FINALE MADE BY 50 CENT', tg, 150.4, y=LY)
        else:
            pod_set(ctx, t, wall='#1d1d2b', neon='#ffbe0b', sign='JOE + JADA')
            pod_table(ctx, t)
            hosts(ctx, t, [(FATJOE, O_FATJOE), (JADA, O_JADA)], talking=int(t * 0.7) % 2)
            label(ctx, '2025', 'FAT JOE + JADAKISS: "JOE AND JADA"', tg, 158.1, y=LY)
    else:
        pod_set(ctx, t, wall='#7a1f2b', neon='#ffbe0b', sign='IT IS WHAT IT IS')
        pod_table(ctx, t)
        hosts(ctx, t, [(CAM, O_CAM), (MASE, O_MASE)], talking=int(t * 0.8) % 2)
        if tg < 167.4:
            stamp(ctx, 'HARLEM GOES VIRAL', tg, 163.8, y=LY, size=72, red=(-1,))
        elif tg < 174.5:
            label(ctx, 'FEBRUARY 2023 · YOUTUBE', '"IT IS WHAT IT IS"', tg, 167.4, y=LY)
        elif tg < 179.5:
            label(ctx, 'FRIENDS SINCE HIGH SCHOOL', 'ROASTING THE WHOLE SPORTS WORLD', tg, 174.5, y=LY)
        elif tg < 181.0:
            stamp(ctx, 'IT BLOWS UP', tg, 179.5, y=LY, size=90, red=(-1,))
        else:
            for k in range(5):
                text(ctx, '$', 260 + k * 140, 760 + 30 * math.sin(t * 3 + k), 70, '#06d6a0', outline='#000', ow=6)
            label(ctx, 'TURNED DOWN MILLIONS (HIS WORDS)', 'SIGNED A SPONSOR · KEPT THE SHOW', tg, 181.0, y=LY)


def s_why(ctx, t, tg):
    if tg < 204.4:
        pod_set(ctx, t)
        pod_table(ctx, t, seats=3, drinks=True)
        for k, (P, O) in enumerate(((NORE, O_NORE), (JOE, O_JOE), (CAM, O_CAM))):
            draw_person(ctx, P, O, 240 + k * 300, 1560, 420, 'front', t, 'idle_talk' if int(t) % 3 == k else 'clap', 'happy',
                        talk=int(t) % 3 == k, phase=k * 0.3)
        if tg < 190.4:
            stamp(ctx, 'WHY DID IT WORK?', tg, 188.6, y=LY, size=80, red=(-1,))
        elif tg < 196.9:
            label(ctx, 'NOT AN INTERVIEW', 'A CONVERSATION BETWEEN FRIENDS', tg, 190.4, y=LY)
        elif tg < 199.6:
            label(ctx, 'GUESTS SAY THINGS', 'THEY\'D NEVER TELL A REPORTER', tg, 196.9, y=LY)
        else:
            label(ctx, 'THE HOSTS OWN IT', 'THE SHOW · THE CLIPS · THE MONEY', tg, 199.6, y=LY)
    else:
        pod_set(ctx, t)
        pod_table(ctx, t)
        hosts(ctx, t, [(CAM, O_CAM), (COLE, O_COLE)], talking=int(t * 0.7) % 2)
        if tg < 206.1:
            stamp(ctx, 'REMEMBER THE LAWSUIT?', tg, 204.4, y=LY, size=60, red=(-1,))
        elif tg < 213.8:
            label(ctx, "CAM'RON: NEVER EXPECTED A TRIAL", "HE WANTED COLE'S ATTENTION", tg, 206.1, y=LY)
        elif tg < 217.5:
            label(ctx, 'THE HOTTEST FEATURE TODAY', "ISN'T A VERSE", tg, 213.8, y=LY)
        else:
            stamp(ctx, 'A SEAT AT THE MIC', tg, 217.5, y=LY, size=78, red=(-1,))


def s_outro(ctx, t, tg):
    stage_rig(ctx, t)
    outro_lines(ctx, t, GOLD, RED)
    lowrider_hop(ctx, 540, 1600, 320, '#111111', t, facing=1, period=1.4)


SLIDES = [
    dict(name='01_the_lawsuit', title='MARCH 2026', start=0.0, end=36.0, fn=s_hook, trivia=True),
    dict(name='02_joe_budden', title='2015', start=36.0, end=87.2, fn=s_budden),
    dict(name='03_drink_champs', title='THE NEW HOSTS', start=87.2, end=138.7, fn=s_champs),
    dict(name='04_the_legends', title='THE LEGENDS', start=138.7, end=188.3, fn=s_legends),
    dict(name='05_seat_at_the_mic', title='WHY IT WORKS', start=188.3, end=219.6, fn=s_why),
    dict(name='06_stay_tuned', title='STAY TUNED', start=219.6, end=223.12, fn=s_outro),
]
