"""Scenes for: Wu-Tang slang, where the words came from (long-form, ~3:59)."""
from batch2_common import *
from scenes_nwa import label, stamp, night_city
from scenes_wu import (RZA, GZA, ODB, METH, RAE, GHOST, DECK, UGOD, MASTA, MONK, SWORD, O_RZA, O_GZA, O_ODB, O_METH,
                       O_RAE, O_GHOST, O_DECK, O_UGOD, O_MASTA, O_MONK, O_SWORD, CLAN, temple, vhs, tv, mini_fight,
                       album_36, clan_line)

PREFIX = 'gangstashorts_wu_slang'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#ffcc00', red='#d62828', black='#0b0b0b')
RED = '#d62828'
GOLD = '#ffcc00'
LY = 470


# ------------------------------------------------------------------ props
def word_card(ctx, word, kind, meaning, x, y, tg, appear, w=760):
    """Dictionary-style slang card."""
    if tg < appear:
        return
    p = ease_out_back(clamp((tg - appear) / 0.4))
    ctx.save(); ctx.translate(x, y); ctx.scale(p, p)
    fill_rrect(ctx, -w / 2 + 8, -102, w, 230, 12, '#000', 0.4)
    fill_rrect(ctx, -w / 2, -110, w, 230, 12, '#fdf6e3')
    rect(ctx, -w / 2, -110, 18, 230, GOLD)
    text(ctx, word, -w / 2 + 44, -40, fit_size(ctx, word, w - 190, 84), '#111', align='left')
    text(ctx, kind, w / 2 - 30, -78, 26, '#8d6e63', align='right', bold=False)
    text(ctx, meaning, -w / 2 + 44, 58, fit_size(ctx, meaning, w - 80, 44), '#7a1f2b', align='left')
    ctx.restore()


def island(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#ffb703'), (0.5, '#fb8500'), (1, '#023047')])
    for k in range(6):
        y = 1000 + k * 30
        rect(ctx, 0, y + 6 * math.sin(t * 2 + k), W, 14, '#219ebc', 0.5)
    rect(ctx, 0, 1000, W, 200, '#023047', 0.6)
    poly(ctx, [(140, 1010), (300, 900), (520, 880), (760, 920), (940, 1010)], '#2d6a4f')
    temple(ctx, 540, 900, 0.55)
    # ferry crossing
    fx = 200 + ((t * 40) % 800)
    fill_rrect(ctx, fx - 90, 1070, 180, 40, 8, '#f77f00')
    rect(ctx, fx - 60, 1040, 120, 30, '#fcbf49')
    rect(ctx, 0, 1200, W, H - 1200, '#1b263b')
    birds(ctx, t, n=5, y0=520, seed=7)


def money_rain(ctx, t, n=16, seed=3):
    rng = random.Random(seed)
    for k in range(n):
        x = rng.uniform(160, 920)
        y = 260 + ((rng.uniform(0, 1200) + t * rng.uniform(80, 140)) % 1200)
        ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(t * 2 + k) * 0.6)
        fill_rrect(ctx, -34, -16, 68, 32, 3, '#2d6a4f')
        fill_rrect(ctx, -28, -11, 56, 22, 3, '#95d5b2')
        text(ctx, '$', 0, 0, 20, '#1b4332')
        ctx.restore()


def bee(ctx, x, y, s, t, k=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    flap = abs(math.sin(t * 30 + k))
    fill_ellipse(ctx, -8, -18, 14, 10 * flap + 3, '#e0fbfc', 0.8)
    fill_ellipse(ctx, 8, -18, 14, 10 * flap + 3, '#e0fbfc', 0.8)
    fill_ellipse(ctx, 0, 0, 22, 14, GOLD)
    for d in (-8, 4):
        rect(ctx, d, -13, 5, 26, '#111')
    fill_ellipse(ctx, 22, 0, 8, 8, '#111')
    ctx.restore()


def swarm(ctx, t, n=26, cx=540, cy=800, r=300, seed=5):
    rng = random.Random(seed)
    for k in range(n):
        a = rng.uniform(0, 2 * math.pi) + t * rng.uniform(0.6, 1.6)
        rr = r * rng.uniform(0.3, 1.0)
        bee(ctx, cx + rr * math.cos(a), cy + rr * 0.6 * math.sin(a), rng.uniform(0.8, 1.4), t, k)


def heart(ctx, x, y, s, c=RED, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(0, 18)
    ctx.curve_to(-40, -10, -20, -40, 0, -20); ctx.curve_to(20, -40, 40, -10, 0, 18); ctx.close_path()
    col(ctx, c, a); ctx.fill()
    ctx.restore()


def book(ctx, x, y, s, title, t):
    ctx.save(); ctx.translate(x, y + 6 * math.sin(t * 2)); ctx.scale(s, s)
    fill_rrect(ctx, -130, -170, 260, 340, 10, '#111')
    rect(ctx, -130, -170, 24, 340, GOLD)
    for i, wd in enumerate(title.split()):
        text(ctx, wd, 10, -70 + i * 50, 40, GOLD)
    ctx.restore()


def comic(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    fill_rrect(ctx, -90, -120, 180, 240, 6, '#e63946')
    fill_rrect(ctx, -75, -100, 150, 90, 4, '#ffd166')
    star(ctx, 0, -55, 34, 14, 5, t, '#e63946')
    text(ctx, 'POW!', 0, 50, 40, '#ffd166', outline='#111', ow=5)
    ctx.restore()


def five_circle(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    fill_ellipse(ctx, 0, 0, 90, 90, '#111')
    ctx.new_path(); ctx.arc(0, 0, 84, 0, 2 * math.pi); ctx.set_line_width(6); col(ctx, GOLD); ctx.stroke()
    text(ctx, '5%', 0, 0, 56, GOLD)
    ctx.restore()


def chef_hat(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rect(ctx, -40, -20, 80, 24, '#f8f9fa')
    for dx in (-30, 0, 30):
        fill_ellipse(ctx, dx, -40, 30, 30, '#f8f9fa')
    ctx.restore()


def cipher_circle(ctx, t, cx=540, cy=1450, r=330):
    people = CLAN[:7]
    for k, (P, O) in enumerate(people):
        a = math.pi * (0.1 + 0.8 * k / (len(people) - 1))
        x = cx + r * math.cos(a + math.pi)
        y = cy + 60 * math.sin(a)
        rapping = int(t * 0.7) % len(people) == k
        draw_person(ctx, P, O, x, y + 110, 430, 'front', t, 'mic' if rapping else 'clap', 'happy', talk=rapping, phase=k * 0.3)


def grammy_stage(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#3d2b1f'), (1, '#0b0b0b')])
    spots(ctx, [300, 540, 780], 1150, 260, t)
    rect(ctx, 0, 1150, W, H - 1150, '#7a1f2b')
    fill_rrect(ctx, 640, 1000, 120, 160, 8, '#5c3a12')
    line(ctx, 700, 1000, 700, 900, 6, '#adb5bd')


# ------------------------------------------------------------------ scenes
def s_hook(ctx, t, tg):
    island(ctx, t)
    if tg < 12.2:
        clan_line(ctx, t, tg, y=1560, h=360)
        if tg < 3.6:
            label(ctx, 'STATEN ISLAND', 'NEW YORK · 1993', tg, 0.1, y=620)
        elif tg < 8.8:
            label(ctx, 'NINE RAPPERS', 'A LANGUAGE NOBODY ELSE KNEW', tg, 3.6, y=620)
        else:
            word_card(ctx, 'SHAOLIN', 'n.', 'Staten Island', 540, 640, tg, 8.8)
    elif tg < 20.2:
        money_rain(ctx, t)
        clan_line(ctx, t, tg, y=1560, h=360)
        if tg < 15.8:
            word_card(ctx, 'C.R.E.A.M.', 'n.', 'money', 540, 640, tg, 12.2)
        else:
            label(ctx, '30 YEARS LATER', 'THE WORLD STILL TALKS LIKE THEM', tg, 15.8, y=620)
    else:
        for k in range(3):
            xx = 420 + k * 120 - ((tg * 220) % 120)
            poly(ctx, [(xx, 760), (xx + 60, 720), (xx + 60, 800)], GOLD, 0.9)
        draw_person(ctx, RZA, O_RZA, 540, 1560, 520, 'front', t, 'point', 'happy', phase=0.2)
        if tg < 22.7:
            stamp(ctx, 'WHERE DID IT COME FROM?', tg, 20.2, y=620, size=56, red=(-1,))
        else:
            stamp(ctx, 'BACK TO THE WU', tg, 22.7, y=620, size=80, red=(-1,))


def s_manual(ctx, t, tg):
    studio_gear(ctx, t)
    if tg < 39.6:
        draw_person(ctx, RZA, O_RZA, 300, 1560, 500, 'r', t, 'idle_talk', 'happy', talk=True, phase=0.2)
        if tg < 31.0:
            book(ctx, 760, 820, 1.0, 'THE WU-TANG MANUAL', t)
            label(ctx, "RZA'S BOOK", 'THE WU-TANG MANUAL', tg, 27.3, y=LY)
        else:
            items = [(vhs, 'KUNG FU'), (comic, None), (None, 'STREETS'), (five_circle, None)]
            for k in range(4):
                if tg < 31.4 + k * 1.8:
                    continue
                x, y = 640 + (k % 2) * 220, 700 + (k // 2) * 300
                if k == 0:
                    vhs(ctx, x, y, 1.0, 'KUNG FU MOVIES', RED)
                elif k == 1:
                    comic(ctx, x, y, 0.9, t)
                elif k == 2:
                    fill_rrect(ctx, x - 90, y - 110, 180, 220, 8, '#6c757d')
                    for r in range(3):
                        for c in range(2):
                            rect(ctx, x - 60 + c * 70, y - 85 + r * 60, 40, 40, '#ffd166' if (r + c + int(t)) % 3 == 0 else '#343a40')
                    text(ctx, 'STREETS', x, y + 140, 28, GOLD)
                else:
                    five_circle(ctx, x, y, 1.0, t)
            label(ctx, 'FOUR SOURCES', 'KUNG FU · COMICS · STREETS · FIVE PERCENT', tg, 31.0, y=LY)
    else:
        draw_person(ctx, RAE, O_RAE, 540, 1560, 560, 'front', t, 'point', 'happy', talk=True, phase=0.2)
        if tg > 43.0:
            chef_hat(ctx, 540, 1000 - 6 * math.sin(t * 3), 1.3)
        if tg < 43.1:
            label(ctx, 'ONE MEMBER', 'MADE MORE SLANG THAN ANYBODY', tg, 39.6, y=LY)
        else:
            stamp(ctx, 'RAEKWON THE CHEF', tg, 43.1, y=LY, size=70, red=(-2, -1))


def s_shaolin(ctx, t, tg):
    if tg < 55.4:
        vgrad(ctx, 0, 0, W, H, [(0, '#f4a261'), (1, '#9d0208')])
        temple(ctx, 540, 1000, 0.9)
        rect(ctx, 0, 1150, W, H - 1150, '#6f4518')
        for k in range(3):
            draw_person(ctx, MONK, O_MONK, 280 + k * 260, 1560, 430, 'front', t, 'punch' if k % 2 else 'guard', 'serious',
                        phase=k * 0.4)
        if tg < 50.4:
            word_card(ctx, 'SHAOLIN', 'word #1', 'the kung fu temple', 540, 560, tg, 47.8)
        else:
            label(ctx, 'IN THE KUNG FU MOVIES', 'THE TEMPLE WHERE WARRIORS TRAIN', tg, 50.4, y=LY)
    else:
        island(ctx, t)
        clan_line(ctx, t, tg, y=1560, h=340)
        if tg < 61.4:
            label(ctx, 'STATEN ISLAND', 'CUT OFF BY WATER', tg, 55.4, y=LY)
        elif tg < 64.1:
            label(ctx, 'ONLY BY FERRY', 'OR BY BRIDGE', tg, 61.4, y=LY)
        elif tg < 68.1:
            word_card(ctx, 'SHAOLIN LAND', 'n.', 'their island, renamed', 540, 560, tg, 64.1)
        else:
            stamp(ctx, 'EVERYONE A WARRIOR', tg, 68.1, y=LY, size=62, red=(-1,))


def s_cream(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#1b4332'), (1, '#081c15')])
    money_rain(ctx, t, n=20, seed=8)
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    if tg < 77.6:
        draw_person(ctx, METH, O_METH, 540, 1560, 540, 'front', t, 'mic', 'happy', talk=True, phase=0.2)
        if tg < 74.7:
            word_card(ctx, 'C.R.E.A.M.', 'word #2', 'money', 540, 560, tg, 71.2)
        else:
            label(ctx, 'CASH RULES', 'EVERYTHING AROUND ME', tg, 74.7, y=LY)
    elif tg < 89.2:
        studio_gear(ctx, t)
        draw_person(ctx, RZA, O_RZA, 540, 1560, 520, 'front', t, 'desk', 'happy', phase=0.2)
        if tg < 83.8:
            label(ctx, '1994', 'THE BEAT WAS ALREADY YEARS OLD', tg, 77.6, y=LY)
        else:
            text(ctx, 'LIFESTYLES OF THE MEGA RICH', 540, 760, 40, '#fff', outline='#000', ow=6)
            if tg > 85.5:
                line(ctx, 200, 760, 880, 760, 10, RED)
            label(ctx, 'THE TWIST', 'ITS FIRST TITLE', tg, 83.8, y=LY)
    else:
        draw_person(ctx, RAE, O_RAE, 260, 1560, 480, 'r', t, 'mic', 'serious', talk=True, phase=0.2)
        draw_person(ctx, DECK, O_DECK, 540, 1560, 470, 'front', t, 'mic', 'serious', talk=True, phase=0.5)
        draw_person(ctx, METH, O_METH, 820, 1560, 490, 'l', t, 'mic', 'happy', talk=True, phase=0.8)
        if tg < 94.0:
            label(ctx, 'RAEKWON + INSPECTAH DECK', 'METHOD MAN ON THE HOOK', tg, 89.2, y=LY)
        elif tg < 98.4:
            label(ctx, '"CREAM" = MONEY', 'ALL OVER THE WORLD', tg, 94.0, y=LY)
        else:
            label(ctx, 'TIME MAGAZINE', 'ALL-TIME 100 GREATEST SONGS', tg, 98.4, y=LY)


def s_chambers(ctx, t, tg):
    if tg < 117.4:
        vgrad(ctx, 0, 0, W, H, [(0, '#f4a261'), (1, '#9d0208')])
        temple(ctx, 540, 1000, 0.9)
        rect(ctx, 0, 1150, W, H - 1150, '#6f4518')
        draw_person(ctx, MONK, O_MONK, 540, 1560, 520, 'front', t, 'punch', 'serious', phase=0.2)
        if tg < 107.5:
            word_card(ctx, '36 CHAMBERS', 'word #3', 'mastery', 540, 560, tg, 103.9)
        elif tg < 114.5:
            label(ctx, 'THE 36TH CHAMBER OF SHAOLIN', 'A MONK MASTERS 36 CHAMBERS', tg, 107.5, y=LY)
        else:
            stamp(ctx, 'NOW ABOUT RAP', tg, 114.5, y=LY, size=78, red=(-1,))
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000000')])
        rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
        clan_line(ctx, t, tg, y=1560, h=340)
        n = int(clamp((tg - 118.0) / 4.0) * 9)
        for k in range(n):
            heart(ctx, 300 + (k % 3) * 240, 620 + (k // 3) * 130, 1.4 + 0.1 * math.sin(t * 6 + k))
        if tg > 122.5:
            text(ctx, '9 × 4 = 36', 540, 1040, 80, GOLD, outline='#000', ow=8)
        if tg < 126.9:
            label(ctx, 'FAN THEORY', '9 MEMBERS · 4 CHAMBERS IN EVERY HEART', tg, 117.5, y=LY)
        else:
            album_36(ctx, 540, 820, 0.7, t)
            label(ctx, 'NOBODY KNOWS FOR SURE', 'THE WU LIKE IT THAT WAY', tg, 126.9, y=LY)


def s_bees(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#ffd166'), (1, '#f77f00')])
    for k in range(8):
        x, y = 200 + (k % 4) * 230, 640 + (k // 4) * 200
        poly(ctx, [(x + 60 * math.cos(a), y + 60 * math.sin(a)) for a in [i * math.pi / 3 for i in range(6)]], '#e09f3e', 0.6)
    rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
    swarm(ctx, t)
    clan_line(ctx, t, tg, y=1560, h=330)
    if tg < 133.4:
        word_card(ctx, 'KILLA BEES', 'word #4', 'the whole Wu family', 540, 560, tg, 130.4)
    elif tg < 140.3:
        label(ctx, 'FRIENDS + SIDE GROUPS', 'ALL CALLED KILLA BEES', tg, 133.4, y=LY)
    else:
        stamp(ctx, 'A SWARM', tg, 140.3, y=LY, size=96, red=(-1,))


def s_names(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3d2b1f'), (1, '#0b0b0b')])
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    tv(ctx, 540, 760, 520, 340, t, mini_fight)
    if tg < 145.5:
        stamp(ctx, 'THEN THE NAMES', tg, 143.6, y=LY, size=80, red=(-1,))
        clan_line(ctx, t, tg, y=1560, h=330)
    elif tg < 149.1:
        draw_person(ctx, GHOST, O_GHOST, 540, 1560, 520, 'front', t, 'guard', 'angry', phase=0.2)
        label(ctx, 'GHOSTFACE KILLAH', 'FROM A KUNG FU FILM VILLAIN', tg, 145.5, y=LY)
    elif tg < 154.1:
        draw_person(ctx, MASTA, O_MASTA, 540, 1560, 520, 'front', t, 'punch', 'serious', phase=0.2)
        label(ctx, 'MASTA KILLA', 'THE HERO OF "THE 36TH CHAMBER"', tg, 149.1, y=LY)
    elif tg < 161.0:
        vhs(ctx, 840, 1060, 0.9, 'METHOD MAN 1979', RED)
        draw_person(ctx, METH, O_METH, 480, 1560, 540, 'front', t, 'mic', 'happy', talk=True, phase=0.2)
        label(ctx, 'METHOD MAN', 'A 1979 KUNG FU MOVIE', tg, 154.1, y=LY)
    else:
        clan_line(ctx, t, tg, y=1560, h=330)
        stamp(ctx, 'EVERY NAME = A STYLE', tg, 161.0, y=LY, size=60, red=(-1,))


def s_peace(ctx, t, tg):
    night = tg > 172.4
    if not night:
        vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000000')])
        rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
        draw_person(ctx, RAE, O_RAE, 360, 1560, 500, 'r', t, 'hip', 'happy', talk=True, phase=0.2)
        draw_person(ctx, GZA, O_GZA, 720, 1560, 500, 'l', t, 'hip', 'happy', talk=True, phase=0.5)
        if tg < 169.8:
            word_card(ctx, 'PEACE, GOD', 'word #5', 'a greeting', 540, 560, tg, 164.1)
        else:
            five_circle(ctx, 540, 820, 1.2, t)
            label(ctx, 'FROM THE FIVE PERCENT NATION', '', tg, 169.8, y=LY)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#0b132b'), (1, '#000000')])
        night_city(ctx, t, 1150, c='#14213d', win='#ffd166', seed=17)
        rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
        cipher_circle(ctx, t)
        if tg < 180.1:
            word_card(ctx, 'CIPHER', 'n.', 'a circle of people rapping', 540, 560, tg, 172.5)
        elif tg < 188.1:
            text(ctx, '9', 540, 820, 220, GOLD, outline='#000', ow=10)
            label(ctx, 'SUPREME MATHEMATICS', '9 = TO BRING INTO EXISTENCE', tg, 180.1, y=LY)
        else:
            stamp(ctx, 'THE WU HAD NINE', tg, 188.1, y=LY, size=76, red=(-1,))


def s_ruckus(ctx, t, tg):
    stage_rig(ctx, t)
    moving_beams(ctx, t, n=4, top=240, bottom=1150, a=0.12)
    for k, (P, O) in enumerate(CLAN[:5]):
        draw_person(ctx, P, O, 230 + k * 155, 1150 - 10 * abs(math.sin(t * 6 + k)), 340, 'front', t, 'cheer' if k % 2 else 'mic',
                    'angry', talk=True, phase=k * 0.3)
    crowd_backs(ctx, t, 91, acts=('hands_up', 'cheer'))
    lowrider_lane(ctx, t, 1805, n=2, L=280, seed=13)
    if tg < 194.3:
        word_card(ctx, 'THE RUCKUS', 'word #6', 'chaos · trouble · noise', 540, 560, tg, 191.9)
    elif tg < 198.7:
        label(ctx, '"BRING DA RUCKUS"', 'TRACK 1 ON THE FIRST ALBUM', tg, 194.3, y=LY)
    elif tg < 201.9:
        stamp(ctx, 'CHAOS. TROUBLE. NOISE.', tg, 198.7, y=LY, size=56, red=(-1,))
    else:
        stamp(ctx, 'THEY BROUGHT IT', tg, 201.9, y=LY, size=76, red=(-1,))


def s_children(ctx, t, tg):
    grammy_stage(ctx, t)
    draw_person(ctx, Person('#f1c27d', 'long', '#b5651d', female=True, lashes=True), O_(shirt='#111', pants='#111', shoes='#111',
                tag='WINNER'), 300, 1560, 440, 'r', t, 'shrug', 'shock', phase=0.4)
    draw_person(ctx, ODB, O_ODB, 700, 1560, 520, 'front', t, 'point' if tg < 211.2 else 'mic', 'happy', talk=tg > 211.2, phase=0.2)
    if tg < 211.2:
        label(ctx, 'THE GRAMMYS · 1998', "ODB WALKS ON DURING SOMEONE ELSE'S SPEECH", tg, 205.0, y=LY)
    elif tg < 217.2:
        stamp(ctx, 'FOR THE CHILDREN', tg, 213.0, y=LY, size=72, red=(-2, -1))
    else:
        label(ctx, 'A CATCHPHRASE', 'FANS STILL REPEAT', tg, 217.2, y=LY)


def s_club(ctx, t, tg):
    if tg < 228.0:
        vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000000')])
        rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
        fill_rrect(ctx, 400, 560, 280, 600, 10, '#5c3a22')
        fill_rrect(ctx, 490, 640, 100, 30, 6, '#111' if int(t * 2) % 2 else GOLD)
        draw_person(ctx, RZA, O_RZA, 260, 1560, 480, 'r', t, 'idle_talk', 'happy', talk=True, phase=0.2)
        draw_person(ctx, Person('#c68642', 'short', '#111'), O_(shirt='#3a86ff', pants='#111', shoes='#fff', tag='FAN'),
                    820, 1560, 440, 'l', t, 'cheer_one' if tg > 224.5 else 'stand', 'happy', phase=0.5)
        if tg < 223.3:
            stamp(ctx, 'WHAT DID IT DO?', tg, 221.0, y=LY, size=72, red=(-1,))
        else:
            label(ctx, 'A SECRET CLUB', 'KNOW THE WORDS = YOU\'RE IN', tg, 223.3, y=LY)
    else:
        island(ctx, t)
        clan_line(ctx, t, tg, y=1560, h=360)
        for k in range(0, H, 9):
            rect(ctx, 0, k, W, 2, '#000', 0.06)
        if tg < 233.0:
            label(ctx, 'REMEMBER 1993?', 'NINE RAPPERS · A NEW LANGUAGE', tg, 228.1, y=LY)
        else:
            stamp(ctx, 'WORLD SPEAKS SHAOLIN', tg, 233.0, y=LY, size=56, red=(-1,))


def s_outro(ctx, t, tg):
    stage_rig(ctx, t)
    outro_lines(ctx, t, GOLD, RED)
    lowrider_hop(ctx, 540, 1600, 320, '#111111', t, facing=1, period=1.4)


SLIDES = [
    dict(name='01_shaolin_1993', title='STATEN ISLAND', start=0.0, end=27.1, fn=s_hook, trivia=True),
    dict(name='02_the_manual', title='THE WU MANUAL', start=27.1, end=47.3, fn=s_manual),
    dict(name='03_shaolin', title='SHAOLIN', start=47.3, end=70.8, fn=s_shaolin),
    dict(name='04_cream', title='C.R.E.A.M.', start=70.8, end=103.4, fn=s_cream),
    dict(name='05_36_chambers', title='36 CHAMBERS', start=103.4, end=130.0, fn=s_chambers),
    dict(name='06_killa_bees', title='KILLA BEES', start=130.0, end=143.4, fn=s_bees),
    dict(name='07_the_names', title='THE NAMES', start=143.4, end=163.3, fn=s_names),
    dict(name='08_peace_god', title='PEACE, GOD', start=163.3, end=191.2, fn=s_peace),
    dict(name='09_the_ruckus', title='THE RUCKUS', start=191.2, end=204.5, fn=s_ruckus),
    dict(name='10_for_the_children', title='FOR THE CHILDREN', start=204.5, end=220.6, fn=s_children),
    dict(name='11_secret_club', title='SECRET CLUB', start=220.6, end=235.6, fn=s_club),
    dict(name='12_stay_tuned', title='STAY TUNED', start=235.6, end=239.31, fn=s_outro),
]
