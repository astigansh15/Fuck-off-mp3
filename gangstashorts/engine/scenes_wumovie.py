"""Scenes for: Wu-Tang told by the movie that named them (structure F object narrator, ~2:37)."""
from batch2_common import *
from scenes_nwa import label, stamp, night_city
from scenes_wu import (RZA, ODB, MONK, SWORD, LORD, O_RZA, O_ODB, O_MONK, O_SWORD, O_LORD, CLAN, temple, marquee, tv,
                       mini_fight, clan_line, album_36, sword)

PREFIX = 'gangstashorts_wu_movie'
LOOP_BORDER = 'flush'
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#ffcc00', red='#d62828', black='#0b0b0b')
RED = '#d62828'
GOLD = '#ffcc00'
LY = 470
REVEAL = 143.1


# ------------------------------------------------------------------ the narrator: a film reel that "talks"
def reel(ctx, x, y, s, t, tg, talking=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    pulse = 1 + (0.05 * abs(math.sin(t * 9)) if talking else 0)
    radial_glow(ctx, 0, 0, 170, GOLD, 0.35)
    ctx.save(); ctx.scale(pulse, pulse); ctx.rotate(t * 0.8)
    fill_ellipse(ctx, 0, 0, 110, 110, '#343a40')
    fill_ellipse(ctx, 0, 0, 100, 100, '#495057')
    for k in range(6):
        a = k * math.pi / 3
        fill_ellipse(ctx, 55 * math.cos(a), 55 * math.sin(a), 24, 24, '#212529')
    fill_ellipse(ctx, 0, 0, 16, 16, '#adb5bd')
    ctx.restore()
    # film strip trailing
    for k in range(6):
        fill_rrect(ctx, 95 + k * 46, 60 + k * 12, 42, 34, 3, '#111')
        rect(ctx, 101 + k * 46, 66 + k * 12, 30, 22, '#ffd166', 0.55)
    if tg < REVEAL:
        text(ctx, '?', 0, 0, 90, GOLD, outline='#000', ow=8)
    ctx.restore()


def narrator_tag(ctx, tg):
    """small reel in the corner while it narrates over other scenes."""
    pass


def projector_beam(ctx, t, x=920, y=420):
    poly(ctx, [(x, y), (140, 520), (140, 1100)], '#fff3b0', 0.10 + 0.04 * math.sin(t * 20))
    fill_rrect(ctx, x - 40, y - 40, 120, 80, 8, '#343a40')


def theater(ctx, t, crowd=0):
    vgrad(ctx, 0, 0, W, H, [(0, '#1a0f0a'), (1, '#000000')])
    fill_rrect(ctx, 160, 500, 760, 460, 6, '#0b0b0b')
    rect(ctx, 140, 470, 800, 30, '#7a1f2b'); rect(ctx, 140, 960, 800, 30, '#7a1f2b')
    for k in range(8):
        for r in range(3):
            fill_rrect(ctx, 170 + k * 95, 1180 + r * 120, 80, 70, 10, '#7a1f2b')
    rect(ctx, 0, 1150, W, 10, '#3d0b12')


def screen_content(ctx, t, kind):
    ctx.save(); rrect(ctx, 170, 510, 740, 440, 4); ctx.clip()
    vgrad(ctx, 170, 510, 740, 440, [(0, '#f4a261'), (1, '#9d0208')])
    if kind == 'fight':
        temple(ctx, 540, 860, 0.45)
        mini_fight(ctx, 540, 760, 400, 300, t)
    elif kind == 'lord':
        draw_person(ctx, LORD, O_LORD, 540, 940, 360, 'front', t, 'point', 'angry', talk=True, phase=0.2)
    for k in range(0, 440, 6):
        rect(ctx, 170, 510 + k, 740, 2, '#000', 0.10)
    ctx.restore()


# ------------------------------------------------------------------ scenes
def s_intro(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#03045e'), (1, '#000000')])
    particles(ctx, t, n=24, seed=5, c='#ffcc00', a=0.35)
    rect(ctx, 0, 1150, W, H - 1150, '#111')
    reel(ctx, 540, 900, 1.4, t, tg)
    if tg < 2.5:
        stamp(ctx, 'NOBODY REMEMBERS MY NAME', tg, 0.0, y=620, size=46, red=(-1,))
    elif tg < 6.0:
        label(ctx, 'BUT YOU KNOW', 'THE NAME I GAVE AWAY', tg, 2.6, y=620)
    elif tg < 13.4:
        label(ctx, 'BORN IN HONG KONG · 1983', 'NOBODY IN AMERICA CARED', tg, 6.0, y=620)
    else:
        vgrad(ctx, 0, 0, W, 1150, [(0, '#10002b'), (1, '#000000')])
        night_city(ctx, t, 1150, c='#10002b', win='#ff006e', seed=4)
        marquee(ctx, 380, 700, 400, 'KUNG FU DOUBLE FEATURE', t)
        marquee(ctx, 720, 860, 360, 'SHAOLIN TONIGHT', t, '#ff006e')
        cars_pass(ctx, t, 1290, n=2, L=260, seed=42)
        reel(ctx, 540, 1100, 0.6, t, tg)
        label(ctx, '42ND STREET', 'THE CHEAPEST THEATERS IN NEW YORK', tg, 13.4, y=620)


def s_cousins(ctx, t, tg):
    theater(ctx, t)
    projector_beam(ctx, t)
    screen_content(ctx, t, 'fight')
    if tg < 24.4:
        label(ctx, 'EVERY NIGHT', 'PLAYING TO ALMOST NOBODY', tg, 19.2, y=LY - 30)
    else:
        p = clamp((tg - 24.4) / 3)
        draw_person(ctx, RZA, O_RZA, lerp(260, 400, p), 1560, 460, 'back', t, 'walk' if p < 1 else 'stand', 'serious', phase=0.2)
        draw_person(ctx, ODB, O_ODB, lerp(420, 640, p), 1580, 460, 'back', t, 'walk' if p < 1 else 'cheer_one', 'happy', phase=0.6)
        if tg < 34.8:
            label(ctx, '1992', 'TWO COUSINS FROM STATEN ISLAND', tg, 24.4, y=LY - 30)
        elif tg < 39.4:
            label(ctx, 'ROBERT + RUSSELL', 'THE RZA + OL\' DIRTY BASTARD', tg, 34.8, y=LY - 30)
        else:
            stamp(ctx, 'THEY STUDIED ME', tg, 39.4, y=LY - 30, size=72, red=(-1,))


def s_plot(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#f4a261'), (1, '#9d0208')])
    temple(ctx, 540, 1000, 0.9)
    rect(ctx, 0, 1150, W, H - 1150, '#6f4518')
    reel(ctx, 900, 1210, 0.45, t, tg)
    if tg < 53.4:
        draw_person(ctx, MONK, O_MONK, 300, 1560, 480, 'r', t, 'punch', 'angry', phase=0.2)
        draw_person(ctx, SWORD, O_SWORD, 760, 1560, 480, 'l', t, 'guard', 'angry', phase=0.6)
        sword(ctx, 760, 1560, 480, -0.4, -1, glint=abs(math.sin(t * 3)))
        if tg < 46.1:
            label(ctx, 'MY STORY', '', tg, 43.5, y=LY)
        else:
            label(ctx, 'SHAOLIN FISTS', 'VS WU-TANG SWORDS', tg, 46.1, y=LY)
    elif tg < 60.2:
        draw_person(ctx, LORD, O_LORD, 540, 1560, 540, 'front', t, 'point', 'angry', talk=True, phase=0.2)
        label(ctx, 'AN EVIL LORD', 'TRICKS THEM INTO FIGHTING', tg, 53.4, y=LY)
    else:
        draw_person(ctx, MONK, O_MONK, 380, 1560, 470, 'r', t, 'punch', 'serious', phase=0.2)
        draw_person(ctx, SWORD, O_SWORD, 700, 1560, 470, 'r', t, 'punch', 'serious', phase=0.5)
        sword(ctx, 700, 1560, 470, -0.3, 1, glint=abs(math.sin(t * 3)))
        if tg > 67.6:
            draw_person(ctx, LORD, O_LORD, 900, 1560, 420, 'l', t, 'flinch', 'pain', phase=0.4, alpha=0.8)
        if tg < 72.5:
            label(ctx, 'THE HEROES COMBINE', 'THEIR STYLES', tg, 60.2, y=LY)
        else:
            stamp(ctx, 'TWO STYLES. ONE TEAM.', tg, 72.5, y=LY, size=60, red=(-1,))


def s_clan(ctx, t, tg):
    if tg < 94.4:
        vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000000')])
        moving_beams(ctx, t, n=4, top=240, bottom=1150, colors=('#ffcc00', '#ff006e', '#3a86ff', '#8338ec'), a=0.1)
        rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
        reel(ctx, 880, 700, 0.5, t, tg)
        if tg < 83.3:
            draw_person(ctx, RZA, O_RZA, 540, 1560, 540, 'front', t, 'walk', 'serious', phase=0.2)
            if tg < 81.9:
                label(ctx, 'THAT NIGHT', 'MY NAME IN HIS HEAD', tg, 76.1, y=LY)
            else:
                stamp(ctx, 'WU-TANG', tg, 81.9, y=LY, size=110, red=(-1,))
        else:
            clan_line(ctx, t, tg, y=1560, h=360)
            if tg < 89.4:
                label(ctx, 'NINE YOUNG MEN', 'EACH WITH A NEW NAME', tg, 83.3, y=LY)
            else:
                temple(ctx, 540, 1050, 0.6)
                label(ctx, 'STATEN ISLAND', '= SHAOLIN, LIKE MY TEMPLE', tg, 89.4, y=LY)
    else:
        studio_gear(ctx, t)
        draw_person(ctx, RZA, O_RZA, 540, 1560, 540, 'front', t, 'desk' if tg > 97.4 else 'cheer_one', 'happy', phase=0.2)
        reel(ctx, 860, 700, 0.55, t, tg)
        if tg < 97.4:
            label(ctx, 'ROBERT = THE RZA', 'THE ABBOT', tg, 94.4, y=LY)
        elif tg < 102.2:
            label(ctx, 'MY VOICE', 'BETWEEN THEIR VERSES', tg, 97.4, y=LY)
        else:
            stamp(ctx, 'MY SWORDS, THEIR BEATS', tg, 102.2, y=LY, size=56, red=(-1,))


def s_legacy(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000000')])
    spots(ctx, [300, 540, 780], 1150, 260, t)
    rect(ctx, 0, 1150, W, H - 1150, '#1a1a1a')
    if tg < 118.5:
        album_36(ctx, 540, 780, 0.75, t)
        clan_line(ctx, t, tg, y=1560, h=340)
        if tg < 112.8:
            label(ctx, '1993', '"ENTER THE WU-TANG"', tg, 108.1, y=LY)
        elif tg < 114.6:
            stamp(ctx, 'PLATINUM', tg, 112.8, y=LY, size=96, red=(-1,))
        else:
            label(ctx, 'LIBRARY OF CONGRESS', 'KEPT FOREVER', tg, 114.6, y=LY)
    else:
        stage_rig(ctx, t)
        clan_line(ctx, t, tg, y=1150, h=320)
        crowd_backs(ctx, t, 55, acts=('hands_up', 'cheer'))
        label(ctx, '2026', 'ROCK AND ROLL HALL OF FAME', tg, 118.5, y=LY)


def s_forgotten(ctx, t, tg):
    theater(ctx, t)
    projector_beam(ctx, t)
    screen_content(ctx, t, 'lord')
    reel(ctx, 540, 1350, 0.6, t, tg)
    if tg < 128.5:
        label(ctx, 'AND ME?', 'MOST PEOPLE HAVE NEVER SEEN ME', tg, 124.6, y=LY - 30)
    elif tg < 131.1:
        label(ctx, 'SOME FANS', "DON'T KNOW I EXIST", tg, 128.5, y=LY - 30)
    else:
        for k, (P, O) in enumerate(CLAN[:5]):
            draw_person(ctx, P, O, 200 + k * 170, 1600, 330, 'front', t, 'cheer_one', 'happy', phase=k * 0.3)
        stamp(ctx, 'WU-TANG FOREVER', tg, 131.1, y=LY - 30, size=70, red=(-1,))


def s_reveal(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3d0b12'), (1, '#000000')])
    particles(ctx, t, n=30, seed=7, c=GOLD, a=0.4)
    rect(ctx, 0, 1150, W, H - 1150, '#111')
    reel(ctx, 540, 820, 1.5, t, tg, talking=tg < 152.0)
    if tg < 143.1:
        stamp(ctx, 'SO WHO AM I?', tg, 140.0, y=LY, size=86, red=(-1,))
    elif tg < 145.1:
        stamp(ctx, "I'M A MOVIE", tg, 143.1, y=LY, size=90, red=(-1,))
    else:
        fill_rrect(ctx, 240, 1060, 600, 110, 10, RED)
        text(ctx, 'SHAOLIN AND WU TANG · 1983', 540, 1115, 38, '#fff')
        label(ctx, 'THE CHEAP KUNG FU FILM', 'THAT NAMED THE CLAN', tg, 147.4, y=LY)


def s_outro(ctx, t, tg):
    stage_rig(ctx, t)
    outro_lines(ctx, t, GOLD, RED)
    lowrider_hop(ctx, 540, 1600, 320, '#111111', t, facing=1, period=1.4)


SLIDES = [
    dict(name='01_who_am_i', title='WHO AM I?', start=0.0, end=19.0, fn=s_intro, trivia=True),
    dict(name='02_two_cousins', title='1992', start=19.0, end=43.3, fn=s_cousins),
    dict(name='03_my_story', title='MY STORY', start=43.3, end=75.8, fn=s_plot),
    dict(name='04_the_clan', title='THE CLAN', start=75.8, end=107.8, fn=s_clan),
    dict(name='05_the_legacy', title='THE LEGACY', start=107.8, end=124.4, fn=s_legacy),
    dict(name='06_forgotten', title='AND ME?', start=124.4, end=139.8, fn=s_forgotten),
    dict(name='07_the_reveal', title='THE REVEAL', start=139.8, end=152.3, fn=s_reveal),
    dict(name='08_stay_tuned', title='STAY TUNED', start=152.3, end=156.66, fn=s_outro),
]
