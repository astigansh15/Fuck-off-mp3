# WHO KILLED MR. PLATINUM? - PART 3 "Case Closed"  (SKIT_DIR=mm3)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_mm_common.py')).read())
LABELS = {0: ('FOLLOW THE GLITTER', 'MURDER MYSTERY SKIT')}
SLANG = {1: ('757', '= Virginia area code', 'VIRGINIA'), 2: ('GOD', '= my brother', 'STATEN ISLAND'), 11: ('SON', '= my man', 'STATEN ISLAND'), 3: ('PLAYBOY', '= my guy', 'QUEENS'),
         5: ('OKURRR', '= for real though', 'BRONX'), 7: ('ROYALTIES', '= money owed to artists', 'MUSIC BIZ'),
         8: ('BOSS', '= the big man in charge', 'MIAMI'), 10: ('CASE CLOSED', '= mystery solved', 'COP TALK')}


def _vb_reveal(ctx, t):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#fff3b0'), (1, '#ffd166')])
    ctx.save(); ctx.translate(380, 800); ctx.rotate(-0.15)
    fill_rrect(ctx, -55, -120, 110, 200, 26, KETCHUP); rect(ctx, -22, -175, 44, 60, KETCHUP); rect(ctx, -24, -195, 48, 22, '#f8f9fa')
    rect(ctx, -55, -60, 110, 60, '#f8f9fa'); text(ctx, 'KETCHUP', 0, -30, 22, KETCHUP)
    ctx.restore()
    fill_rrect(ctx, 560, 800, 220, 70, 30, '#ced4da'); fill_rrect(ctx, 560, 850, 240, 26, 10, '#adb5bd')
    for k in range(9):
        s = 0.5 + 0.5 * math.sin(t * 6 + k * 1.3)
        star(ctx, 580 + k * 24, 790 + 40 * math.sin(k * 2.1) + 30, 9 * s + 3, 3, 4, 0.0, '#ffffff')
    text(ctx, '= FAKE BLOOD', 380, 940, 30, '#111'); text(ctx, '= HIS SHOES', 670, 940, 30, '#111')


VISION = {6: (_vb_reveal, 'THE CLUES')}
VSPAN = {}
OPEN_LOOP = {4: ("HE'S ALIVE?!", 640)}
STEPS = [(380 + k * 57, 1700 - k * 60) for k in range(10)]     # leads to the pool-house door


def _p_steps(ctx, t, tg):
    glitter_steps(ctx, t, STEPS)


def _p_house(ctx, t, tg):
    glitter_steps(ctx, t, STEPS[-4:])
    ketchup_bottle(ctx, 880, 1720, label=True, rot=0.0)


def _p_cash(ctx, t, tg):
    t0 = LINES[10]['start'] + 1.5
    if tg < t0:
        return
    rnd = random.Random(5)
    for k in range(26):
        x = rnd.uniform(180, 900); sp = rnd.uniform(160, 260)
        y = 200 + ((tg - t0) * sp + rnd.uniform(0, 900)) % 1300
        ctx.save(); ctx.translate(x, y); ctx.rotate(0.6 * math.sin(tg * 3 + k))
        fill_rrect(ctx, -30, -14, 60, 28, 3, '#95d5b2'); text(ctx, '$', 0, 0, 20, '#1b4332'); ctx.restore()


GROUPS = [
    dict(lines=[0, 1, 2, 3], **with_odb(stage(['MISSY', 'ICET', 'FIFTY'], [('GHOST', 415)]), 665), bg='pool', weather='storm', hand=(),
         ex='worried', props=_p_steps, title='THE POOL HOUSE'),
    dict(lines=[4, 5, 6, 7, 8, 9], **with_odb(stage(['CARDI', 'PLATINUM', 'ICET'], [('ROSS', 415), ('FLAV', 665)]), 860, 1440), bg='pool', weather='storm', sfx=[(6, -1.4, 'drumroll'), (6, 0.1, 'impact')],
         hand=('point',), ex='shock', props=_p_house, title='PLOT TWIST'),
    dict(lines=[10, 11, 12], **with_odb(stage(['CARDI', 'ICET', 'PLATINUM', 'METH'], ['ROSS', 'FLAV', 'MISSY'], [('EM', 255), ('GHOST', 635), ('FIFTY', 825)], y_far=1470), 445, 1455),
         bg='mansion', weather='indoor_storm', pose={'ODB': ('hold_up', 'champagne')}, sfx=[(10, 1.5, 'cash'), (11, 0.4, 'cheer')], hand=(), ex='happy', props=_p_cash, front=flash_end, title='CASE CLOSED'),
]
LISTEN, ADDR = auto_social(GROUPS, {2: 'smirk', 4: 'shock', 5: 'angry', 6: 'shock', 7: 'angry', 8: 'smirk', 9: 'happy',
                                    10: {'PLATINUM': 'sad'}, 11: {'PLATINUM': 'sad'}, 12: {'PLATINUM': 'sad'}})
for _i in (10, 11, 12):
    LISTEN[_i] = {c: ('sad' if c == 'PLATINUM' else 'happy') for c in LISTEN[_i]}
HOOK = dict(bg='pool', weather='storm', people=[('ODB', 665, 1480, persp_h(1480), 'l', 'shock'), ('CARDI', 290, 1670, H_FRONT, 'r', 'shock'), ('PLATINUM', 540, 1670, H_FRONT, 'front', 'smirk'),
                               ('ICET', 790, 1670, H_FRONT, 'l', 'shock')],
            props=_p_house, vision=None, vx=540, promise=('THE FINAL TWIST', 'NOBODY SAW THIS COMING'),
            rewind='2 MINUTES EARLIER...', title='PLOT TWIST?!')
OUTRO = dict(cta='CASE CLOSED', cta_sub='if you watched all 3', banner='THE END', title='THE END')
