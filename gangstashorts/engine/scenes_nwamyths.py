"""Scenes for: N.W.A myth vs fact (structure D variation, ~2:06)."""
from batch2_common import *
from scenes_nwa import (label, stamp, night_city, envelope, letter_page, cassette, museum, courtroom_bg, bench, police_lights,
                        CUBE, EAZY, DRE, REN, YELLA, COP, COP2, FRIEND, O_CUBE, O_EAZY, O_DRE, O_REN, O_YELLA, O_COP, O_FRIEND,
                        O_JUDGE)

PREFIX = 'gangstashorts_nwa_myths'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#f2c14e', red='#e63946', black='#0b0b0b')
RED = '#e63946'
GOLD = '#f2c14e'
LY = 470
GROUP = [(CUBE, O_CUBE), (EAZY, O_EAZY), (DRE, O_DRE), (REN, O_REN), (YELLA, O_YELLA)]


# ------------------------------------------------------------------ props
def myth_bg(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#1b263b'), (1, '#0b0b0b')])
    for k in range(30):
        x = 160 + (k * 97) % 760
        y = 300 + (k * 173 + int(t * 30)) % 1100
        text(ctx, '?', x, y, 40, '#415a77', a=0.35)
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    radial_glow(ctx, 540, 1380, 520, '#ffd166', 0.22)


def myth_card(ctx, n, claim, tg, appear):
    if tg < appear:
        return
    p = ease_out_back(clamp((tg - appear) / 0.4))
    ctx.save(); ctx.translate(540, 760); ctx.rotate(-0.03); ctx.scale(p, p)
    fill_rrect(ctx, -380, -170, 760, 340, 14, '#000', 0.4)
    fill_rrect(ctx, -390, -180, 760, 340, 14, '#fdf6e3')
    text(ctx, f'MYTH #{n}', -340, -120, 40, RED, align='left')
    lines = claim.split('|')
    for i, l in enumerate(lines):
        text(ctx, l, -10, -30 + i * 80, fit_size(ctx, l, 680, 64), '#111')
    ctx.restore()


def verdict(ctx, word, tg, appear, c=RED):
    if tg < appear:
        return
    p = clamp((tg - appear) / 0.18)
    s = 2.4 - 1.4 * p
    ctx.save(); ctx.translate(560, 790); ctx.rotate(-0.22); ctx.scale(s, s)
    w = text_w(ctx, word, 110) + 80
    rrect(ctx, -w / 2, -80, w, 160, 18); ctx.set_line_width(14); col(ctx, c, 0.92 * p); ctx.stroke()
    text(ctx, word, 0, 0, 110, c, a=0.92 * p)
    ctx.restore()


def tally(ctx, tg, marks):
    fill_rrect(ctx, 150, 1180, 300, 74, 37, '#111', 0.9)
    rrect(ctx, 150, 1180, 300, 74, 37); ctx.set_line_width(3); col(ctx, GOLD); ctx.stroke()
    f = sum(1 for a, k in marks if tg > a and k == 'F')
    h = sum(1 for a, k in marks if tg > a and k == 'H')
    text(ctx, f'MYTHS {f}  ·  HALF {h}', 300, 1217, 28, GOLD)


MARKS = [(12.5, 'F'), (38.6, 'H'), (57.4, 'F'), (76.7, 'F'), (99.2, 'F')]


def round_bg_cards(ctx, t, tg, n, claim, card_at, verdict_word, verdict_at, vc=RED):
    myth_bg(ctx, t)
    myth_card(ctx, n, claim, tg, card_at)
    verdict(ctx, verdict_word, tg, verdict_at, vc)
    for k, (P, O) in enumerate(GROUP[:3]):
        draw_person(ctx, P, O, 280 + k * 260, 1560, 380, 'front', t, 'shrug' if tg < verdict_at else 'point', 'serious',
                    phase=k * 0.3)
    tally(ctx, tg, MARKS)


# ------------------------------------------------------------------ scenes
def s_intro(ctx, t, tg):
    myth_bg(ctx, t)
    for k, (P, O) in enumerate(GROUP):
        draw_person(ctx, P, O, 200 + k * 170, 1560, 380, 'front', t, 'stand' if k % 2 else 'shrug', 'serious', phase=k * 0.3)
    if tg < 5.0:
        stamp(ctx, 'MYTH VS FACT', tg, 0.0, y=620, size=92, red=(-1,))
    elif tg < 7.7:
        label(ctx, 'N.W.A\'S MOST DANGEROUS SONG', 'SOME TRUE · SOME TOTAL MYTHS', tg, 5.0, y=620)
    else:
        stamp(ctx, "LET'S FIND OUT", tg, 7.7, y=620, size=80, red=(-1,))


def s_m1(ctx, t, tg):
    if tg < 15.7:
        round_bg_cards(ctx, t, tg, 1, 'THE FBI|BANNED THE SONG', 9.0, 'FALSE', 12.5)
        return
    vgrad(ctx, 0, 0, W, H, [(0, '#1d3557'), (1, '#0b0b0b')])
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    tally(ctx, tg, MARKS)
    if tg < 24.7:
        envelope(ctx, 540, 820, 1.4, t)
        draw_person(ctx, Person('#f1c27d', 'short', '#4a3a2a', glasses=True, build=1.1),
                    O_(shirt='#f1faee', jacket='#1d3557', pants='#1d3557', shoes='#111', tag='FBI', collar=True, sleeves='long',
                       acc=('fbi',)), 820, 1560, 460, 'l', t, 'write', 'serious', phase=0.2)
        label(ctx, 'AUGUST 1989', 'A LETTER FROM AN FBI ASSISTANT DIRECTOR', tg, 15.8, y=LY)
    else:
        letter_page(ctx, 540, 560, 460, 520, tg, 24.8, hi=(3, 26.0))
        draw_person(ctx, CUBE, O_CUBE, 230, 1560, 420, 'r', t, 'point', 'angry', phase=0.2)
        draw_person(ctx, EAZY, O_EAZY, 850, 1560, 400, 'l', t, 'shrug', 'neutral', phase=0.5)
        if tg < 29.4:
            label(ctx, 'IT SAID', '"ADVOCATING VIOLENCE IS WRONG"', tg, 24.8, y=LY)
        elif tg < 31.2:
            stamp(ctx, 'A LETTER. NOT A BAN.', tg, 29.4, y=LY, size=60, red=(-1,))
        else:
            label(ctx, 'IT NEVER EVEN', 'NAMED THE SONG', tg, 31.2, y=LY)


def s_m2(ctx, t, tg):
    if tg < 39.4:
        round_bg_cards(ctx, t, tg, 2, 'ARRESTED ON STAGE|IN DETROIT', 33.7, 'HALF TRUE', 38.6, '#ffb703')
        return
    tally(ctx, tg, MARKS)
    if tg < 46.5:
        stage_rig(ctx, t)
        police_lights(ctx, t, a=0.18)
        for k, (P, O) in enumerate(GROUP[:3]):
            draw_person(ctx, P, O, 300 + k * 220, 1150, 340, 'front', t, 'mic', 'angry', talk=True, phase=k * 0.3)
        draw_person(ctx, COP, O_COP, 200, 1560, 480, 'r', t, 'push', 'angry', phase=0.2)
        draw_person(ctx, COP2, O_COP, 880, 1560, 480, 'l', t, 'point', 'angry', phase=0.5)
        crowd_backs(ctx, t, 77, acts=('hands_up', 'cheer'))
        if tg < 44.1:
            label(ctx, 'JOE LOUIS ARENA', 'TOLD NOT TO PLAY IT · THEY DID', tg, 39.5, y=LY)
        else:
            stamp(ctx, 'SHOW SHUT DOWN', tg, 44.1, y=LY, size=74, red=(-1,))
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#3d2b1f'), (1, '#0b0b0b')])
        fill_rrect(ctx, 300, 600, 480, 120, 10, '#6f4518')
        text(ctx, 'HOTEL LOBBY', 540, 660, 40, GOLD)
        rect(ctx, 0, 1150, W, H - 1150, '#7a1f2b')
        police_lights(ctx, t, a=0.14)
        draw_person(ctx, COP, O_COP, 280, 1560, 480, 'r', t, 'point', 'serious', phase=0.2)
        draw_person(ctx, CUBE, O_CUBE, 620, 1560, 440, 'l', t, 'hands_up', 'worried', phase=0.4)
        draw_person(ctx, REN, O_REN, 820, 1560, 430, 'l', t, 'hands_up', 'worried', phase=0.6)
        if tg < 50.4:
            label(ctx, 'THEY GOT OUT', 'POLICE WAITED AT THE HOTEL', tg, 46.6, y=LY)
        else:
            stamp(ctx, 'NEVER CHARGED', tg, 50.4, y=LY, size=78, red=(-1,))


def s_m3(ctx, t, tg):
    if tg < 58.3:
        round_bg_cards(ctx, t, tg, 3, 'NO RADIO =|THE ALBUM FLOPPED', 53.3, 'FALSE', 57.4)
        return
    tally(ctx, tg, MARKS)
    if tg < 63.0:
        vgrad(ctx, 0, 0, W, H, [(0, '#3c096c'), (1, '#10002b')])
        rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
        for k, nm in enumerate(('RADIO', 'MTV')):
            x = 360 + k * 360
            fill_rrect(ctx, x - 110, 700, 220, 160, 14, '#495057')
            text(ctx, nm, x, 780, 40, '#fff')
            ctx.new_path(); ctx.arc(x, 780, 120, 0, 2 * math.pi); ctx.set_line_width(14); col(ctx, RED); ctx.stroke()
            line(ctx, x - 85, 865, x + 85, 695, 14, RED)
        draw_person(ctx, EAZY, O_EAZY, 540, 1560, 460, 'front', t, 'shrug', 'neutral', phase=0.2)
        label(ctx, 'NO RADIO · NO MTV', '', tg, 58.4, y=LY)
    else:
        stage_rig(ctx, t)
        cassette(ctx, 540, 760, 1.0, t)
        cx, cy = 540 + 0, 980
        fill_ellipse(ctx, cx, cy + 20, 110, 110, '#e9ecef')
        fill_ellipse(ctx, cx, cy + 20, 30, 30, '#495057')
        text(ctx, 'PLATINUM', cx, cy + 160, 40, GOLD, outline='#000', ow=6)
        for k, (P, O) in enumerate(GROUP):
            draw_person(ctx, P, O, 200 + k * 170, 1560, 360, 'front', t, 'cheer' if k % 2 else 'cheer_one', 'happy', phase=k * 0.3)
        if tg < 67.0:
            label(ctx, 'STRAIGHT OUTTA COMPTON', 'PLATINUM · 1989', tg, 63.0, y=LY)
        elif tg < 71.0:
            label(ctx, '1,000,000 COPIES', 'ALMOST NO RADIO PLAY', tg, 67.0, y=LY)
        else:
            stamp(ctx, 'FREE PROMOTION', tg, 71.0, y=LY, size=74, red=(-1,))


def s_m4(ctx, t, tg):
    if tg < 77.7:
        round_bg_cards(ctx, t, tg, 4, 'DR. DRE|WROTE THE SONG', 73.5, 'FALSE', 76.7)
        return
    tally(ctx, tg, MARKS)
    if tg < 81.2:
        courtroom_bg(ctx, t)
        draw_person(ctx, DRE, O_JUDGE, 540, 1420, 520, 'front', t, 'gavel', 'serious', phase=0.2)
        bench(ctx, 540, 1180, 620)
        label(ctx, 'DRE = THE JUDGE', 'BEAT WITH DJ YELLA', tg, 77.8, y=640)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#ffb703'), (1, '#e85d04')])
        rect(ctx, 0, 1150, W, H - 1150, '#6c757d')
        fill_rrect(ctx, 700, 1000, 150, 170, 10, '#495057')
        for k in range(3):
            fill_rrect(ctx, 720 + k * 30, 940 - 20 * math.sin(t * 2 + k), 60, 70, 3, '#fdfaf2')
        draw_person(ctx, CUBE, O_CUBE, 380, 1560, 520, 'r', t, 'write' if tg < 89.4 else 'shrug', 'angry', phase=0.2)
        if tg > 93.4:
            draw_person(ctx, FRIEND, O_FRIEND, 820, 1560, 470, 'l', t, 'point', 'happy', phase=0.5)
        if tg < 89.4:
            label(ctx, 'ICE CUBE · AGE 19', 'WROTE IT AFTER A POLICE STOP', tg, 81.3, y=LY)
        elif tg < 93.4:
            stamp(ctx, 'INTO THE TRASH', tg, 89.4, y=LY, size=80, red=(-1,))
        else:
            label(ctx, 'A FRIEND', 'PULLED IT BACK OUT', tg, 93.4, y=LY)


def s_m5(ctx, t, tg):
    if tg < 100.1:
        round_bg_cards(ctx, t, tg, 5, 'THE FBI LETTER|WAS FORGOTTEN', 95.5, 'FALSE', 99.2)
        return
    tally(ctx, tg, MARKS)
    vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000000')])
    museum(ctx, 540, 1150, 1.4)
    spots(ctx, [540], 1150, 300, t)
    letter_page(ctx, 540, 560, 360, 420, tg, 100.2)
    for k, (P, O) in enumerate(GROUP[:4]):
        draw_person(ctx, P, O, 230 + k * 210, 1600, 360, 'front', t, 'clap', 'happy', phase=k * 0.3)
    if tg < 105.7:
        label(ctx, 'ON DISPLAY', 'ROCK AND ROLL HALL OF FAME · CLEVELAND', tg, 102.1, y=LY)
    else:
        stamp(ctx, 'N.W.A INDUCTED 2016', tg, 105.7, y=LY, size=60, red=(-1,))


def s_score(ctx, t, tg):
    myth_bg(ctx, t)
    tally(ctx, tg, MARKS)
    for k, (P, O) in enumerate(GROUP):
        draw_person(ctx, P, O, 200 + k * 170, 1560, 380, 'front', t, 'cheer' if tg > 114.2 else 'stand', 'happy', phase=k * 0.3)
    if tg < 111.7:
        stamp(ctx, 'FINAL SCORE', tg, 109.8, y=620, size=90, red=(-1,))
    elif tg < 114.2:
        text(ctx, '4 MYTHS · 1 HALF TRUTH', 540, 780, 50, GOLD, outline='#000', ow=8)
        label(ctx, 'THE FINAL SCORE', '', tg, 111.7, y=620)
    elif tg < 119.3:
        label(ctx, 'THE SONG NOBODY COULD STOP', 'NOT POLICE · NOT RADIO · NOT THE FBI', tg, 114.2, y=620)
    else:
        stamp(ctx, 'WHICH DID YOU BELIEVE?', tg, 119.3, y=620, size=54, red=(-1,))


def s_outro(ctx, t, tg):
    stage_rig(ctx, t)
    outro_lines(ctx, t, GOLD, RED)
    lowrider_hop(ctx, 540, 1600, 320, '#111111', t, facing=1, period=1.4)


SLIDES = [
    dict(name='01_myth_vs_fact', title='MYTH VS FACT', start=0.0, end=8.8, fn=s_intro, trivia=True),
    dict(name='02_myth_1', title='MYTH #1', start=8.8, end=33.4, fn=s_m1),
    dict(name='03_myth_2', title='MYTH #2', start=33.4, end=53.0, fn=s_m2),
    dict(name='04_myth_3', title='MYTH #3', start=53.0, end=73.2, fn=s_m3),
    dict(name='05_myth_4', title='MYTH #4', start=73.2, end=95.2, fn=s_m4),
    dict(name='06_myth_5', title='MYTH #5', start=95.2, end=109.5, fn=s_m5),
    dict(name='07_final_score', title='FINAL SCORE', start=109.5, end=121.9, fn=s_score),
    dict(name='08_stay_tuned', title='STAY TUNED', start=121.9, end=125.59, fn=s_outro),
]
