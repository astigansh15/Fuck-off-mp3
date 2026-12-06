# WHO KILLED MR. PLATINUM? - PART 1 "Lights Out"  (SKIT_DIR=mm1)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_mm_common.py')).read())
LABELS = {0: ('WHO KILLED MR. PLATINUM?', 'MURDER MYSTERY SKIT')}
SLANG = {1: ('OKURRR', '= for real though', 'BRONX'), 2: ('BOSS', '= the big man in charge', 'MIAMI'),
         3: ('YEAH BOYYY!', '= let\'s gooo!', 'LONG ISLAND'), 4: ('SON', '= my man', 'STATEN ISLAND'), 8: ('WHAT UP DOE', "= what's up", 'DETROIT'),
         9: ('SUSPECT', '= could be the killer', 'COP TALK')}


def _vb_check(ctx, t):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#d8f3dc'), (1, '#95d5b2')])
    fill_rrect(ctx, 240, 640, 600, 250, 12, '#fefae0')
    text(ctx, 'PLATINUM RECORDS', 540, 690, 30, '#1b4332')
    text(ctx, 'PAY TO: RICK ROSS', 420, 760, 26, '#111')
    text(ctx, '$0.00', 700, 760, 44, '#d00000')
    text(ctx, '2006', 700, 840, 26, '#555')
    line(ctx, 280, 900, 800, 640, 10, '#d00000', 0.8)


def _vb_clock(ctx, t):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#212529'), (1, '#000')])
    fill_ellipse(ctx, 540, 765, 175, 175, '#ffd166'); fill_ellipse(ctx, 540, 765, 155, 155, '#fefae0')
    for k in range(12):
        a = k * PI / 6
        line(ctx, 540 + 135 * math.sin(a), 765 - 135 * math.cos(a), 540 + 150 * math.sin(a), 765 - 150 * math.cos(a), 6, '#111')
    line(ctx, 540, 765, 540, 640, 10, '#111'); line(ctx, 540, 765, 540, 670, 14, '#111')
    text(ctx, '12', 540, 660, 34, '#d00000')


VISION = {2: (_vb_check, 'SINCE 2006'), 12: (_vb_clock, 'STOPPED AT 12')}
VSPAN = {}
OPEN_LOOP = {8: ('WHO DID IT?!', 640), 12: ("WHY 12 O'CLOCK?!", 1040)}


def _p_host(ctx, t, tg):      # Platinum toasting at the centre until the lights go out
    if tg < LINES[8]['start']:
        draw_person(ctx, PLATINUM_P, PLATINUM_O, 540, 1620, persp_h(1620), 'front', t, 'cheer_one', 'smirk', phase=0.2)


def _blackout(ctx, t, tg, li, pos):
    a0, a1 = LINES[6]['start'] - 0.1, LINES[8]['start']
    if tg >= a1:
        platinum_down(ctx, t)
    if a0 <= tg < a1 + 0.35:
        a = 0.93 if tg < a1 else (0.93 if int(tg * 14) % 2 else 0.3)
        rect(ctx, 0, 0, W, H, '#020205', a)
        if tg < a1:
            for n, (x, y, h) in pos.items():       # only eyes blinking in the dark
                hh = h * getattr(CAST[n][0], 'height', 1.0)
                if int(tg * 3 + x) % 7:
                    for dx in (-14, 14):
                        fill_ellipse(ctx, x + dx, y - hh * 0.86, 8, 6, '#ffffff')


def _p_cops(ctx, t, tg):
    police_lights(ctx, t, a=0.16)


def _body(ctx, t, tg, li, pos):
    platinum_down(ctx, t)


GROUPS = [
    dict(lines=[0, 1, 2, 3, 4], **with_odb(stage(['CARDI', 'PLATINUM', 'ROSS'], ['FLAV', 'METH']), 540), bg='mansion', weather='indoor_storm', hand=(),
         ex='happy', title='THE MANSION PARTY'),
    dict(lines=[5, 6, 7, 8], **with_odb(stage([('CARDI', 250), ('EM', 830)], [('FLAV', 400), ('ROSS', 650)], [('PLATINUM', 540)], y_far=1620), 760),
         bg='mansion', weather='indoor_storm', sfx=[(6, 0.1, 'boom'), (8, 0.0, 'gasp')], custom=('PLATINUM',), hand=(), ex='shock', props=_p_host, front=_blackout, title='LIGHTS OUT'),
    dict(lines=[9, 10, 11, 12], **with_odb(stage([('ICET', 250), ('ROSS', 840)], [('CARDI', 400), ('FLAV', 680)], [('METH', 545)], y_far=1480), 765, 1440),
         bg='mansion', weather='indoor_storm', sfx=[(9, -0.3, 'siren'), (10, 0.2, 'radio'), (11, 0.3, 'shutter')], hand=('point',), ex='worried', props=_p_cops, front=_body, title='THE DETECTIVE'),
]
LISTEN, ADDR = auto_social(GROUPS, {0: 'smirk', 2: 'smirk', 3: 'happy', 4: 'worried', 5: 'angry', 8: 'shock',
                                    9: 'worried', 11: 'shock', 12: 'shock'})
HOOK = dict(bg='mansion', weather='indoor_storm', people=[('ODB', 680, 1450, persp_h(1450), 'l', 'shock'), ('CARDI', 540, 1565, persp_h(1565), 'l', 'shock'), ('ICET', 260, 1670, H_FRONT, 'r', 'serious'),
                                  ('ROSS', 830, 1670, H_FRONT, 'l', 'worried')],
            front=lambda ctx, t, tg: platinum_down(ctx, t), props=_p_cops,
            vision=None, vx=540, promise=('A MURDER AT THE MANSION', 'CAN YOU SOLVE IT?'), rewind='10 MINUTES EARLIER...',
            title='WHO DID IT?!')
OUTRO = dict(cta='SUSPECT', cta_sub='for PART 2', banner='TO BE CONTINUED...', title='PART 2 NEXT')
