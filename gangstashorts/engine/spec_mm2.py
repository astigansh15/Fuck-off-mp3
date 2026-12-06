# WHO KILLED MR. PLATINUM? - PART 2 "The Interrogation"  (SKIT_DIR=mm2)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_mm_common.py')).read())
LABELS = {0: ('THE INTERROGATION', 'MURDER MYSTERY SKIT')}
SLANG = {1: ('HUH!', '= the boss grunt', 'MIAMI'), 2: ('BOYYY!', '= the hype-man yell', 'LONG ISLAND'),
         3: ('WOO-HAH!', '= hype battle cry', 'BROOKLYN'), 5: ('OKURRR', '= for real though', 'BRONX'),
         6: ('PLAYBOY', '= my guy', 'QUEENS'), 9: ('GOD', '= my brother', 'STATEN ISLAND'), 11: ('DOG', '= homie', 'DETROIT')}


def _vb_wings(ctx, t):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#ffe8d6'), (1, '#f4a261')])
    fill_ellipse(ctx, 540, 800, 260, 110, '#f8f9fa'); fill_ellipse(ctx, 540, 800, 220, 88, '#e9ecef')
    for k in range(6):
        x = 400 + k * 56; y = 790 + 18 * math.sin(k * 1.7)
        ctx.save(); ctx.translate(x, y); ctx.rotate(0.5 * math.sin(k))
        fill_ellipse(ctx, 0, 0, 34, 20, '#9c3d0f'); fill_ellipse(ctx, -6, -5, 14, 7, '#c4561f', 0.8)
        ctx.restore()
    for k in range(4):
        tt = (t * 0.6 + k / 4) % 1
        fill_ellipse(ctx, 440 + k * 70, 720 - tt * 120, 16 + tt * 20, 12 + tt * 14, '#ffffff', 0.5 * (1 - tt))
    fill_rrect(ctx, 330, 900, 420, 50, 10, '#111'); text(ctx, 'LEMON PEPPER + BBQ', 540, 925, 30, '#ffd166')


VISION = {1: (_vb_wings, 'THE "STAINS"')}
VSPAN = {}
OPEN_LOOP = {8: ('WHOSE GLITTER SHOES?', 640), 12: ('WHERE IS THE BODY?!', 1040)}
STEPS = [(300 + k * 75, 1745 - k * 9) for k in range(9)]


def _p_steps(ctx, t, tg):
    if tg >= LINES[7]['start']:
        glitter_steps(ctx, t, STEPS)


def _p_scene(ctx, t, tg):
    police_lights(ctx, t, a=0.14)
    chalk_outline(ctx)


GROUPS = [
    dict(lines=[0, 1, 2, 3], **with_odb(stage(['ROSS', 'ICET', 'FLAV'], [('BUSTA', 665)]), 415), bg='study', weather='indoor_storm', hand=('point',),
         ex='serious', title='THE INTERROGATION'),
    dict(lines=[4, 5, 6, 7, 8], **with_odb(stage(['CARDI', 'ICET', 'FIFTY'], [('MISSY', 415)]), 665), bg='study', weather='indoor_storm', sfx=[(7, 0.2, 'footsteps')], hand=(),
         ex='serious', props=_p_steps, title='SUSPECT #2'),
    dict(lines=[9, 10, 11, 12], **with_odb(stage([('ICET', 250), ('EM', 840)], [('CARDI', 400), ('GHOST', 680)]), 545),
         bg='mansion', weather='indoor_storm', sfx=[(9, -0.2, 'radio')], hand=(), ex='shock', props=_p_scene, title='THE BODY'),
]
LISTEN, ADDR = auto_social(GROUPS, {1: 'smirk', 2: 'happy', 3: 'smirk', 5: 'smirk', 6: 'smirk', 7: 'shock',
                                    8: 'worried', 9: 'worried', 12: 'shock'})
HOOK = dict(bg='mansion', weather='indoor_storm', people=[('ODB', 640, 1450, persp_h(1450), 'l', 'shock'), ('CARDI', 400, 1565, persp_h(1565), 'r', 'shock'), ('ICET', 250, 1670, H_FRONT, 'r', 'serious'),
                                  ('EM', 840, 1670, H_FRONT, 'l', 'shock')],
            props=_p_scene, vision=None, vx=540, promise=('THE BODY VANISHED', 'WHO TOOK IT?'),
            rewind='5 MINUTES EARLIER...', title='WHERE DID IT GO?!')
OUTRO = dict(cta='GLITTER', cta_sub='for PART 3', banner='TO BE CONTINUED...', title='PART 3 NEXT')
