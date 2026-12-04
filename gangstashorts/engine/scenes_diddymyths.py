"""Scenes for: Diddy & Epstein, myth vs fact (structure D, ~1:59). Only court results and major-outlet facts.
No Epstein imagery and no explicit content; Diddy shown as a generic silhouette."""
from batch2_common import *
from scenes_nwa import label, stamp, night_city, courtroom_bg, bench
from scenes_nwamyths import myth_bg, myth_card, verdict
from scenes_dk import big_phone
from scenes_pacprison import prison

PREFIX = 'gangstashorts_diddy_myths'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#f2c14e', red='#e63946', black='#0b0b0b')
RED = '#e63946'
GOLD = '#f2c14e'
YEL = '#ffb703'
LY = 470

DIDDY = Person('#4f2c1d', 'bald', '#0d0907', facial='goatee', build=1.05)
O_DIDDY = O_(shirt='#f1faee', jacket='#111', pants='#111', shoes='#111', tag='DIDDY', acc=('shades',))
O_DIDDY_W = O_(shirt='#ffffff', jacket='#ffffff', pants='#ffffff', shoes='#ffffff', tag='DIDDY', acc=('shades',))
AGENT = Person('#f1c27d', 'short', '#4a3a2a', build=1.1)
O_AGENT = O_(shirt='#1d3557', pants='#1d3557', shoes='#111', tag='FEDERAL AGENT', acc=('fbi',), sleeves='long')
JUDGE = Person('#e0ac69', 'gray_short', '#9a9a9a', glasses=True, age=1)
O_JUDGE = judge_robe('JUDGE')


def scrollers(ctx, t):
    rng = random.Random(21)
    for k in range(4):
        P, O = crowd_person(random.Random(40 + k))
        x = 210 + k * 220
        draw_person(ctx, P, O, x, 1600, 330, 'front', t, 'phone', 'neutral', phase=k * 0.3)


def tally(ctx, tg, marks):
    fill_rrect(ctx, 150, 1180, 330, 74, 37, '#111', 0.9)
    rrect(ctx, 150, 1180, 330, 74, 37); ctx.set_line_width(3); col(ctx, GOLD); ctx.stroke()
    n = sum(1 for a in marks if tg > a)
    text(ctx, f'CLAIMS CHECKED {n}/5', 315, 1217, 26, GOLD)


MARKS = [15.2, 30.3, 49.1, 73.2, 85.1]


def jury(ctx, t, x=760, y=1000):
    fill_rrect(ctx, x - 200, y, 400, 160, 8, '#6f4518')
    for r in range(2):
        for c in range(4):
            P, O = crowd_person(random.Random(r * 4 + c + 3))
            draw_person(ctx, P, O, x - 150 + c * 100, y + 40 + r * 60, 150, 'front', t, 'stand', 'serious', phase=r + c,
                        upper_only=True)


def white_party(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#8ecae6'), (1, '#ffd6a5')])
    rect(ctx, 0, 1150, W, H - 1150, '#e9ecef')
    for k in range(8):
        x = 180 + k * 100
        line(ctx, x, 400, x + 50, 420 + 20 * math.sin(t + k), 3, '#adb5bd')
        fill_ellipse(ctx, x + 50, 430 + 20 * math.sin(t + k), 14, 14, ['#ffd166', '#ffffff', '#f1faee'][k % 3])
    rng = random.Random(5)
    for k in range(6):
        P = Person(rng.choice(['#f1c27d', '#c68642', '#8d5524', '#5a3424']), rng.choice(['short', 'long', 'curly', 'bun']), '#111')
        O = O_(shirt='#ffffff', pants='#ffffff', shoes='#ffffff')
        draw_person(ctx, P, O, 170 + k * 150, 1500 + (k % 2) * 40, 330, 'front', t, 'dance' if k % 2 else 'clap', 'happy',
                    phase=k * 0.3)


def s_intro(ctx, t, tg):
    myth_bg(ctx, t)
    scrollers(ctx, t)
    for k in range(6):
        big_phone(ctx, 200 + (k % 3) * 340, 820 + (k // 3) * 250 + 20 * math.sin(t * 2 + k), 0.5, t, 'VIRAL', 'TRENDING')
    if tg < 4.1:
        stamp(ctx, 'THE INTERNET SAYS...', tg, 0.0, y=620, size=62, red=(-1,))
    elif tg < 6.9:
        label(ctx, 'VIDEOS · MEMES', 'MILLIONS OF VIEWS', tg, 4.1, y=620)
    elif tg < 9.7:
        stamp(ctx, 'CHECK THE RECORD', tg, 6.9, y=620, size=70, red=(-1,))
    else:
        stamp(ctx, '5 CLAIMS', tg, 9.7, y=620, size=96, red=(-1,))


def s_c1(ctx, t, tg):
    if tg < 16.4:
        myth_bg(ctx, t)
        scrollers(ctx, t)
        myth_card(ctx, 1, 'DIDDY PARTIED|WITH EPSTEIN', tg, 12.0)
        verdict(ctx, 'UNPROVEN', tg, 15.2, YEL)
        tally(ctx, tg, MARKS)
        return
    courtroom_bg(ctx, t)
    draw_person(ctx, JUDGE, O_JUDGE, 540, 1420, 520, 'front', t, 'stand', 'serious', phase=0.2)
    bench(ctx, 540, 1180, 620)
    tally(ctx, tg, MARKS)
    if tg < 21.6:
        label(ctx, 'NO COURT HAS LINKED THEM', 'NO CHARGE AGAINST DIDDY NAMES EPSTEIN', tg, 16.4, y=640)
    else:
        stamp(ctx, 'BUILT ONLINE', tg, 21.6, y=640, size=90, red=(-1,))


def s_c2(ctx, t, tg):
    if tg < 31.4:
        myth_bg(ctx, t)
        scrollers(ctx, t)
        myth_card(ctx, 2, 'ARRESTED BECAUSE OF|THE EPSTEIN FILES', tg, 25.0)
        verdict(ctx, 'FALSE', tg, 30.3)
        tally(ctx, tg, MARKS)
        return
    vgrad(ctx, 0, 0, W, H, [(0, '#0b132b'), (1, '#000000')])
    night_city(ctx, t, 1150, seed=11)
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    tally(ctx, tg, MARKS)
    if tg < 38.5:
        fill_rrect(ctx, 560, 820, 360, 330, 8, '#e9c46a')
        poly(ctx, [(540, 820), (740, 700), (940, 820)], '#9c6644')
        for k in range(2):
            draw_person(ctx, AGENT, O_AGENT, 250 + k * 200, 1560, 470, 'r', t, 'walk', 'serious', phase=k * 0.4)
        label(ctx, 'A SEPARATE FEDERAL CASE', 'MARCH 2024 · HIS HOMES SEARCHED', tg, 31.4, y=LY)
    else:
        fill_rrect(ctx, 300, 700, 480, 450, 6, '#adb5bd')
        poly(ctx, [(280, 700), (540, 580), (800, 700)], '#6c757d')
        for k in range(5):
            rect(ctx, 330 + k * 95, 740, 30, 400, '#e9ecef')
        draw_person(ctx, DIDDY, O_DIDDY, 540, 1560, 460, 'back', t, 'walk', 'serious', phase=0.2, alpha=0.9)
        if tg < 41.9:
            label(ctx, 'SEPTEMBER 2024', 'CHARGED IN NEW YORK', tg, 38.5, y=LY)
        else:
            stamp(ctx, 'EPSTEIN NOT NAMED', tg, 41.9, y=LY, size=72, red=(-1,))


def s_c3(ctx, t, tg):
    if tg < 51.5:
        myth_bg(ctx, t)
        scrollers(ctx, t)
        myth_card(ctx, 3, 'THE WHITE PARTIES|WERE THE CRIME SCENE', tg, 44.6)
        verdict(ctx, 'NOT THE CASE', tg, 49.1, YEL)
        tally(ctx, tg, MARKS)
        return
    if tg < 62.8:
        white_party(ctx, t)
        tally(ctx, tg, MARKS)
        draw_person(ctx, DIDDY, O_DIDDY_W, 540, 1560, 480, 'front', t, 'cheer_one', 'happy', phase=0.2)
        if tg < 59.3:
            label(ctx, 'THE WHITE PARTIES', '1998 – 2009 · EVERYONE IN WHITE', tg, 51.5, y=LY)
        else:
            label(ctx, 'THE NEW YORK TIMES:', 'FEW EVENTS HAD THAT STATUS', tg, 59.3, y=LY)
    else:
        courtroom_bg(ctx, t)
        jury(ctx, t)
        tally(ctx, tg, MARKS)
        draw_person(ctx, DIDDY, O_DIDDY, 300, 1560, 460, 'r', t, 'stand', 'serious', phase=0.2)
        label(ctx, 'THE CONVICTION WAS ABOUT', 'TRANSPORTING PEOPLE FOR PROSTITUTION', tg, 62.9, y=640)


def s_c4(ctx, t, tg):
    if tg < 74.4:
        myth_bg(ctx, t)
        scrollers(ctx, t)
        myth_card(ctx, 4, 'CONVICTED OF|SEX TRAFFICKING', tg, 69.2)
        verdict(ctx, 'FALSE', tg, 73.2)
        tally(ctx, tg, MARKS)
        return
    courtroom_bg(ctx, t)
    jury(ctx, t, x=540, y=1000)
    tally(ctx, tg, MARKS)
    for k, (s, at) in enumerate((('RACKETEERING: NOT GUILTY', 76.0), ('SEX TRAFFICKING: NOT GUILTY', 78.5))):
        if tg > at:
            p = ease_out_back(clamp((tg - at) / 0.3))
            ctx.save(); ctx.translate(540, 760 + k * 110); ctx.scale(p, p)
            fill_rrect(ctx, -380, -42, 760, 84, 12, '#2d6a4f')
            text(ctx, s, 0, 0, fit_size(ctx, s, 700, 40), '#fff')
            ctx.restore()
    label(ctx, 'JULY 2025', 'THE JURY', tg, 74.5, y=640)


def s_c5(ctx, t, tg):
    if tg < 86.4:
        myth_bg(ctx, t)
        scrollers(ctx, t)
        myth_card(ctx, 5, 'SO HE|WALKED FREE', tg, 82.0)
        verdict(ctx, 'FALSE', tg, 85.1)
        tally(ctx, tg, MARKS)
        return
    if tg < 97.4:
        courtroom_bg(ctx, t)
        draw_person(ctx, JUDGE, O_JUDGE, 540, 1420, 520, 'front', t, 'gavel' if tg > 91.9 else 'stand', 'serious', phase=0.2)
        bench(ctx, 540, 1180, 620)
        tally(ctx, tg, MARKS)
        if tg < 91.9:
            label(ctx, 'GUILTY ON 2 COUNTS', 'TRANSPORTATION TO ENGAGE IN PROSTITUTION', tg, 86.4, y=640)
        else:
            label(ctx, 'OCTOBER 2025', '50 MONTHS IN FEDERAL PRISON', tg, 91.9, y=640)
    else:
        prison(ctx, t, snow=False)
        tally(ctx, tg, MARKS)
        stamp(ctx, 'RELEASE: 2028', tg, 97.4, y=LY, size=86, red=(-1,))


def s_why(ctx, t, tg):
    myth_bg(ctx, t)
    scrollers(ctx, t)
    tally(ctx, tg, MARKS)
    split = clamp((tg - 103.4) / 3.0)
    for k, (title, c) in enumerate((('SCANDAL #1', '#1d3557'), ('SCANDAL #2', '#7a1f2b'))):
        x = 330 + k * 420 + (1 - 2 * k) * 110 * split
        fill_rrect(ctx, x - 160, 640, 320, 380, 8, '#f8f9fa')
        rect(ctx, x - 160, 640, 320, 70, c)
        text(ctx, title, x, 675, 34, '#fff')
        for r in range(6):
            rect(ctx, x - 130, 740 + r * 40, 260 - (r % 3) * 50, 12, '#adb5bd')
    if tg < 103.4:
        stamp(ctx, 'WHY THE MIX-UP?', tg, 100.4, y=LY, size=80, red=(-1,))
    elif tg < 109.2:
        label(ctx, 'TWO HUGE SCANDALS', 'AT THE SAME TIME · THE INTERNET GLUED THEM', tg, 103.4, y=LY)
    elif tg < 112.0:
        stamp(ctx, "IT'S ON THE RECORD", tg, 109.2, y=LY, size=60, red=(-1,))
    else:
        stamp(ctx, 'DID YOU BELIEVE ONE?', tg, 112.0, y=LY, size=60, red=(-1,))


def s_outro(ctx, t, tg):
    stage_rig(ctx, t)
    outro_lines(ctx, t, GOLD, RED)
    lowrider_hop(ctx, 540, 1600, 320, '#111111', t, facing=1, period=1.4)


SLIDES = [
    dict(name='01_the_internet_says', title='MYTH VS FACT', start=0.0, end=11.8, fn=s_intro, trivia=True),
    dict(name='02_claim_1', title='CLAIM #1', start=11.8, end=24.8, fn=s_c1),
    dict(name='03_claim_2', title='CLAIM #2', start=24.8, end=44.3, fn=s_c2),
    dict(name='04_claim_3', title='CLAIM #3', start=44.3, end=68.9, fn=s_c3),
    dict(name='05_claim_4', title='CLAIM #4', start=68.9, end=81.7, fn=s_c4),
    dict(name='06_claim_5', title='CLAIM #5', start=81.7, end=100.1, fn=s_c5),
    dict(name='07_the_mix_up', title='THE MIX-UP', start=100.1, end=115.0, fn=s_why),
    dict(name='08_stay_tuned', title='STAY TUNED', start=115.0, end=118.62, fn=s_outro),
]
