# PARES CULTURE PART 2 — "ANG ALAMAT" (Retiro / N.S. Amoranto, Quezon City)
# SKIT_DIR=pares_part2  |  Platform: Facebook Reels (ANDINGTV)
# Built on Part 1's sets, people, SFX and teacher gestures (spec_pares1.py), with three new Quezon City sets:
#   Retiro at night (pares row, neon), Retiro at alas-tres (the night queue: taxi drivers, call center agents,
#   gimik crowd), and N.S. Amoranto by day (pares + mami, extra sabaw).

import os
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_pares1.py')).read())

PET_SEED = 52

# ── EXTRAS ────────────────────────────────────────────────────────────────────
VEND_RET = (_px('#a0724a', 'bun', '#3a2a20', female=True), O_(shirt='#ffafcc', pants='#3d2b1f', shoes='#5c4033', hat=('bandana', '#c1121f')))
VEND_DAWN = (_px('#9c6440', 'short', build=1.08), O_(shirt='#f1faee', sleeves='tank', pants='#2b2d42', shoes='#111111', hat=('bandana', '#2a9d8f')))
VEND_AMO = (_px('#c68642', 'receding', '#9e9e9e', age=SENIOR), O_(shirt='#ffd166', pants='#3d2b1f', shoes='#2b1a0f', hat=('cap', '#1d3557')))

EAT_RET = [
    (_px('#8d5524', 'short', build=1.1), O_(shirt='#ffd60a', pants='#2b2d42', shoes='#111111', hat=('cap', '#343a40'))),          # taxi driver, bowl
    (_px('#e0ac69', 'long', female=True), O_(shirt='#4361ee', pants='#212529', shoes='#f1faee')),                                   # call center agent, plate
    (_px('#c8956c', 'gray_short', '#d6d6d6', age=SENIOR), O_(shirt='#e9ecef', jacket='#6c757d', pants='#343a40', shoes='#111111')),  # lolo sipping
    (_px('#a8744f', 'spiky', age=TEEN), O_(shirt='#8338ec', pants='#264653', shoes='#f1faee')),                                    # gimik teen, bowl
]
EAT_DAWN = [
    (_px('#c68642', 'sidepart'), O_(shirt='#f8f9fa', tie='#1d3557', pants='#343a40', shoes='#111111')),                             # agent in office wear
    (_px('#a0724a', 'high_ponytail', female=True, age=TEEN), O_(shirt='#ff5ec4', pants='#2b2d42', shoes='#f1faee')),                 # gimik girl, plate
    (_px('#8d5524', 'buzz', build=1.12), O_(shirt='#ffd60a', pants='#495057', shoes='#3d2b1f')),                                    # taxi driver sipping
    (_px('#e0ac69', 'curly_top', age=TEEN), O_(shirt='#06d6a0', pants='#1d3557', shoes='#111111', hat=('cap', '#e63946'))),          # student, bowl
]
EAT_AMO = [
    (_px('#e0ac69', 'pigtails', female=True, age=KID), O_(shirt='#ffafcc', pants='#5e60ce', shoes='#f1faee')),                       # little girl, bowl (mami)
    (_px('#c68642', 'bob', female=True), O_(shirt='#2a9d8f', pants='#343a40', shoes='#111111')),                                    # nanay, plate
    (_px('#8d5524', 'receding', '#9e9e9e', age=SENIOR), O_(shirt='#f4a261', pants='#495057', shoes='#3d2b1f')),                      # lolo sipping extra sabaw
    (_px('#a8744f', 'undercut'), O_(shirt='#1d3557', pants='#212529', shoes='#f1faee')),                                            # rider, bowl
]

# the famous night QUEUE (pila) on the sidewalk, facing the cart
QUEUE = [(EAT_RET[k % 4][0], EAT_DAWN[(k + 1) % 4][1]) for k in range(5)]


def _queue(ctx, t, xs, y=1150):
    av_bystanders(ctx, t, [(P, O, x, y + (k % 2) * 4, 'sl') for k, ((P, O), x) in enumerate(zip(QUEUE, xs))])


# ── BACKGROUNDS (Quezon City) ─────────────────────────────────────────────────
RET_STORES = [('PARES · MAMI', '#ffd166', '#9b2226'), ('GOTOHAN', '#9b2226', '#fefae0'), ('VULCANIZING', '#1b1b1b', '#ffd166'),
              ('PARESAN NI BEBANG', '#c1121f', '#ffd166'), ('SARI-SARI STORE', '#ffd166', '#1d3557'), ('BAKERY', '#f4d35e', '#7f4f24'),
              ('CARINDERIA', '#2d6a4f', '#fefae0')]
RET_WALLS = ['#5c677d', '#7f5539', '#6f4e37', '#4a5759', '#8a5a44']
AMO_STORES = [('PARES & MAMI', '#c1121f', '#ffd166'), ('LAUNDRY SHOP', '#4cc9f0', '#1d3557'), ('MOTOR PARTS', '#1b1b1b', '#ffd166'),
              ('LIBRENG SABAW!', '#ffd166', '#9b2226'), ('PHARMACY', '#fefae0', '#2d6a4f'), ('LECHON MANOK', '#e76f51', '#fefae0'),
              ('BARBERSHOP', '#fefae0', '#b5121b')]
AMO_WALLS = ['#e9d8a6', '#f2cc8f', '#a8dadc', '#e5989b', '#94d2bd']

TAXI = '#ffd60a'
LANES_RET = [dict(kind='car', every=9, off=1, speed=260, dir=-1, y=1288, c=TAXI),
             dict(kind='jeep', every=15, off=5, speed=270, dir=1, y=1312, route='QUIAPO · RETIRO', pal=AV_JEEP[0]),
             dict(kind='trike', every=11, off=8, speed=210, dir=-1, y=1288, c='#c1121f')]
LANES_DAWN = [dict(kind='car', every=7, off=0.5, speed=300, dir=1, y=1312, c=TAXI),
              dict(kind='car', every=13, off=4, speed=280, dir=-1, y=1288, c=TAXI),
              dict(kind='car', every=19, off=9, speed=240, dir=-1, y=1288, c='#adb5bd')]
LANES_AMO = [dict(kind='jeep', every=12, off=2, speed=280, dir=-1, y=1288, route='RETIRO · BLUMENTRITT', pal=AV_JEEP[2]),
             dict(kind='trike', every=9, off=1, speed=210, dir=1, y=1312, c='#1d4ed8'),
             dict(kind='car', every=16, off=6, speed=250, dir=1, y=1312, c=TAXI)]

_META.update(ret=[], amo=[])


def _ret_static(c):
    SS.skyline(c, 'night', seed=17)
    av_row(c, RET_STORES, RET_WALLS, night=True, seed=21, meta=_META['ret'])
    av_street(c, night=True, plaza='#8d8a83')
    av_road_wear(c, seed=21, night=True)


def _neon_ret(ctx, t, dawn=False):
    lv = av_neon_sign(ctx, t, 250, 318, 'PARES', '#ff4d6d', 60, icon='bowl', icon_c='#ffd60a', border='#4cc9f0',
                      sub='BUKAS 24 ORAS', sub_c='#7CFC9A', seed=11, cable_to=(250, 400))
    av_neon_glow_wall(ctx, 250, 318, 260, 150, '#ff4d6d', lv)
    lv = av_neon_blade(ctx, t, 560, 210, 'GOTO', '#ffd60a', 42, wall_side=-1, border='#ff4d6d', seed=12)
    av_neon_glow_wall(ctx, 560, 330, 150, 200, '#ffd60a', lv)
    lv = av_neon_sign(ctx, t, 830, 640, 'MAMI', '#4cc9f0', 44, icon='bowl', icon_c='#f1faee', border='#ff5ec4',
                      mode='stutter', dead=2 if dawn else None, seed=13)
    av_neon_glow_wall(ctx, 830, 640, 220, 110, '#4cc9f0', lv)
    av_neon_arrow(ctx, t, 420, 560, 110, '#ff4d6d', lv, d=1, n=5)


def retiro_night(ctx, t):
    """Retiro (N.S. Amoranto), QC at night: pares row with neon, taxis and jeepneys, the cart busy."""
    av_sky(ctx, t, 'night', moon=(880, 190), clouds=3)
    av_cached(ctx, 'ret', _ret_static)
    av_window_life(ctx, t, _META['ret'], night=True)
    _neon_ret(ctx, t)
    av_power_lines(ctx, t, night=True)
    av_cable_bundle(ctx, t, -60, 290, 1140, 270, 60, 10, 7, seed=31)
    av_flock(ctx, t, 'bat', 3, 240, 30, d=-1, seed=6, s=1.5, form='erratic', spread=(600, 110))
    av_wet(ctx, t, [(250, '#ff4d6d'), (560, '#ffd60a'), (830, '#4cc9f0'), (120, '#ffe8a3'), (960, '#ffe8a3')])
    av_walkers(ctx, t, CROWD[:5])
    av_padyak(ctx, 965, 1166, t, 'BEBANG', '#c1121f', flip=True, seed=7)
    _bys(ctx, t, [(3, 700, 1132, 'back'), (0, 300, 1138, 'hr')])
    av_traffic(ctx, t, LANES_RET, night=True)
    av_lamp(ctx, t, 120); av_lamp(ctx, t, 960)
    _plaza_people(ctx, t, EAT_RET, VEND_RET, night=True, tag='ret')
    av_moths(ctx, t, 120, 668); av_moths(ctx, t + 2, 960, 668)
    y = 1470; av_aspin(ctx, AV_ASPIN[1], 560, y, _av_sc(y, 0.7, 127), -1, t, 'sleep')
    _cat(ctx, t, AV_STRAYCAT[0], 820, 900, 1600, ph=0.3, rest_mode='sit')


def retiro_dawn(ctx, t):
    """Alas-tres ng umaga, Retiro: half the shops shuttered, neon still on, a long QUEUE at the pares cart,
    taxis parked and passing, call center agents with lanyards and the gimik crowd."""
    av_sky(ctx, t, 'night', moon=(190, 260), clouds=2)
    av_cached(ctx, 'ret', _ret_static)
    av_window_life(ctx, t, _META['ret'], night=True)
    _neon_ret(ctx, t + 7, dawn=True)
    av_power_lines(ctx, t, night=True)
    av_flock(ctx, t, 'bat', 2, 260, 60, d=1, seed=9, s=1.4, form='erratic', spread=(500, 100))
    av_wet(ctx, t, [(250, '#ff4d6d'), (830, '#4cc9f0'), (120, '#ffe8a3'), (960, '#ffe8a3')])
    _queue(ctx, t, (640, 700, 760, 820, 880))
    av_traffic(ctx, t, LANES_DAWN, night=True)
    av_lamp(ctx, t, 120); av_lamp(ctx, t, 960)
    _plaza_people(ctx, t, EAT_DAWN, VEND_DAWN, night=True, tag='dwn')
    av_moths(ctx, t, 960, 668)
    _cat(ctx, t, AV_STRAYCAT[2], 430, 430.1, 1132, rest_mode='sit')


def _amo_static(c):
    SS.skyline(c, 'day', seed=23)
    av_row(c, AMO_STORES, AMO_WALLS, seed=24, floors=(2, 3, 2, 3, 3), meta=_META['amo'])
    av_street(c, plaza='#cfc6b5')
    av_rooftop(c, 470, 160, 540, seed=5)
    av_brgy_sign(c, 560, 580, 140, brgy='207', zone='QC')
    av_road_wear(c, seed=24)


def amoranto_day(ctx, t):
    """N.S. Amoranto by day: pares-and-mami row, LIBRENG SABAW sign, laundry, pigeons, jeepneys and tricycles."""
    av_sky(ctx, t, 'day', sun=(880, 170), birds=0)
    av_cached(ctx, 'amo', _amo_static)
    av_window_life(ctx, t, _META['amo'])
    av_laundry(ctx, t, 60, 560, 400, 575, seed=8)
    av_concrete_pole(ctx, t, 240, num='207', lamp_dir=1, seed=4); av_concrete_pole(ctx, t, 840, num='208', lamp_dir=-1, seed=5)
    av_cable_mess(ctx, t, (240, 840), top=250, drops=((110, 520), (540, 470), (720, 610), (960, 470)))
    av_flock(ctx, t, 'pigeon', 6, 220, 0, seed=8, s=1.5, form='circle', period=15, spread=(220, 70))
    av_flock(ctx, t, 'swallow', 3, 130, 200, d=1, seed=9, s=1.3, spread=(480, 100))
    av_neon_sign(ctx, t, 300, 668, 'MAMI', '#ff3b3b', 40, icon='bowl', icon_c='#ffd60a', border='#7CFC9A', lit=0.8, day=True, seed=14)
    av_walkers(ctx, t, CROWD[2:7])
    av_tambayan(ctx, t, 360, 1150)
    av_padyak(ctx, 150, 1166, t, 'KANOR', '#e85d04', seed=6)
    _bys(ctx, t, [(1, 580, 1134, 'front'), (2, 900, 1140, 'back')])
    av_traffic(ctx, t, LANES_AMO)
    _plaza_people(ctx, t, EAT_AMO, VEND_AMO, tag='amo')
    av_pigeon_flock(ctx, t, [330, 372, 418, 462], 1582, seed=9)
    y = 1548; av_aspin(ctx, AV_ASPIN[0], 610, y, _av_sc(y, 0.7, 127), 1, t, 'beg')


BG.update(retiro_night=retiro_night, retiro_dawn=retiro_dawn, amoranto_day=amoranto_day)
SET_WEATHER.update(retiro_night='clear', retiro_dawn='clear', amoranto_day='clear')
SET_SFX.update(retiro_night='murmur', retiro_dawn=None, amoranto_day='murmur')

# ── CHARACTERS ────────────────────────────────────────────────────────────────
ALING_BEBANG = Person('#a0724a', 'bun', '#3a2a20', female=True, heritage='filipino', build=1.05)
O_ALING_BEBANG = O_(shirt='#ffafcc', pants='#3d2b1f', shoes='#5c4033', hat=('bandana', '#c1121f'), tag='ALING BEBANG', fit='regular')
MANG_KANOR = Person('#8d5524', 'receding', '#8d8d8d', heritage='filipino', build=1.1, age=1, height=0.97)
O_MANG_KANOR = O_(shirt='#ffd60a', pants='#2b2d42', shoes='#111111', hat=('cap', '#343a40'), tag='MANG KANOR', fit='regular')
JOYCE = Person('#e0ac69', 'high_ponytail', '#2b1a12', female=True, heritage='filipino', build=0.92, height=0.93)
O_JOYCE = O_(shirt='#cdb4db', jacket='#4361ee', pants='#212529', shoes='#f1faee', tag='JOYCE', fit='regular')

for _n, _pc in [('ALING_BEBANG', (ALING_BEBANG, O_ALING_BEBANG)), ('MANG_KANOR', (MANG_KANOR, O_MANG_KANOR)),
                ('JOYCE', (JOYCE, O_JOYCE))]:
    CAST[_n] = _pc
    if _n not in ORDER:
        ORDER.append(_n)
NICK.update(ALING_BEBANG='Aling Bebang', MANG_KANOR='Mang Kanor', JOYCE='Joyce')

# ── SFX ───────────────────────────────────────────────────────────────────────
AMB_RET = _amb(0, 3, beds=(('boil', 3.9), ('neon_hum', 3.8)), every=(('ladle', 1.8, 6.4), ('clink', 3.1, 5.2),
                                                                     ('slurp', 4.6, 8.4), ('meow', 9.0, 17.0)))
AMB_DAWN = _amb(4, 7, beds=(('boil', 3.9), ('neon_hum', 3.8)), every=(('ladle', 1.4, 5.6), ('clink', 2.5, 4.6),
                                                                      ('slurp', 3.9, 7.4), ('meow', 11.0, 19.0)))
AMB_AMO = _amb(8, 11, beds=(('boil', 3.9),), every=(('ladle', 2.0, 6.4), ('clink', 3.4, 5.3), ('slurp', 5.0, 8.4),
                                                    ('coo', 1.0, 7.0), ('flap', 10.0, 17.0), ('bark', 6.5, 13.0),
                                                    ('bike_bell', 4.5, 12.0)))

# ── GESTURES + INFO BUBBLES ───────────────────────────────────────────────────
GESTURE = {
    0: [(0.0, 1.0, 'present')], 1: [(0.0, 1.0, 'idle_talk')],
    2: [(0.0, 0.14, 'present'), (0.14, 0.5, 'point'), (0.5, 0.7, 'idle_talk'), (0.7, 1.0, 'look')],
    3: [(0.0, 0.14, 'think'), (0.14, 0.62, 'look_talk'), (0.62, 0.8, 'idle_talk'), (0.82, 1.0, 'big')],
    4: [(0.0, 1.0, 'hands_up')], 5: [(0.0, 1.0, 'idle_talk')],
    6: [(0.0, 0.28, 'think'), (0.28, 0.52, 'present'), (0.52, 1.0, 'idle_talk')],
    7: [(0.0, 0.22, 'look'), (0.22, 0.6, 'idle_talk'), (0.62, 1.0, 'big')],
    8: [(0.0, 1.0, 'cheer_one')], 9: [(0.0, 1.0, 'idle_talk')],
    10: [(0.0, 0.4, 'look'), (0.4, 0.75, 'present'), (0.75, 1.0, 'idle_talk')],
    11: [(0.0, 0.3, 'think'), (0.3, 0.7, 'idle_talk'), (0.72, 1.0, 'present')],
}
INFO = {
    2: [(1.5, 'qc', 'RETIRO, QUEZON CITY'), (7.1, 'pairs', 'ALAMAT NG PARES')],
    3: [(1.7, 'sabaw', 'MALAPOT NA SABAW'), (3.2, 'brisket', 'HALOS NATUTUNAW'), (5.5, 'garlic', 'SINANGAG NA MAY BAWANG')],
    6: [(1.4, 'clock', 'ALAS-TRES NG UMAGA'), (5.5, 'taxi', 'TAXI DRIVERS'), (6.4, 'headset', 'CALL CENTER AGENTS')],
    7: [(0.0, 'sabaw', 'MAINIT'), (0.6, 'price', 'MURA!'), (2.7, 'pairs', 'ISANG BOWL, BUSOG!'), (7.2, 'clock', 'MIDNIGHT SNACK')],
    10: [(1.9, 'mami', 'PARES MAMI'), (4.3, 'leeks', 'LIBRENG DAGDAG SABAW')],
    11: [(3.2, 'overload', 'SOBRANG LAKI?!'), (3.9, 'viral', 'NAG-VIRAL!')],
}

GROUPS = [
    dict(lines=[0, 1, 2, 3], cast=['ALING_BEBANG', 'ANDING'], vo=(), lay='duo_w', bg='retiro_night', hand=(),
         no_gesture=False, ex='happy', wardrobe='none', front=_front, title='RETIRO, QUEZON CITY', sfx=_cues(0, 3, LANES_RET) + AMB_RET),
    dict(lines=[4, 5, 6, 7], cast=['MANG_KANOR', 'ANDING'], vo=(), lay='duo_w', bg='retiro_dawn', hand=(),
         no_gesture=False, ex='happy', wardrobe='none', front=_front, title='ALAS-TRES NG UMAGA', sfx=_cues(4, 7, LANES_DAWN) + AMB_DAWN),
    dict(lines=[8, 9, 10, 11], cast=['JOYCE', 'ANDING'], vo=(), lay='duo_w', bg='amoranto_day', hand=(),
         no_gesture=False, ex='happy', wardrobe='none', front=_front, title='N.S. AMORANTO, QC', sfx=_cues(8, 11, LANES_AMO) + AMB_AMO),
]

LISTEN = {}
for _G in GROUPS:
    for _i in _G['lines']:
        LISTEN[_i] = {c: _G['ex'] for c in _G['cast']}
for _i in (2, 3, 6, 7, 10, 11):
    LISTEN[_i]['ANDING'] = 'serious'

ADDR = {0: 'ANDING', 1: 'ALING_BEBANG', 2: None, 3: None, 4: 'ANDING', 5: 'MANG_KANOR', 6: None, 7: None,
        8: 'ANDING', 9: 'JOYCE', 10: None, 11: None}
LABELS = {0: ('N.S. AMORANTO', 'DATING RETIRO STREET'), 4: ('BUKAS BUONG GABI', 'MAY PILA KAHIT MADALING-ARAW'),
          8: ('PARES + MAMI', 'LIBRENG DAGDAG SABAW')}

HOOK = dict(
    bg='retiro_dawn',
    people=[('ALING_BEBANG', 205, 1660, 430, 'front', 'happy'), ('ANDING', 875, 1662, 430, 'front', 'happy')],
    vision=None, vx=540,
    promise=('BAKIT MAY PILA?', 'PART 2: ANG ALAMAT'),
    rewind='SA RETIRO, QUEZON CITY...',
    title='PARES CULTURE',
)

OUTRO = dict(cta='SUBSCRIBE', cta_sub='para sa Part 3 ng Pares Culture!', banner='PARES CULTURE', title='ANDINGTV')

SFX = [(li, max(0.0, sec - 0.05), 'pop', -28) for li, its in INFO.items() for sec, _i, _l in its]
