# MURDER MYSTERY 2 - PART 3 "Habulan sa Tagaytay"  (ANDINGTV)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_seq_common.py')).read())
LABELS = {0: ('HABULAN SA TAGAYTAY', 'MURDER MYSTERY 2')}
SLANG = {5: ('JUSKO DAY', '= Diyos ko!', 'GAY LINGO'), 2: ('MGA LODS', '= mga idol', 'PINOY'), 3: ('GA', '= ba? / ha', 'BATANGAS'), 4: ('CHAROT', '= joke lang!', 'PINOY'),
         7: ('DAKPA', '= hulihin', 'CEBUANO'), 12: ('ALA EH', '= naku!', 'BATANGAS')}


def _vb_wax(ctx, t):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#fff3b0'), (1, '#ffd166')])
    fill_rrect(ctx, 330, 700, 110, 230, 14, '#fefae0'); fill_ellipse(ctx, 385, 700, 55, 14, '#f8f4e3')
    for dx, L in ((-40, 50), (10, 80), (40, 35)):
        fill_rrect(ctx, 385 + dx - 8, 700, 16, L, 8, '#fefae0')
    line(ctx, 385, 700, 385, 670, 3, '#333'); fill_ellipse(ctx, 385, 650, 14 + 3 * math.sin(t * 9), 26, '#ff9f1c'); fill_ellipse(ctx, 385, 658, 6, 12, '#fff3b0')
    vault(ctx, 680, 930, 1.5)
    text(ctx, '= KANDILA LANG!', 385, 970, 30, '#111'); text(ctx, '= NASA VAN', 680, 970, 30, '#111')


VISION = {6: (_vb_wax, 'ANG MGA EBIDENSYA')}
VSPAN = {}
OPEN_LOOP = {4: ('BUHAY PA SIYA?!', 640)}


def _p_ridge(ctx, t, tg):
    pass


def _p_bulalo(ctx, t, tg):
    van(ctx, 900, 1240, 0.9)
    vault(ctx, 930, 1420, 1.0)
    bulalo_table(ctx, 330, 1300, t)


def _p_end(ctx, t, tg):
    van(ctx, 900, 1240, 0.9)
    t0 = LINES[10]['start'] + 1.0
    if tg > t0:
        rnd = random.Random(5)
        for k in range(30):
            x = rnd.uniform(160, 920); sp = rnd.uniform(160, 260)
            y = 150 + ((tg - t0) * sp + rnd.uniform(0, 900)) % 1200
            ctx.save(); ctx.translate(x, y); ctx.rotate(0.6 * math.sin(tg * 3 + k))
            rect(ctx, -10, -5, 20, 10, rnd.choice(('#ffd60a', '#ff006e', '#3a86ff', '#80ffdb'))); ctx.restore()


GROUPS = [
    dict(lines=[0, 1, 2, 3], **stage(['COCO', 'PACMAN', 'JEO'], ['ANDING', 'SHI']), bg='tagaytay', hand=('point',), ex='serious',
         props=_p_ridge, title='HABULAN SA TAGAYTAY'),
    dict(lines=[4, 5, 6, 7, 8, 9], **stage(['VICE', 'PLATINUM', 'PACMAN'], ['COCO', 'SARA']), bg='tagaytay',
         sfx=[(6, -1.4, 'drumroll'), (6, 0.1, 'impact')], hand=('point',), ex='shock', props=_p_bulalo, title='PLOT TWIST'),
    dict(lines=[10, 11, 12], **stage(['COCO', 'PLATINUM', 'SARA', 'BBM'], ['ANDING', 'SHI', 'PACMAN'],
                                     [('VICE', 300), ('KIM', 460), ('MIKEE', 620), ('JEO', 780)], y_far=1470),
         bg='tagaytay', sfx=[(10, 1.0, 'cheer')], hand=(), ex='happy', props=_p_end, front=flash_end, title='CASE CLOSED'),
]
LISTEN, ADDR = auto_social(GROUPS, {2: 'smirk', 3: 'shock', 4: 'shock', 5: 'angry', 6: 'shock', 7: 'angry', 8: 'smirk', 9: 'happy'})
for _i in (10, 11, 12):
    LISTEN[_i] = {c: ('sad' if c == 'PLATINUM' else 'happy') for c in LISTEN[_i]}
HOOK = dict(bg='tagaytay', people=[('VICE', 290, 1670, H_FRONT, 'r', 'shock'), ('PLATINUM', 540, 1670, H_FRONT, 'front', 'smirk'),
                                   ('PACMAN', 790, 1670, H_FRONT, 'l', 'shock')],
            props=_p_bulalo, vision=None, vx=540, promise=('ANG HULING TWIST', 'WALANG NAKAHULA NITO'),
            rewind='2 MINUTO BAGO NITO...', title='PLOT TWIST?!')
OUTRO = dict(cta='CASE CLOSED', cta_sub='kung napanood mo lahat ng 3', banner='WAKAS', title='WAKAS', comment='COMMENT', on='sa')
