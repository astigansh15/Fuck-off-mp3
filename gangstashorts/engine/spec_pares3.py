# PARES CULTURE PART 3 — "PARES NGAYON" (finale)
# SKIT_DIR=pares_part3  |  Platform: Facebook Reels (ANDINGTV)
# Built on Part 1's sets, people, SFX and teacher gestures (spec_pares1.py), with three new sets:
#   a modern QC food strip by day (pares overload, people filming their bowls), a barangay street at sunset
#   (Chef Migs' carinderia: pares sa bahay), and a fiesta night street (Lola Pacing, finale + comment CTA).

import os
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_pares1.py')).read())

PET_SEED = 63

# ── EXTRAS ────────────────────────────────────────────────────────────────────
VEND_OVL = (_px('#8d5524', 'buzz', build=1.15), O_(shirt='#e63946', pants='#212529', shoes='#111111', hat=('cap', '#ffd60a')))
VEND_HOME = (_px('#c68642', 'bob', female=True), O_(shirt='#f1faee', pants='#3d2b1f', shoes='#5c4033', hat=('bandana', '#2a9d8f')))
VEND_FIE = (_px('#a0724a', 'gray_short', '#bdbdbd', glasses=True, age=SENIOR), O_(shirt='#ffd166', pants='#3d2b1f', shoes='#2b1a0f', hat=('bandana', '#c1121f')))

EAT_OVL = [
    (_px('#e0ac69', 'long', female=True, age=TEEN), O_(shirt='#ff5ec4', pants='#212529', shoes='#f1faee')),                          # food vlogger, bowl
    (_px('#a8744f', 'undercut'), O_(shirt='#4cc9f0', pants='#2b2d42', shoes='#111111')),                                           # office guy, plate
    (_px('#e0ac69', 'bowl_cut', age=KID), O_(shirt='#ffd166', pants='#1d3557', shoes='#e63946')),                                   # kid sipping
    (_px('#8d5524', 'spiky', build=1.1), O_(shirt='#06d6a0', pants='#343a40', shoes='#f1faee', hat=('cap', '#1d3557'))),             # big eater, bowl
]
EAT_HOME = [
    (_px('#c8956c', 'receding', '#9e9e9e', age=SENIOR), O_(shirt='#e9ecef', pants='#343a40', shoes='#111111')),                      # lolo, bowl
    (_px('#e0ac69', 'ponytail', female=True), O_(shirt='#f4a261', pants='#264653', shoes='#f1faee')),                               # nanay, plate
    (_px('#a0724a', 'pigtails', female=True, age=KID), O_(shirt='#cdb4db', pants='#5e60ce', shoes='#f1faee')),                      # little girl sipping
    (_px('#9c6440', 'curly_top', age=TEEN), O_(shirt='#e63946', pants='#1d3557', shoes='#111111')),                                 # teen, bowl
]
EAT_FIE = [
    (_px('#a8744f', 'sidepart'), O_(shirt='#ffd60a', pants='#2b2d42', shoes='#111111')),                                            # tatay, bowl
    (_px('#c68642', 'wavy_bob', female=True, age=TEEN), O_(shirt='#ff5ec4', pants='#212529', shoes='#f1faee')),                      # dalaga, plate
    (_px('#c8956c', 'bun', '#cfcfcf', female=True, glasses=True, age=SENIOR), O_(shirt='#ffafcc', jacket='#6d597a', pants='#2b2d42', shoes='#111111')),  # lola sipping
    (_px('#8d5524', 'short', age=KID), O_(shirt='#2a9d8f', pants='#1d3557', shoes='#f1faee')),                                      # boy, bowl
]

# ── BACKGROUNDS ───────────────────────────────────────────────────────────────
OVL_STORES = [('PARES OVERLOAD', '#ffd60a', '#c1121f'), ('MILK TEA', '#cdb4db', '#3d2b1f'), ('PHONE REPAIR', '#1d3557', '#4cc9f0'),
              ('UNLI RICE', '#c1121f', '#fefae0'), ('LAUNDROMAT', '#4cc9f0', '#1d3557'), ('SIOMAI HOUSE', '#fefae0', '#9b2226'),
              ('PRINTING', '#f4a261', '#264653')]
OVL_WALLS = ['#f1faee', '#a8dadc', '#ffd6a5', '#cdeac0', '#e9ecef']
HOME_STORES = [('SARI-SARI STORE', '#ffd166', '#9b2226'), ('KARINDERYA NI MIGS', '#2d6a4f', '#fefae0'), ('BIGASAN', '#fefae0', '#7f4f24'),
               ('PATAHIAN', '#e5989b', '#3d2b1f'), ('LOAD · E-LOAD', '#4cc9f0', '#1d3557'), ('WATER REFILLING', '#a8dadc', '#1d3557')]
HOME_WALLS = ['#e9d8a6', '#94d2bd', '#f2cc8f', '#e5989b', '#a8dadc', '#ee9b00']
FIE_STORES = [('PARES · MAMI', '#ffd166', '#9b2226'), ('BINGO', '#1b1b1b', '#ff4d6d'), ('PANCITERIA', '#9b2226', '#fefae0'),
              ('KAKANIN', '#2d6a4f', '#ffd166'), ('VIDEOKE', '#1d3557', '#ff5ec4'), ('SARI-SARI STORE', '#ffd166', '#1d3557')]
FIE_WALLS = ['#6f4e37', '#5c677d', '#8a5a44', '#7f5539', '#4a5759']

LANES_OVL = [dict(kind='jeep', every=12, off=2, speed=290, dir=-1, y=1288, route='CUBAO · QUIAPO', pal=AV_JEEP[1]),
             dict(kind='car', every=10, off=5, speed=260, dir=1, y=1312, c='#e63946'),
             dict(kind='trike', every=14, off=8, speed=210, dir=-1, y=1288, c='#2a9d8f')]
LANES_HOME = [dict(kind='trike', every=10, off=2, speed=200, dir=1, y=1312, c='#e85d04'),
              dict(kind='jeep', every=19, off=9, speed=250, dir=-1, y=1288, route='BAYAN · PALENGKE', pal=AV_JEEP[3])]
LANES_FIE = [dict(kind='trike', every=12, off=3, speed=190, dir=-1, y=1288, c='#1d4ed8'),
             dict(kind='jeep', every=21, off=10, speed=230, dir=1, y=1312, route='FIESTA SPECIAL', pal=AV_JEEP[0])]

_META.update(ovl=[], home=[], fie=[])


def _ovl_static(c):
    SS.skyline(c, 'day', seed=31)
    av_row(c, OVL_STORES, OVL_WALLS, seed=33, floors=(3, 4, 3, 4, 3), meta=_META['ovl'])
    av_street(c, plaza='#cfc6b5')
    av_rooftop(c, 30, 158, 420, rebar=False, seed=7)
    av_road_wear(c, seed=33)


def overload_day(ctx, t):
    """A modern QC food strip by day: PARES OVERLOAD shop, milk tea and phone repair, customers filming their bowls."""
    av_sky(ctx, t, 'day', sun=(870, 160), birds=0)
    av_cached(ctx, 'ovl', _ovl_static)
    av_window_life(ctx, t, _META['ovl'])
    av_power_lines(ctx, t)
    av_cable_bundle(ctx, t, -60, 300, 1140, 270, 60, 10, 7, seed=41)
    av_flock(ctx, t, 'pigeon', 6, 215, 0, seed=12, s=1.5, form='circle', period=14, spread=(230, 70))
    av_flock(ctx, t, 'swallow', 3, 120, 180, d=-1, seed=13, s=1.3, spread=(500, 100))
    av_neon_sign(ctx, t, 300, 668, 'OVERLOAD', '#ff3b3b', 38, icon='bowl', icon_c='#ffd60a', border='#4cc9f0', lit=0.85, day=True, seed=21)
    av_neon_blade(ctx, t, 1010, 230, 'PARES', '#ffd60a', 42, wall_side=-1, border='#ff4d6d', lit=0.8, day=True, seed=22)
    av_tin_ad(ctx, 842, 668, 76, 96, line1='SULIT', line2='OVERLOAD!', brand='PARES', sub='BAGONG BOWL')
    av_walkers(ctx, t, CROWD[:5])
    _bys(ctx, t, [(3, 620, 1134, 'front'), (0, 860, 1138, 'back'), (2, 300, 1140, 'hr')])
    av_padyak(ctx, 965, 1166, t, 'BOYET', '#ffd60a', flip=True, seed=8)
    av_traffic(ctx, t, LANES_OVL)
    _plaza_people(ctx, t, EAT_OVL, VEND_OVL, tag='ovl')
    av_pigeon_flock(ctx, t, [340, 384, 430, 474], 1582, seed=12)
    _cat(ctx, t, AV_STRAYCAT[1], 600, 680, 1600, ph=0.2, rest_mode='stalk')


def _home_static(c):
    SS.skyline(c, 'sunset', seed=36)
    av_row(c, HOME_STORES, HOME_WALLS, seed=37, floors=(2, 2, 3, 2, 2), meta=_META['home'])
    av_street(c, plaza='#cfc6b5')
    av_rooftop(c, 440, 160, 560, seed=9)
    av_brgy_sign(c, 578, 580, 140, brgy='88', zone='7')
    av_yero_awning(c, 430, 846, 120, 40, seed=9)
    av_road_wear(c, seed=37)


def home_street(ctx, t):
    """A barangay street at sunset: Chef Migs' karinderya, laundry, acacia trees, chickens, kids, tricycles."""
    av_sky(ctx, t, 'sunset', sun=(170, 430), birds=0)
    av_cached(ctx, 'home', _home_static)
    av_window_life(ctx, t, _META['home'])
    av_laundry(ctx, t, 60, 560, 420, 575, seed=11); av_laundry(ctx, t, 735, 600, 1040, 590, seed=12)
    av_tree(ctx, t, 40, 1166, 0.8); av_tree(ctx, t + 1.3, 1050, 1166, 0.85)
    av_concrete_pole(ctx, t, 250, num='88', lamp_dir=1, seed=7); av_concrete_pole(ctx, t, 830, num='89', lamp_dir=-1, seed=8)
    av_cable_mess(ctx, t, (250, 830), top=250, drops=((120, 520), (520, 470), (700, 610), (960, 470)))
    av_flock(ctx, t, 'egret', 5, 150, 55, d=-1, seed=14, s=1.1, form='v')
    av_flock(ctx, t, 'maya', 7, 300, 150, d=1, seed=15, s=1.4, spread=(300, 60))
    av_neon_sign(ctx, t, 300, 690, 'LUTONG BAHAY', '#ff9f1c', 34, border='#ff4d6d', t_on=None if t > 30 else 3.0, seed=23)
    av_walkers(ctx, t, CROWD[1:6])
    av_tambayan(ctx, t, 360, 1150)
    av_padyak(ctx, 150, 1166, t, 'MIGS', '#2a9d8f', seed=9)
    _bys(ctx, t, [(2, 560, 1134, 'front'), (1, 600, 1138, 'sl')])
    av_traffic(ctx, t, LANES_HOME)
    for k in range(3):
        a = 0.05 + 0.02 * math.sin(t * 0.7 + k)
        poly(ctx, [(170, 430), (260 + k * 260, 1920), (420 + k * 260, 1920)], '#ffd6a5', a)
    _plaza_people(ctx, t, EAT_HOME, VEND_HOME, tag='home')
    _animals_sam(ctx, t)


def _fie_static(c):
    SS.skyline(c, 'night', seed=41)
    av_row(c, FIE_STORES, FIE_WALLS, night=True, seed=42, meta=_META['fie'])
    av_street(c, night=True, plaza='#8d8a83')
    av_road_wear(c, seed=42, night=True)


def fiesta_night(ctx, t):
    """Fiesta night on a QC side street: banderitas and lantern strings, videoke neon, the pares cart glowing,
    families eating together (the PAGSASALO finale)."""
    av_sky(ctx, t, 'night', moon=(860, 200), clouds=2)
    av_cached(ctx, 'fie', _fie_static)
    av_window_life(ctx, t, _META['fie'], night=True)
    lv = av_neon_sign(ctx, t, 260, 318, 'PARES', '#ff4d6d', 58, icon='bowl', icon_c='#ffd60a', border='#7CFC9A',
                      sub='SALO-SALO', sub_c='#f1faee', seed=31, cable_to=(260, 400))
    av_neon_glow_wall(ctx, 260, 318, 260, 150, '#ff4d6d', lv)
    lv = av_neon_sign(ctx, t, 820, 640, 'VIDEOKE', '#ff5ec4', 40, family='Pacifico', icon='mic', icon_c='#4cc9f0', mode='stutter', seed=32)
    av_neon_glow_wall(ctx, 820, 640, 240, 120, '#ff5ec4', lv)
    av_power_lines(ctx, t, night=True)
    av_tarp(ctx, t, 560, 300, 360, 74, title='MALIGAYANG KAPISTAHAN!', sub='BRGY. 88 · SALO-SALO', seed=4)
    av_banderitas(ctx, t, -20, 430, 1100, 440, s=60, n=22)
    av_lantern_string(ctx, t, -40, 560, 1120, 580, s=50, n=7, r=20, night=True)
    av_flock(ctx, t, 'bat', 3, 240, 40, d=1, seed=16, s=1.5, form='erratic', spread=(600, 110))
    av_wet(ctx, t, [(260, '#ff4d6d'), (820, '#ff5ec4'), (120, '#ffe8a3'), (960, '#ffe8a3')])
    av_walkers(ctx, t, CROWD[2:7])
    _bys(ctx, t, [(0, 640, 1134, 'back'), (3, 300, 1138, 'front'), (1, 880, 1140, 'hl')])
    av_traffic(ctx, t, LANES_FIE, night=True)
    av_lamp(ctx, t, 120); av_lamp(ctx, t, 960)
    _plaza_people(ctx, t, EAT_FIE, VEND_FIE, night=True, tag='fie')
    av_moths(ctx, t, 120, 668)
    y = 1470; av_aspin(ctx, AV_ASPIN[2], 560, y, _av_sc(y, 0.7, 127), 1, t, 'sleep')
    _cat(ctx, t, AV_STRAYCAT[0], 430, 430.1, 1132, rest_mode='sit')


BG.update(overload_day=overload_day, home_street=home_street, fiesta_night=fiesta_night)
SET_WEATHER.update(overload_day='clear', home_street='clear', fiesta_night='clear')
SET_SFX.update(overload_day='murmur', home_street='murmur', fiesta_night='murmur')

# ── CHARACTERS ────────────────────────────────────────────────────────────────
KUYA_BOYET = Person('#8d5524', 'buzz', '#1a0f0a', heritage='filipino', build=1.18)
O_KUYA_BOYET = O_(shirt='#e63946', pants='#212529', shoes='#111111', hat=('cap', '#ffd60a'), tag='KUYA BOYET', fit='regular')
CHEF_MIGS = Person('#c68642', 'short', '#1a0f0a', heritage='filipino', build=1.0)
O_CHEF_MIGS = O_(shirt='#ffffff', jacket='#ffffff', pants='#343a40', shoes='#111111', hat=('bandana', '#ffffff'), tag='CHEF MIGS', fit='regular')
LOLA_PACING = Person('#c8956c', 'bun', '#e0e0e0', female=True, glasses=True, heritage='filipino', build=0.95, age=1, height=0.93)
O_LOLA_PACING = O_(shirt='#ffafcc', jacket='#6d597a', pants='#2b2d42', shoes='#111111', tag='LOLA PACING', fit='regular', tex={'jacket': 'knit'})

for _n, _pc in [('KUYA_BOYET', (KUYA_BOYET, O_KUYA_BOYET)), ('CHEF_MIGS', (CHEF_MIGS, O_CHEF_MIGS)),
                ('LOLA_PACING', (LOLA_PACING, O_LOLA_PACING))]:
    CAST[_n] = _pc
    if _n not in ORDER:
        ORDER.append(_n)
NICK.update(KUYA_BOYET='Kuya Boyet', CHEF_MIGS='Chef Migs', LOLA_PACING='Lola Pacing')

# ── SFX ───────────────────────────────────────────────────────────────────────
AMB_OVL = _amb(0, 3, beds=(('boil', 3.9),), every=(('ladle', 2.0, 6.0), ('clink', 3.0, 4.8), ('slurp', 4.2, 7.8),
                                                   ('coo', 1.4, 7.0), ('flap', 9.0, 16.0), ('meow', 12.0, 20.0)))
AMB_HOME = _amb(4, 7, beds=(('boil', 3.9),), every=(('rooster', 1.8, 13.0), ('cluck', 4.0, 7.5), ('ladle', 2.4, 6.4),
                                                    ('clink', 3.6, 5.3), ('slurp', 6.1, 8.4), ('bark', 9.0, 14.0)))
AMB_FIE = _amb(8, 11, beds=(('boil', 3.9), ('neon_hum', 3.8)), every=(('ladle', 1.6, 6.4), ('clink', 2.6, 4.8),
                                                                      ('slurp', 4.8, 8.0), ('meow', 9.0, 17.0)))

# ── GESTURES + INFO BUBBLES ───────────────────────────────────────────────────
GESTURE = {
    0: [(0.0, 1.0, 'present')], 1: [(0.0, 1.0, 'idle_talk')],
    2: [(0.0, 0.14, 'present'), (0.14, 0.6, 'look_talk'), (0.6, 1.0, 'idle_talk')],
    3: [(0.0, 0.3, 'think'), (0.3, 0.68, 'idle_talk'), (0.7, 1.0, 'big')],
    4: [(0.0, 1.0, 'present')], 5: [(0.0, 1.0, 'clap')],
    6: [(0.0, 0.18, 'present'), (0.18, 0.6, 'look'), (0.6, 1.0, 'look_talk')],
    7: [(0.0, 0.5, 'look_talk'), (0.5, 0.66, 'idle_talk'), (0.7, 1.0, 'big')],
    8: [(0.0, 1.0, 'hands_up')], 9: [(0.0, 1.0, 'present')],
    10: [(0.0, 0.42, 'point'), (0.42, 0.78, 'idle_talk'), (0.8, 1.0, 'present')],
    11: [(0.0, 0.3, 'think'), (0.3, 0.6, 'point'), (0.6, 1.0, 'big')],
}
INFO = {
    2: [(1.6, 'overload', 'PARES OVERLOAD'), (3.9, 'egg', 'ITLOG'), (4.4, 'chicharon', 'CHICHARON'), (6.2, 'lumpia', 'LUMPIA'),
        (7.9, 'viral', 'NAG-VIRAL!')],
    3: [(1.1, 'overload', 'MARAMI = MASARAP'), (3.4, 'share', 'MAS MASARAP: MAY KASALO')],
    6: [(1.3, 'house', 'PARES SA BAHAY'), (2.6, 'brisket', 'BEEF BRISKET'), (3.6, 'timer', '2-3 ORAS'), (6.2, 'soy', 'TOYO'),
        (6.5, 'sugar', 'ASUKAL'), (7.0, 'anise', 'STAR ANISE'), (7.8, 'garlic', 'BAWANG')],
    7: [(1.2, 'garlic', 'MAINIT NA SINANGAG'), (2.5, 'leeks', 'SABAW + DAHON NG SIBUYAS'), (6.0, 'qc', 'PARANG NASA RETIRO')],
    10: [(0.3, 'route', 'BINONDO HANGGANG RETIRO'), (5.0, 'heart', 'SIPAG · GUTOM · SALO')],
    11: [(2.4, 'comment', "COMMENT N'YO NA!")],
}

GROUPS = [
    dict(lines=[0, 1, 2, 3], cast=['KUYA_BOYET', 'ANDING'], vo=(), lay='duo_w', bg='overload_day', hand=(),
         no_gesture=False, ex='happy', wardrobe='none', front=_front, title='PARES OVERLOAD, QC', sfx=_cues(0, 3, LANES_OVL) + AMB_OVL),
    dict(lines=[4, 5, 6, 7], cast=['CHEF_MIGS', 'ANDING'], vo=(), lay='duo_w', bg='home_street', hand=(),
         no_gesture=False, ex='happy', wardrobe='none', front=_front, title='PARES SA BAHAY', sfx=_cues(4, 7, LANES_HOME) + AMB_HOME),
    dict(lines=[8, 9, 10, 11], cast=['LOLA_PACING', 'ANDING'], vo=(), lay='duo_w', bg='fiesta_night', hand=(),
         no_gesture=False, ex='happy', wardrobe='none', front=_front, title='SALO-SALO SA BARANGAY', sfx=_cues(8, 11, LANES_FIE) + AMB_FIE),
]

LISTEN = {}
for _G in GROUPS:
    for _i in _G['lines']:
        LISTEN[_i] = {c: _G['ex'] for c in _G['cast']}
for _i in (2, 3, 6, 7, 10):
    LISTEN[_i]['ANDING'] = 'serious'

ADDR = {0: 'ANDING', 1: 'KUYA_BOYET', 2: None, 3: None, 4: 'ANDING', 5: 'CHEF_MIGS', 6: None, 7: None,
        8: 'ANDING', 9: 'LOLA_PACING', 10: None, 11: None}
LABELS = {0: ('PARES OVERLOAD', 'NAG-VIRAL SA SOCIAL MEDIA'), 4: ('PARES SA BAHAY', 'RECIPE NI CHEF MIGS'),
          8: ('ANG KUWENTO NG PARES', 'MULA BINONDO HANGGANG RETIRO')}

HOOK = dict(
    bg='overload_day',
    people=[('KUYA_BOYET', 205, 1660, 430, 'front', 'happy'), ('ANDING', 875, 1662, 430, 'front', 'happy')],
    vision=None, vx=540,
    promise=('GAANO KALAKI?', 'PART 3: PARES NGAYON'),
    rewind='PARES OVERLOAD...',
    title='PARES CULTURE',
)

OUTRO = dict(cta='SUBSCRIBE', cta_sub='para sa susunod na kuwento ng ANDINGTV!', banner='PARES CULTURE', title='ANDINGTV')

SFX = [(li, max(0.0, sec - 0.05), 'pop', -28) for li, its in INFO.items() for sec, _i, _l in its]
