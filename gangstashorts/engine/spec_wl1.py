# ANG WHITE LADY NG BALETE DRIVE - PART 1 "Ang Multo sa Balete"  (ANDINGTV)
PET_SEED = 1
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_wl_common.py')).read())
LABELS = {0: ('ANG WHITE LADY', 'NG BALETE DRIVE')}
SLANG = {0: ('DAY', '= tawag sa babae', 'CEBUANO'), 2: ('MGA LODS', '= mga idol', 'PINOY'), 4: ('WIZ KO BET', '= ayoko nito', 'GAY LINGO'),
         6: ('DILI GYUD', '= hindi talaga', 'CEBUANO'), 7: ('ALA EH', '= naku, grabe!', 'BATANGAS'), 10: ('MGA BEKS', '= mga kaibigan', 'GAY LINGO'),
         12: ('TABANG', '= tulong!', 'CEBUANO')}


def _vb_memory(ctx, t):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#0b132b'), (1, '#1c2541')])
    balete_tree(ctx, 420, VBY1 - 10, 520, t)
    ghost(ctx, 650, VBY1 - 120, 1.0, t)
    fog_band(ctx, t, VBY1 - 180, VBY1 - 40, 0.2, 6)


VISION = {8: (_vb_memory, 'KAGABI SA BALETE')}
VSPAN = {}
OPEN_LOOP = {9: ('ANO ANG NASA PUNO?!', 640), 12: ('MULTO BA TALAGA?!', 860)}


def _p_gate(ctx, t, tg):
    lantern(ctx, floor_x(-1.2, WALL), WALL - 2.2 * ppm(WALL), 1.0, t)
    fog_band(ctx, t, 1300, 1700, 0.08, 6)


def _p_car(ctx, t, tg):
    red_car(ctx, floor_x(4.3, 1240), 1240, 0.75, t, fog=False)     # a quiet clue: her red car
    fog_band(ctx, t, 1300, 1700, 0.08, 6)


def _p_ghost(ctx, t, tg):
    t0 = LINES[9]['start'] + 1.2
    if tg > t0:
        a = min(1.0, (tg - t0) / 0.8)
        ghost(ctx, 300 + 30 * math.sin(tg * 0.7), 1060, 1.15, tg, glow=a)
    fog_band(ctx, t, 1150, 1700, 0.16, 10)


GROUPS = [
    dict(lines=[0, 1, 2], **stage(['MIKEE', 'KIM', 'JEO']), bg='balete', hand=(), ex='happy', props=_p_gate, title='BALETE DRIVE, QC'),
    dict(lines=[3, 4], **stage(['TONYO', 'VICE', 'KIM'], ['MIKEE', 'JEO']), bg='balete', sfx=[(3, 0.0, 'gasp')], hand=(), ex='worried',
         props=_p_gate, title='ANG MATANDANG TAGABANTAY'),
    dict(lines=[5, 6], **stage(['ESTRELLA', 'KIM'], ['VICE', 'MIKEE', 'JEO']), bg='balete', sfx=[(5, 2.0, 'cash')], hand=(), ex='serious',
         props=_p_car, title='ANG ALOK NI MADAM'),
    dict(lines=[7, 8], **stage(['ANDING', 'SHI', 'KIM'], ['MIKEE', 'JEO']), bg='balete', hand=('point',), ex='worried', props=_p_gate,
         title='ANG BABALA'),
    dict(lines=[9, 10, 11, 12], **stage([('MIKEE', 560), ('VICE', 790), ('KIM', 980)], [('JEO', 640), ('ANDING', 880)]), bg='balete',
         weather='fog', sfx=[(9, 1.2, 'gasp'), (10, 0.0, 'impact'), (12, 0.0, 'siren')], hand=('point',), ex='shock', props=_p_ghost,
         title='ALAS-DOSE!'),
]
LISTEN, ADDR = auto_social(GROUPS, {0: 'happy', 1: 'happy', 3: 'serious', 4: 'shock', 5: 'smirk', 6: 'serious', 7: 'worried', 8: 'worried',
                                    9: 'worried', 10: 'shock', 11: 'shock', 12: 'shock'})
HOOK = dict(bg='balete', people=[('MIKEE', 560, 1670, H_FRONT, 'l', 'shock'), ('VICE', 790, 1670, H_FRONT, 'l', 'shock'),
                                 ('KIM', 980, 1670, H_FRONT, 'l', 'shock'), ('JEO', 640, 1565, persp_h(1565), 'l', 'shock')],
            props=lambda ctx, t, tg: (ghost(ctx, 300, 1060, 1.15, tg), fog_band(ctx, t, 1150, 1700, 0.16, 10)), vision=None, vx=540,
            promise=('MAY WHITE LADY SA BALETE DRIVE?', 'TOTOO BA O HOAX?'), rewind='10 MINUTO BAGO NITO...', title='WHITE LADY?!')
OUTRO = dict(cta='MULTO', cta_sub='kung naniniwala ka', banner='ITUTULOY...', title='PART 2 NEXT', comment='COMMENT', on='sa')
