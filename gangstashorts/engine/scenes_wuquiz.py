"""Scenes for: Wu-Tang slang QUIZ (structure B sample, ~2:21)."""
from batch2_common import *
from scenes_nwa import label, stamp, night_city
from scenes_wu import RZA, ODB, METH, RAE, GHOST, MONK, O_RZA, O_ODB, O_METH, O_RAE, O_GHOST, O_MONK, CLAN, temple, clan_line, album_36
from scenes_wuslang import word_card, island, money_rain, swarm, heart, five_circle, cipher_circle

PREFIX = 'gangstashorts_wu_slang_quiz'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#ffcc00', red='#d62828', black='#0b0b0b')
RED = '#d62828'
GOLD = '#ffcc00'
LY = 470
HOST = Person('#6b3e26', 'short', '#0d0907', facial='goatee', build=1.05)
O_HOST = O_(shirt='#ffcc00', jacket='#111111', pants='#111', shoes='#fff', tag='QUIZ HOST', chain='gold', collar=True)


# ------------------------------------------------------------------ quiz props
def quiz_stage(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#240046'), (1, '#000000')])
    for k in range(16):
        on = (int(t * 8) + k) % 4 == 0
        fill_ellipse(ctx, 150 + k * 52, 250, 9, 9, GOLD if on else '#5a4a1a')
        fill_ellipse(ctx, 150 + k * 52, 1140, 9, 9, GOLD if not on else '#5a4a1a')
    moving_beams(ctx, t, n=4, top=250, bottom=1150, colors=('#ffcc00', '#ff006e', '#3a86ff', '#8338ec'), a=0.10)
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    fill_rrect(ctx, 260, 1150, 560, 30, 6, '#3c096c')


def choices(ctx, opts, tg, appear, correct=None, reveal=None):
    for k, o in enumerate(opts):
        if tg < appear + k * 0.9:
            continue
        p = ease_out_back(clamp((tg - appear - k * 0.9) / 0.3))
        y = 620 + k * 112
        good = reveal is not None and tg > reveal and k == correct
        bad = reveal is not None and tg > reveal and k != correct
        ctx.save(); ctx.translate(540, y); ctx.scale(p, p)
        fill_rrect(ctx, -330, -46, 660, 92, 46, '#06d6a0' if good else ('#3d3d3d' if bad else '#3a0ca3'))
        rrect(ctx, -330, -46, 660, 92, 46); ctx.set_line_width(4); col(ctx, GOLD); ctx.stroke()
        fill_ellipse(ctx, -280, 0, 32, 32, GOLD)
        text(ctx, 'ABC'[k], -280, 0, 34, '#111')
        text(ctx, o, 20, 0, fit_size(ctx, o, 520, 46), '#fff' if not bad else '#9a9a9a')
        ctx.restore()


def countdown(ctx, tg, t0, t1, cy_low=False):
    if not (t0 <= tg < t1 + 0.4):
        return
    n = 3 - min(2, int((tg - t0) / ((t1 - t0) / 3)))
    f = ((tg - t0) / ((t1 - t0) / 3)) % 1
    s = 1.4 - 0.4 * f
    cy = 1040 if cy_low else 760
    radial_glow(ctx, 540, cy, 200, RED, 0.35)
    ctx.save(); ctx.translate(540, cy); ctx.scale(s * 0.8, s * 0.8)
    text(ctx, str(n), 0, 0, 200, GOLD, outline='#000', ow=12)
    ctx.restore()
    ctx.new_path(); ctx.arc(540, cy, 150, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - f)); ctx.set_line_width(12); col(ctx, '#fff')
    ctx.stroke()


def score_chip(ctx, tg, pts):
    n = sum(1 for p in pts if tg > p)
    fill_rrect(ctx, 150, 1180, 230, 74, 37, '#111', 0.9)
    rrect(ctx, 150, 1180, 230, 74, 37); ctx.set_line_width(3); col(ctx, GOLD); ctx.stroke()
    text(ctx, f'WORD {max(1, min(5, n))}/5', 265, 1217, 32, GOLD)


PTS = [12.8, 38.8, 57.5, 74.4, 102.4]


def host(ctx, t, act='point', x=540, h=480, talk=True):
    draw_person(ctx, HOST, O_HOST, x, 1560, h, 'front', t, act, 'happy', talk=talk, phase=0.2)


def round_(ctx, t, tg, word, opts, correct, q_at, cd0, cd1, reveal_at, card_kind, card_mean):
    """question (choices) -> countdown -> reveal card."""
    if tg < cd0:
        quiz_stage(ctx, t)
        stamp(ctx, word, tg, q_at - 0.3, y=LY, size=fit_size(ctx, word, 680, 86), red=(-1,))
        choices(ctx, opts, tg, q_at + 0.6)
        host(ctx, t, 'point', x=830, h=420)
    elif tg < reveal_at:
        quiz_stage(ctx, t)
        choices(ctx, opts, tg, -99, correct)
        countdown(ctx, tg, cd0, reveal_at, cy_low=True)
        host(ctx, t, 'shrug', x=830, h=420, talk=False)


# ------------------------------------------------------------------ scenes
def s_intro(ctx, t, tg):
    quiz_stage(ctx, t)
    clan_line(ctx, t, tg, y=1560, h=330)
    if tg < 1.9:
        stamp(ctx, '5 WU-TANG WORDS', tg, 0.0, y=620, size=78, red=(-1,))
    elif tg < 6.4:
        label(ctx, 'YOU\'VE SAID ONE OF THEM', 'BUT WHERE DID IT COME FROM?', tg, 1.9, y=620)
    elif tg < 10.3:
        label(ctx, 'THE GAME', 'GUESS BEFORE I SAY IT · KEEP SCORE', tg, 6.4, y=620)
    else:
        stamp(ctx, 'REAL FANS GET 5/5', tg, 10.3, y=620, size=70, red=(-2, -1))


def s_w1(ctx, t, tg):
    if tg < 21.6:
        round_(ctx, t, tg, 'SHAOLIN', ['A KUNG FU MOVE', 'A TEMPLE', 'A PLACE IN NEW YORK'], 2, 12.9, 19.0, 21.0, 21.6, 'n.', '')
        score_chip(ctx, tg, PTS)
        return
    island(ctx, t)
    clan_line(ctx, t, tg, y=1560, h=340)
    score_chip(ctx, tg, PTS)
    if tg < 23.1:
        word_card(ctx, 'SHAOLIN', 'C', 'Staten Island', 540, 600, tg, 21.6)
    elif tg < 33.9:
        label(ctx, 'THE TEMPLE OF THE KUNG FU MOVIES', 'THEIR ISLAND = THEIR TEMPLE', tg, 23.1, y=LY)
    elif tg < 36.7:
        label(ctx, 'FROM STATEN ISLAND?', 'YOU\'RE FROM SHAOLIN', tg, 33.9, y=LY)
    else:
        stamp(ctx, '+1 POINT', tg, 36.7, y=LY, size=96, red=(-2, -1))


def s_w2(ctx, t, tg):
    if tg < 46.0:
        if tg < 43.3:
            quiz_stage(ctx, t)
            stamp(ctx, 'C.R.E.A.M.', tg, 38.8, y=LY, size=86, red=(-1,))
            host(ctx, t, 'point', x=540, h=480)
            if tg > 41.3:
                label(ctx, 'HINT', 'EVERYBODY WANTS IT', tg, 41.3, y=760)
        else:
            quiz_stage(ctx, t)
            countdown(ctx, tg, 43.3, 46.0)
            host(ctx, t, 'shrug', x=830, h=420, talk=False)
        score_chip(ctx, tg, PTS)
        return
    vgrad(ctx, 0, 0, W, H, [(0, '#1b4332'), (1, '#081c15')])
    money_rain(ctx, t, n=22, seed=12)
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    draw_person(ctx, METH, O_METH, 540, 1560, 540, 'front', t, 'mic', 'happy', talk=True, phase=0.2)
    score_chip(ctx, tg, PTS)
    if tg < 48.8:
        word_card(ctx, 'C.R.E.A.M.', 'money', 'Cash Rules Everything Around Me', 540, 600, tg, 46.0)
    elif tg < 54.3:
        text(ctx, 'LIFESTYLES OF THE MEGA RICH', 540, 760, 40, '#fff', outline='#000', ow=6)
        if tg > 51.5:
            line(ctx, 200, 760, 880, 760, 10, RED)
        label(ctx, 'THE TWIST', 'ITS FIRST TITLE', tg, 48.8, y=LY)
    else:
        stamp(ctx, 'NOT A LEGEND', tg, 54.3, y=LY, size=86, red=(-1,))


def s_w3(ctx, t, tg):
    if tg < 65.6:
        round_(ctx, t, tg, 'KILLA BEES', ['A GANG', 'A BAND', 'AN ARMY'], -1, 57.6, 62.9, 65.0, 65.6, '', '')
        score_chip(ctx, tg, PTS)
        return
    vgrad(ctx, 0, 0, W, H, [(0, '#ffd166'), (1, '#f77f00')])
    rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
    swarm(ctx, t, n=30)
    clan_line(ctx, t, tg, y=1560, h=330)
    score_chip(ctx, tg, PTS)
    if tg < 70.4:
        word_card(ctx, 'KILLA BEES', 'trick question', 'FAMILY: every friend + crew', 540, 600, tg, 65.6)
    else:
        stamp(ctx, 'A SWARM', tg, 70.4, y=LY, size=100, red=(-1,))


def s_w4(ctx, t, tg):
    if tg < 84.4:
        round_(ctx, t, tg, 'PEACE, GOD', ['A PRAYER', 'A GOODBYE', 'A HELLO'], 2, 74.5, 81.8, 83.8, 84.4, '', '')
        score_chip(ctx, tg, PTS)
        return
    if tg < 98.3:
        vgrad(ctx, 0, 0, W, H, [(0, '#0b132b'), (1, '#000000')])
        night_city(ctx, t, 1150, c='#14213d', win='#ffd166', seed=17)
        rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
        cipher_circle(ctx, t)
        score_chip(ctx, tg, PTS)
        if tg < 85.9:
            word_card(ctx, 'PEACE, GOD', 'C', 'a greeting', 540, 600, tg, 84.4)
        elif tg < 93.1:
            five_circle(ctx, 540, 760, 1.2, t)
            label(ctx, 'THE FIVE PERCENT NATION', 'CIPHER · DROPPING SCIENCE', tg, 85.9, y=LY)
        else:
            text(ctx, '9', 540, 780, 220, GOLD, outline='#000', ow=10)
            label(ctx, 'IN THEIR NUMBER SYSTEM', '9 = TO BRING INTO EXISTENCE', tg, 93.1, y=LY)
    else:
        quiz_stage(ctx, t)
        clan_line(ctx, t, tg, y=1560, h=360)
        score_chip(ctx, tg, PTS)
        if tg < 101.5:
            stamp(ctx, 'HOW MANY MEMBERS?', tg, 98.3, y=LY, size=62, red=(-1,))
        else:
            text(ctx, '9', 540, 800, 260, GOLD, outline='#000', ow=12)
            stamp(ctx, 'NINE', tg, 101.5, y=LY, size=110, red=(-1,))


def s_w5(ctx, t, tg):
    if tg < 109.3:
        quiz_stage(ctx, t)
        score_chip(ctx, tg, PTS)
        if tg < 106.5:
            stamp(ctx, 'THE HARDEST ONE', tg, 102.5, y=LY, size=70, red=(-1,), until=104.0)
            if tg > 104.0:
                stamp(ctx, '36 CHAMBERS', tg, 104.0, y=LY, size=86, red=(-1,))
            host(ctx, t, 'point', x=540, h=480)
        else:
            countdown(ctx, tg, 106.5, 108.7)
            host(ctx, t, 'shrug', x=830, h=420, talk=False)
        return
    if tg < 114.7:
        vgrad(ctx, 0, 0, W, H, [(0, '#f4a261'), (1, '#9d0208')])
        temple(ctx, 540, 1000, 0.9)
        rect(ctx, 0, 1150, W, H - 1150, '#6f4518')
        draw_person(ctx, MONK, O_MONK, 540, 1560, 520, 'front', t, 'punch', 'serious', phase=0.2)
        score_chip(ctx, tg, PTS)
        label(ctx, 'THE 36TH CHAMBER OF SHAOLIN', 'A MONK MASTERS 36 CHAMBERS', tg, 109.3, y=LY)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000000')])
        rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
        clan_line(ctx, t, tg, y=1560, h=340)
        n = int(clamp((tg - 115.0) / 4.0) * 9)
        for k in range(n):
            heart(ctx, 300 + (k % 3) * 240, 620 + (k // 3) * 130, 1.4 + 0.1 * math.sin(t * 6 + k))
        score_chip(ctx, tg, PTS)
        if tg > 119.5:
            text(ctx, '9 × 4 = 36', 540, 1040, 80, GOLD, outline='#000', ow=8)
        if tg < 122.4:
            label(ctx, 'FAN THEORY', '9 MEMBERS · 4 CHAMBERS PER HEART', tg, 114.8, y=LY)
        else:
            stamp(ctx, 'NOBODY KNOWS FOR SURE', tg, 122.4, y=LY, size=52, red=(-1,))


def s_score(ctx, t, tg):
    quiz_stage(ctx, t)
    rows = [('5 / 5', "YOU'RE FROM SHAOLIN", 127.9), ('3-4', "YOU'RE A KILLA BEE", 130.6), ('0', 'NOW YOU SPEAK WU', 133.7)]
    for k, (a, b, at) in enumerate(rows):
        if tg < at:
            continue
        p = ease_out_back(clamp((tg - at) / 0.35))
        ctx.save(); ctx.translate(540, 640 + k * 130); ctx.scale(p, p)
        fill_rrect(ctx, -340, -50, 680, 100, 16, '#3a0ca3')
        text(ctx, a, -230, 0, 48, GOLD)
        text(ctx, b, 90, 0, fit_size(ctx, b, 380, 36), '#fff')
        ctx.restore()
    host(ctx, t, 'cheer' if tg > 136.4 else 'point', x=540, h=420)
    if tg < 127.8:
        stamp(ctx, 'SCORE CHECK', tg, 126.8, y=LY, size=90, red=(-1,))
    elif tg > 136.4:
        stamp(ctx, 'COMMENT YOUR SCORE', tg, 136.4, y=LY, size=58, red=(-2, -1))


def s_outro(ctx, t, tg):
    stage_rig(ctx, t)
    outro_lines(ctx, t, GOLD, RED)
    lowrider_hop(ctx, 540, 1600, 320, '#111111', t, facing=1, period=1.4)


SLIDES = [
    dict(name='01_the_game', title='WU-TANG QUIZ', start=0.0, end=12.6, fn=s_intro, trivia=True),
    dict(name='02_word_1', title='WORD 1', start=12.6, end=38.6, fn=s_w1),
    dict(name='03_word_2', title='WORD 2', start=38.6, end=57.3, fn=s_w2),
    dict(name='04_word_3', title='WORD 3', start=57.3, end=74.2, fn=s_w3),
    dict(name='05_word_4', title='WORD 4', start=74.2, end=102.2, fn=s_w4),
    dict(name='06_word_5', title='WORD 5', start=102.2, end=126.5, fn=s_w5),
    dict(name='07_score_check', title='SCORE CHECK', start=126.5, end=137.7, fn=s_score),
    dict(name='08_stay_tuned', title='STAY TUNED', start=137.7, end=141.35, fn=s_outro),
]
