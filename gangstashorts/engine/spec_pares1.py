# PARES CULTURE PART 1 — "PINAGMULAN"
# SKIT_DIR=pares_part1  |  Platform: Facebook Reels (ANDINGTV)
# Style: Motor City/Ms. Jackson chibi engine + ANDINGTV environment engine (andingtv_env.py):
#   gangstashorts streetscape facades + André 3000 environment motion; pares cart centre-stage with customers
#   standing and eating (bowl held at the chest, spoon to the mouth, chewing; sipping broth; vendor ladling).

import os, math, json
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_compton_common.py')).read())
exec(open(os.path.join(_HERE, 'iconic.py')).read())
exec(open(os.path.join(_HERE, 'andingtv_env.py')).read())
exec(open(os.path.join(_HERE, 'andingtv_info.py')).read())
H_FRONT = 430          # Pampanga-style bigger chibi hosts
PET_SEED = 41
exec(open(os.path.join(_HERE, 'pets.py')).read())       # the user's own pets wander in (ANDINGTV rule)

PALETTE = 'none'

# ── EXTRAS (customers, vendors, pedestrians) ─────────────────────────────────

# ALL AGES (user 2026-12-11): kids (height ~0.7), teens (~0.88), adults, seniors (age=1: gray hair, wrinkles, crow's feet)
KID, TEEN, ADULT, SENIOR = (0.7, 0), (0.88, 0), (1.0, 0), (0.95, 1)


def _px(skin, hair, hc='#1a0f0a', female=False, build=1.0, glasses=False, age=ADULT):
    return Person(skin, hair, hc, female=female, glasses=glasses, heritage='filipino', build=build,
                  height=age[0], age=age[1])


VEND_BIN = (_px('#c8956c', 'gray_short', '#bdbdbd', glasses=True, age=SENIOR), O_(shirt='#f8f9fa', pants='#3d2b1f', shoes='#2b1a0f', hat=('bandana', '#c1121f')))   # lolo vendor
VEND_AVE = (_px('#9c6440', 'buzz'), O_(shirt='#f1faee', sleeves='tank', pants='#2b2d42', shoes='#111111', hat=('bandana', '#1d3557')))                        # manong
VEND_SAM = (_px('#a0724a', 'bun', female=True), O_(shirt='#ffd166', pants='#3d2b1f', shoes='#5c4033', hat=('headband', '#e63946')))                          # ate

EAT_BIN = [   # order: a = bowl (inner left), b = plate (inner right), c = sipping (far left), d = bowl (far right)
    (_px('#c8956c', 'gray_short', '#d6d6d6', build=1.05, glasses=True, age=SENIOR), O_(shirt='#e9ecef', jacket='#6c757d', pants='#343a40', shoes='#111111')),   # lolo, bowl
    (_px('#e0ac69', 'bob', female=True), O_(shirt='#e63946', pants='#1d3557', shoes='#f1faee')),                                                                 # tita, plate
    (_px('#e0ac69', 'pigtails', female=True, build=0.85, age=KID), O_(shirt='#ffafcc', pants='#5e60ce', shoes='#f1faee')),                                    # little girl sipping
    (_px('#8d5524', 'spiky', build=0.9, age=TEEN), O_(shirt='#ffd166', pants='#495057', shoes='#3d2b1f', hat=('cap', '#1d3557'))),                             # teen boy, bowl
]
EAT_AVE = [
    (_px('#8d5524', 'short', build=1.1), O_(shirt='#f1faee', sleeves='tank', pants='#2b2d42', shoes='#111111', hat=('cap', '#c1121f'))),                         # jeepney driver
    (_px('#c68642', 'sidepart'), O_(shirt='#a8dadc', tie='#1d3557', pants='#343a40', shoes='#111111')),                                                          # office worker, plate
    (_px('#e0ac69', 'bun', '#cfcfcf', female=True, glasses=True, age=SENIOR), O_(shirt='#ffafcc', jacket='#6d597a', pants='#2b2d42', shoes='#111111')),        # lola sipping
    (_px('#a8744f', 'curly_top', build=0.9, age=TEEN), O_(shirt='#ffd60a', pants='#264653', shoes='#f1faee')),                                                 # teen, bowl
]
EAT_SAM = [
    (_px('#c68642', 'undercut', age=TEEN), O_(shirt='#f8f9fa', pants='#212529', shoes='#111111')),                                                             # student, bowl
    (_px('#e0ac69', 'high_ponytail', female=True, age=TEEN), O_(shirt='#f8f9fa', pants='#1d3557', shoes='#111111')),                                           # student, plate
    (_px('#a8744f', 'bowl_cut', build=0.85, age=KID), O_(shirt='#f8f9fa', pants='#1d3557', shoes='#111111')),                                                  # grade-schooler sipping
    (_px('#8d5524', 'receding', '#9e9e9e', build=1.08, age=SENIOR), O_(shirt='#2a9d8f', pants='#495057', shoes='#f1faee')),                                   # lolo, bowl
]

CROWD = [('w%d' % k, _px(sk, hr, hc, female=f, age=ag), O_(shirt=sh, pants=pa, shoes='#111111'))
         for k, (sk, hr, hc, f, ag, sh, pa) in enumerate((('#c68642', 'short', '#1a0f0a', False, ADULT, '#457b9d', '#2b2d42'),
                                                          ('#e0ac69', 'pigtails', '#1a0f0a', True, KID, '#e76f51', '#264653'),
                                                          ('#8d5524', 'gray_short', '#d6d6d6', False, SENIOR, '#f4a261', '#343a40'),
                                                          ('#a8744f', 'ponytail', '#1a0f0a', True, TEEN, '#8338ec', '#2b2d42'),
                                                          ('#c8956c', 'bun', '#cfcfcf', True, SENIOR, '#e9ecef', '#495057'),
                                                          ('#9c6440', 'bowl_cut', '#1a0f0a', False, KID, '#06d6a0', '#1d3557'),
                                                          ('#a0724a', 'spiky', '#1a0f0a', False, TEEN, '#ffd166', '#212529')))]
CROWD_STUDENTS = [(n, P, dict(O, shirt='#f8f9fa')) for n, P, O in CROWD]


def _plaza_people(ctx, t, eaters, vendor, cart_x=545, cart_y=1452, night=False, tag='x'):
    """Customers standing and eating around the cart (behind/in front of it by depth), vendor ladling."""
    (pa, oa), (pb, ob), (pc, oc), (pd, od) = eaters
    av_eater(ctx, t, tag + 'c', pc, oc, 110, 1462, 'hr', 'sip', 0.15)
    av_pares_cart(ctx, t, cart_x, cart_y, night=night, vendor=(tag + 'v', vendor[0], vendor[1]))
    av_eater(ctx, t, tag + 'a', pa, oa, 398, 1492, 'sr', 'bowl', 0.0)
    av_eater(ctx, t, tag + 'b', pb, ob, 692, 1492, 'hl', 'plate', 0.45)
    av_eater(ctx, t, tag + 'd', pd, od, 975, 1462, 'l', 'bowl', 0.7)


# ── BACKGROUNDS ───────────────────────────────────────────────────────────────

BIN_STORES = [('HOPIA · TIKOY', '#c1121f', '#ffd166'), ('TEA HOUSE', '#fefae0', '#7f1d1d'), ('GOLD & JEWELRY', '#1b1b1b', '#ffd166'),
              ('DUMPLINGS', '#ffd166', '#9b2226'), ('HERBAL MEDICINE', '#2d6a4f', '#fefae0'), ('PANCITERIA', '#9b2226', '#fefae0'),
              ('HARDWARE', '#fefae0', '#1d3557'), ('BAKERY', '#f4d35e', '#7f4f24')]
BIN_WALLS = ['#b23a2e', '#e8d5b0', '#7a9e7e', '#c9a227', '#9b4a3c', '#f1e3c8']
AVE_STORES = [('SINE AVENIDA', '#1b1b1b', '#ffd166'), ('PARES · MAMI', '#ffd166', '#9b2226'), ('HOTEL', '#1b1b1b', '#ff4d6d'),
              ('PANCITERIA', '#9b2226', '#fefae0'), ('RECORD BAR', '#1d3557', '#ffd166'), ('SAPATERIA', '#fefae0', '#1b1b1b'),
              ('BARBERSHOP', '#fefae0', '#b5121b')]
AVE_WALLS = ['#6f4e37', '#8a5a44', '#5c677d', '#9b4a3c', '#7f5539']
SAM_STORES = [('PHOTOCOPY · XEROX', '#fefae0', '#1d3557'), ('PARES & MAMI', '#c1121f', '#ffd166'), ('BOARDING HOUSE', '#2d6a4f', '#fefae0'),
              ('COMPUTER SHOP', '#1d3557', '#4cc9f0'), ('SARI-SARI STORE', '#ffd166', '#9b2226'), ('SCHOOL SUPPLIES', '#f4a261', '#264653'),
              ('TAPSILOGAN', '#9b2226', '#fefae0'), ('BOOKSTORE', '#fefae0', '#7f4f24')]
SAM_WALLS = ['#e9d8a6', '#94d2bd', '#ee9b00', '#f2cc8f', '#a8dadc', '#e5989b']

LANES_BIN = [dict(kind='jeep', every=14, off=2, speed=300, dir=-1, y=1288, route='BINONDO · QUIAPO'),
             dict(kind='kalesa', every=26, off=6, speed=85, dir=1, y=1312)]
LANES_AVE = [dict(kind='jeep', every=12, off=1, speed=280, dir=-1, y=1288, route='AVENIDA · STA. CRUZ', pal=AV_JEEP[3]),
             dict(kind='car', every=17, off=4, speed=240, dir=1, y=1312, c='#7f4f24'),
             dict(kind='jeep', every=17, off=12.5, speed=260, dir=1, y=1312, route='MONUMENTO · PLAZA', pal=AV_JEEP[1])]
LANES_SAM = [dict(kind='jeep', every=13, off=3, speed=290, dir=-1, y=1288, route='ESPAÑA · QUIAPO', pal=AV_JEEP[2]),
             dict(kind='trike', every=9, off=1, speed=210, dir=1, y=1312, c='#1d4ed8')]

_META = {'bin': [], 'ave': [], 'sam': []}


def _bin_static(c):
    SS.skyline(c, 'day', seed=9)
    av_row(c, BIN_STORES, BIN_WALLS, seed=3, meta=_META['bin'])
    av_street(c, plaza='#c7b9a3', bricks=True)
    _bin_details(c)


def binondo_market(ctx, t):
    """Binondo, Ongpin-style street by day: shophouses with grilles, red lanterns swaying overhead, power lines with
    birds, a kalesa trotting and jeepneys passing, people walking, the pares cart under its big umbrella."""
    av_sky(ctx, t, 'day', sun=(880, 160), birds=0)
    av_cached(ctx, 'bin', _bin_static)
    av_window_life(ctx, t, _META['bin'])
    av_power_lines(ctx, t)
    av_cable_bundle(ctx, t, -60, 300, 1140, 260, 70, 12, 8, seed=11); av_cable_bundle(ctx, t, 70, 470, 1010, 500, 60, 8, 6, seed=12)
    av_cable_coil(ctx, 66, 640, 20, 5, 3); av_cable_coil(ctx, 1006, 660, 20, 5, 4)
    av_flock(ctx, t, 'pigeon', 7, 215, 0, seed=2, s=1.5, form='circle', period=16, spread=(240, 70))   # pigeons wheeling over Ongpin
    av_flock(ctx, t, 'swallow', 3, 120, 190, d=-1, seed=5, s=1.3, spread=(520, 110))                 # barn swallows swooping
    _neon_bin(ctx, t)
    av_lantern_string(ctx, t, -40, 470, 1120, 455, s=70, n=8)
    av_lantern_string(ctx, t + 2, -40, 640, 1120, 660, s=50, n=6, r=20)
    av_walkers(ctx, t, CROWD[:5])
    av_padyak(ctx, 975, 1166, t, 'TOTOY', '#e63946', flip=True, seed=3)
    _bys(ctx, t, [(0, 330, 1132, 'back'), (1, 905, 1136, 'front'), (2, 870, 1144, 'hl')])
    av_traffic(ctx, t, LANES_BIN)
    _plaza_people(ctx, t, EAT_BIN, VEND_BIN, tag='bin')
    _animals_bin(ctx, t)


def _ave_static(c):
    SS.skyline(c, 'night', seed=4)
    av_row(c, AVE_STORES, AVE_WALLS, night=True, seed=8, meta=_META['ave'])
    av_street(c, night=True, plaza='#8d8a83')
    av_road_wear(c, seed=8, night=True)


def avenida_night(ctx, t):
    """Avenida Rizal, 1970s night in light rain: neon over the shops, cinema marquee with chasing bulbs, lit and
    flickering windows, wet street with neon reflections, jeepneys with headlights, umbrellas, the pares cart's bulb."""
    av_sky(ctx, t, 'night', moon=(870, 200), clouds=5)
    av_cached(ctx, 'ave', _ave_static)
    av_window_life(ctx, t, _META['ave'], night=True)
    _neon_ave(ctx, t)
    for k in range(18):                                                     # cinema marquee chasing bulbs
        on = (k + int(t * 8)) % 3 == 0
        fill_ellipse(ctx, 640 + k * 24, 742, 6, 6, '#fff3b0' if on else '#6c5b3a')
    av_power_lines(ctx, t, night=True)
    av_flock(ctx, t, 'bat', 4, 235, 40, d=1, seed=4, s=1.6, form='erratic', spread=(700, 120))       # small bats flitting at night
    av_wet(ctx, t, [(230, '#ff4d6d'), (548, '#ffd60a'), (820, '#4cc9f0'), (300, '#7CFC9A'), (790, '#ff5ec4'), (120, '#ffe8a3'), (960, '#ffe8a3')])
    av_walkers(ctx, t, CROWD[2:7], umbrellas=True)
    av_padyak(ctx, 110, 1166, t, 'NENENG', '#1d3557', cover=True, seed=4)
    _bys(ctx, t, [(3, 700, 1132, 'back'), (1, 260, 1136, 'hr')])
    av_traffic(ctx, t, LANES_AVE, night=True)
    av_lamp(ctx, t, 120); av_lamp(ctx, t, 960)
    _plaza_people(ctx, t, EAT_AVE, VEND_AVE, night=True, tag='ave')
    _animals_ave(ctx, t)


def _sam_static(c):
    SS.skyline(c, 'sunset', seed=12)
    av_row(c, SAM_STORES, SAM_WALLS, seed=6, floors=(2, 3, 3, 4, 3), meta=_META['sam'])
    av_street(c, plaza='#cfc6b5')
    _sam_details(c)


def sampaloc_street(ctx, t):
    """España/Sampaloc in the golden afternoon: student district, laundry fluttering, acacia trees swaying,
    banderitas, tricycles and jeepneys, students walking home, the pares cart full of students."""
    av_sky(ctx, t, 'sunset', sun=(170, 430), birds=0)
    av_cached(ctx, 'sam', _sam_static)
    av_window_life(ctx, t, _META['sam'])
    av_laundry(ctx, t, 60, 560, 420, 575, seed=2); av_laundry(ctx, t, 735, 600, 1040, 590, seed=5)
    av_tree(ctx, t, 40, 1166, 0.8); av_tree(ctx, t + 1.7, 1050, 1166, 0.85)
    av_concrete_pole(ctx, t, 250, num='411', lamp_dir=1, seed=1); av_concrete_pole(ctx, t, 830, num='412', lamp_dir=-1, seed=2)
    av_cable_mess(ctx, t, (250, 830), top=250, drops=((120, 520), (520, 470), (700, 610), (960, 470)))
    av_tarp(ctx, t, 520, 296, 360, 74, seed=1)
    av_tin_ad(ctx, 842, 668, 76, 96)                                        # painted tin sign on the pole (invented)
    av_flock(ctx, t, 'egret', 5, 150, 55, d=1, seed=3, s=1.1, form='v')                             # egrets flying home at sunset
    av_flock(ctx, t, 'maya', 8, 300, 150, d=-1, seed=7, s=1.4, spread=(300, 60))                      # maya flock, bounding flight
    _neon_sam(ctx, t)
    av_banderitas(ctx, t, -20, 420, 1100, 430, s=60, n=22)
    av_walkers(ctx, t, CROWD_STUDENTS)
    av_tambayan(ctx, t, 360, 1150)
    av_padyak(ctx, 150, 1166, t, 'JOSUE', '#e85d04', seed=1); av_padyak(ctx, 965, 1166, t, 'MANG BERT', '#2a9d8f', flip=True, seed=2)
    _bys(ctx, t, [(3, 560, 1134, 'front'), (0, 600, 1138, 'sl'), (2, 330, 1140, 'back')])
    av_traffic(ctx, t, LANES_SAM)
    for k in range(3):                                                      # golden light shafts
        a = 0.05 + 0.02 * math.sin(t * 0.7 + k)
        poly(ctx, [(170, 430), (260 + k * 260, 1920), (420 + k * 260, 1920)], '#ffd6a5', a)
    _plaza_people(ctx, t, EAT_SAM, VEND_SAM, tag='sam')
    _animals_sam(ctx, t)


# ── REAL STREET DETAILS (from the user's reference photo, 2026-12-11) ───────
def _sam_details(c):
    av_rooftop(c, 440, 160, 560, seed=2)                                   # unfinished top floor, tank, dish
    av_brgy_sign(c, 578, 580, 140, brgy='411', zone='42')                    # barangay welcome board
    av_yero_awning(c, 430, 846, 120, 40, seed=3)                            # rusty yero over the side door
    av_road_wear(c, seed=5)


def _bin_details(c):
    av_rooftop(c, 20, 158, 420, rebar=False, seed=4)                        # water tank + dish on the yellow block
    av_tin_ad(c, 80, 548, 62, 90, line1='SARAP', line2='MAG-HOPIA!', brand='HOPIA', sub='HOPIA NI AH TING')
    av_road_wear(c, seed=6)


# ── NEON SIGNS (user 2026-12-11: "add some neon sign") ──────────────────────
def _neon_ave(ctx, t):
    """Avenida 1970s night: the whole strip is neon."""
    lv = av_neon_sign(ctx, t, 230, 318, 'PARES', '#ff4d6d', 56, icon='bowl', icon_c='#ffd60a', border='#4cc9f0',
                      sub='MAMI · LUGAW · SIOPAO', sub_c='#f1faee', seed=1, cable_to=(230, 400))
    av_neon_glow_wall(ctx, 230, 318, 260, 150, '#ff4d6d', lv)
    lv = av_neon_blade(ctx, t, 548, 200, 'HOTEL', '#ffd60a', 44, wall_side=-1, border='#ff4d6d', dead=1, seed=3)
    av_neon_glow_wall(ctx, 548, 330, 150, 220, '#ffd60a', lv)
    av_neon_arrow(ctx, t, 548, 520, 120, '#ffd60a', lv, d=-1, n=5)
    lv = av_neon_sign(ctx, t, 830, 300, 'SINE', '#4cc9f0', 60, icon='star', icon_c='#ffd60a', border='#ff5ec4',
                      mode='stutter', seed=4)
    av_neon_glow_wall(ctx, 830, 300, 230, 140, '#4cc9f0', lv)
    lv = av_neon_sign(ctx, t, 790, 648, 'KARAOKE', '#ff5ec4', 40, family='Pacifico', icon='mic', icon_c='#4cc9f0', seed=6)
    av_neon_glow_wall(ctx, 790, 648, 240, 120, '#ff5ec4', lv)
    lv = av_neon_sign(ctx, t, 270, 652, 'BUKAS 24 ORAS', '#7CFC9A', 34, border='#ffd60a', seed=8, mode='stutter')
    av_neon_glow_wall(ctx, 270, 652, 200, 90, '#7CFC9A', lv)


def _neon_bin(ctx, t):
    """Binondo by day: restaurant neon left on in daylight (colours visible, glow faint)."""
    av_neon_blade(ctx, t, 1010, 230, 'KAINAN', '#ff3b3b', 40, wall_side=-1, border='#ffd60a', lit=0.85, day=True, seed=2)
    av_neon_sign(ctx, t, 300, 668, 'SIOPAO', '#ff3b3b', 40, icon='bowl', icon_c='#ffd60a', border='#7CFC9A', lit=0.8, day=True, seed=3)
    av_neon_sign(ctx, t, 760, 668, 'TSAA', '#7CFC9A', 40, family='Lobster', icon='cup', icon_c='#f1faee', lit=0.0, day=True)  # switched off


def _neon_sam(ctx, t):
    """Sampaloc at sunset: shops switching their neon on for the night (start-up flicker)."""
    T = t % 30.0
    lv = av_neon_sign(ctx, t, 300, 690, 'LUGAWAN', '#ff9f1c', 40, icon='bowl', icon_c='#f1faee', border='#ff4d6d',
                      t_on=None if t > 30 else 2.0, seed=1)
    av_neon_glow_wall(ctx, 300, 690, 200, 100, '#ff9f1c', lv * 0.6)
    lv = av_neon_sign(ctx, t, 1000, 640, 'PRINT', '#4cc9f0', 34, border='#f1faee', t_on=None if t > 30 else 5.0, seed=2)
    av_neon_blade(ctx, t, 448, 230, 'KTV', '#ff5ec4', 46, wall_side=-1, border='#4cc9f0', mode='stutter', seed=5,
                  t_on=None if t > 30 else 8.0)


# ── ANIMALS (depend on the place) + BYSTANDERS (all angles) ──────────────────
BYS = [(_px('#c68642', 'long', female=True), O_(shirt='#f4a261', pants='#264653', shoes='#111111')),            # window-shopper
       (_px('#8d5524', 'gray_short', '#d6d6d6', age=SENIOR), O_(shirt='#e9ecef', pants='#495057', shoes='#3d2b1f', hat=('flatcap', '#6c757d'))),
       (_px('#e0ac69', 'bowl_cut', age=KID), O_(shirt='#ffd166', pants='#1d3557', shoes='#e63946')),
       (_px('#a8744f', 'wavy_bob', female=True, age=TEEN), O_(shirt='#cdb4db', pants='#2b2d42', shoes='#f1faee'))]


def _bys(ctx, t, spots):
    av_bystanders(ctx, t, [(BYS[i][0], BYS[i][1], x, y, f) for i, x, y, f in spots])


def _cat(ctx, t, D, x0, x1, y, ph=0.0, rest_mode='sit'):
    x, face, mv = av_wander(t, x0, x1, 0.45 * ppm(y), ph=ph, rest=0.9)
    av_cat(ctx, D, x, y, _av_sc(y, 0.36, 60), face, t, 'walk' if mv else rest_mode)


def _animals_bin(ctx, t):
    """Binondo by day: pigeons pecking on the plaza, a gray tabby prowling the curb, an aspin begging at the plate eater."""
    av_pigeon_flock(ctx, t, [330, 372, 418, 462, 505], 1582, seed=5)
    _cat(ctx, t, AV_STRAYCAT[0], 560, 650, 1600, ph=0.1, rest_mode='stalk')   # stalking the pigeons
    y = 1548; av_aspin(ctx, AV_ASPIN[0], 600, y, _av_sc(y, 0.7, 127), 1, t, 'beg')


def _animals_ave(ctx, t):
    """Avenida at night in the rain: an aspin curled up asleep under the cart, a tuxedo cat sheltering in a doorway,
    moths around the street lamps."""
    av_moths(ctx, t, 120, 668); av_moths(ctx, t + 3, 960, 668)
    y = 1470; av_aspin(ctx, AV_ASPIN[0], 560, y, _av_sc(y, 0.7, 127), -1, t, 'sleep')
    _cat(ctx, t, AV_STRAYCAT[2], 430, 430.1, 1132, rest_mode='sit')


def _animals_sam(ctx, t):
    """Sampaloc in the afternoon: a native rooster (crows now and then) and two hens pecking, an aspin trotting
    by on the far sidewalk, a white-and-orange cat sitting by the tree."""
    for k, (x0, x1, rooster, ph) in enumerate(((330, 420, True, 0.0), (440, 520, False, 0.33), (600, 680, False, 0.6))):
        y = 1570 + k * 6
        x, face, mv = av_wander(t, x0, x1, 0.25 * ppm(y), ph=ph, rest=1.4)
        av_chicken(ctx, x, y, _av_sc(y, 0.48 if rooster else 0.38, 60), face, t, ph=ph, rooster=rooster,
                   c=(None if rooster else ('#a0522d', '#d4a373', '#6f4518')[k]))
    y = 1150; x, face, mv = av_wander(t, 150, 980, 1.1 * ppm(y), ph=0.2, rest=0.3)
    av_aspin(ctx, AV_ASPIN[2], x, y, _av_sc(y, 0.7, 127), face, t, 'trot' if mv else 'sniff')
    _cat(ctx, t, AV_STRAYCAT[1], 95, 95.1, 1172)


BG.update(binondo_market=binondo_market, avenida_night=avenida_night, sampaloc_street=sampaloc_street)
SET_WEATHER.update(binondo_market='clear', avenida_night='rain', sampaloc_street='clear')
SET_SFX.update(binondo_market='murmur', avenida_night=None, sampaloc_street='murmur')

# ── CHARACTERS ────────────────────────────────────────────────────────────────

ANDING = Person('#a8744f', 'short', '#151010', glasses=True, heritage='filipino', build=1.0)
O_ANDING = O_(shirt='#6d1a2a', pants='#2b2b2b', shoes='#f1f1f1', hat=('cap', '#6b4a2f'), tag='ANDING', fit='regular')
LOLO_LIMS = Person('#c8956c', 'gray_short', '#d9d9d9', glasses=True, heritage='filipino', build=0.98, age=1, height=0.96)
O_LOLO_LIMS = O_(shirt='#f5f5f5', jacket='#f5f5f5', pants='#4a3728', shoes='#2b1a0f', tag='LOLO LIMS', fit='regular', tex={'jacket': 'knit'})
MANONG_ROGER = Person('#9c6440', 'short', '#1a0f0a', heritage='filipino', build=1.02)
O_MANONG_ROGER = O_(shirt='#f0e0c0', pants='#4a3728', shoes='#2b1a0f', hat=('bandana', '#8b1a1a'), tag='MANONG ROGER', fit='regular')
ESTUDIANTE = Person('#c8956c', 'short', '#1a0f0a', heritage='filipino', build=0.9, height=0.92)
O_ESTUDIANTE = O_(shirt='#f5f5f5', jacket='#c0392b', pants='#2c3e50', shoes='#1a0f0a', tag='ESTUDYANTE', fit='regular')

for _n, _pc in [('ANDING', (ANDING, O_ANDING)), ('LOLO_LIMS', (LOLO_LIMS, O_LOLO_LIMS)),
                ('MANONG_ROGER', (MANONG_ROGER, O_MANONG_ROGER)), ('ESTUDIANTE', (ESTUDIANTE, O_ESTUDIANTE))]:
    CAST[_n] = _pc
    if _n not in ORDER:
        ORDER.append(_n)
NICK.update(ANDING='Anding', LOLO_LIMS='Lolo Lims', MANONG_ROGER='Manong Roger', ESTUDIANTE='Estudyante')

# key person left, Anding right; wide apart so the pares cart stays visible between them
LAY['duo_w'] = [(205, 1660, 430), (875, 1662, 430)]

# ── TRAFFIC SOUND CUES (synced to each vehicle crossing the centre) ───────────

def _span(first, last):
    try:
        L = json.load(open(os.path.join(_HERE, '..', os.environ.get('SKIT_DIR', 'pares_part1'), 'lines.json')))
        S = [l for l in L if not l.get('hook')]
        return S[last]['end'] - S[first]['start']
    except Exception:
        return 30.0


def _cues(first, last, lanes):
    out = []
    for tt, kind in av_pass_times(lanes, _span(first, last) - 1.0):
        snd = {'jeep': 'jeep_idle', 'car': 'car_pass', 'trike': 'moto', 'kalesa': 'hooves'}[kind]
        out.append((first, max(0.0, tt - 0.8), snd))
        if kind == 'jeep' and int(tt) % 2 == 0:
            out.append((first, tt, 'horn'))
        if kind == 'kalesa':
            out.append((first, tt + 0.6, 'neigh'))
    return out

# ── ENVIRONMENT SFX (user 2026-12-11: "add all kind of sound effects in the environment") ─────────────────
# every set gets its own layer: the cart (pot boiling, ladle, spoons clinking on bowls, someone sipping), the animals
# you can see (pigeons, cats, aspin, rooster + hens), the street (jeepneys, kalesa hooves, tricycles, padyak bell, neon hum).
def _amb(first, last, beds=(), every=()):
    span = _span(first, last)
    out = []
    for kind, step in beds:                       # looping beds
        tt = 0.2
        while tt < span - 0.5:
            out.append((first, round(tt, 2), kind)); tt += step
    for kind, t0, step in every:                  # spot sounds
        tt = t0
        while tt < span - 0.6:
            out.append((first, round(tt, 2), kind)); tt += step
    return out


AMB_BIN = _amb(0, 3, beds=(('boil', 3.9),), every=(('ladle', 2.1, 6.4), ('clink', 3.3, 5.1), ('slurp', 4.4, 8.4),
                                                    ('coo', 1.2, 7.3), ('flap', 9.5, 17.0), ('bark', 6.0, 13.0),
                                                    ('meow', 15.5, 21.0), ('chime', 11.0, 19.0)))
AMB_AVE = _amb(4, 7, beds=(('boil', 3.9), ('neon_hum', 3.8)), every=(('ladle', 1.6, 6.4), ('clink', 2.9, 5.6),
                                                                      ('slurp', 5.2, 8.4), ('meow', 8.0, 16.0)))
AMB_SAM = _amb(8, 11, beds=(('boil', 3.9),), every=(('rooster', 1.5, 13.0), ('cluck', 4.2, 7.5), ('ladle', 2.4, 6.4),
                                                    ('clink', 3.6, 5.3), ('slurp', 6.1, 8.4), ('bark', 9.0, 14.0),
                                                    ('bike_bell', 5.5, 12.0)))


# ── ANDING TEACHER BODY LANGUAGE + COMIC INFO BUBBLES (user 2026-12-11) ─────
# Anding explains like a teacher: opens with a presenting palm, talks with his hands, thinks on the questions, turns to the
# cart and points at the pares when he names what is in it, big V on the punchlines; it varies line by line.
GESTURE = {
    0: [(0.0, 1.0, 'present')], 1: [(0.0, 1.0, 'idle_talk')],
    2: [(0.0, 0.14, 'present'), (0.14, 0.42, 'idle_talk'), (0.42, 0.62, 'think'), (0.62, 1.0, 'look')],
    3: [(0.0, 0.45, 'look'), (0.45, 0.68, 'look_talk'), (0.72, 1.0, 'big')],
    4: [(0.0, 1.0, 'present')], 5: [(0.0, 1.0, 'idle_talk')],
    6: [(0.0, 0.3, 'think'), (0.3, 0.46, 'idle_talk'), (0.46, 0.62, 'present'), (0.62, 1.0, 'look')],
    7: [(0.0, 0.2, 'look'), (0.2, 0.48, 'idle_talk'), (0.5, 0.72, 'shrug'), (0.76, 1.0, 'big')],
    8: [(0.0, 1.0, 'hands_up')], 9: [(0.0, 1.0, 'idle_talk')],
    10: [(0.0, 0.3, 'present'), (0.3, 0.6, 'idle_talk'), (0.6, 1.0, 'look')],
    11: [(0.0, 0.3, 'think'), (0.3, 0.66, 'idle_talk'), (0.7, 1.0, 'present')],
}
INFO = {   # line: [(seconds into the line, icon, label)]
    2: [(8.0, 'braise', 'BRAISING'), (8.9, 'soy', 'TOYO'), (9.35, 'anise', 'STAR ANISE'), (10.25, 'sugar', 'ASUKAL'),
        (11.05, 'flame', 'MAHINANG APOY')],
    3: [(0.0, 'brisket', 'BEEF BRISKET'), (0.9, 'litid', 'LITID'), (3.7, 'sabaw', 'MALAPOT NA SABAW')],
    6: [(0.2, 's70', "DEKADA '70"), (6.6, 'pairs', 'BEEF + SINANGAG')],
    7: [(1.1, 'sabaw', 'MAINIT NA SABAW'), (2.4, 'price', 'MURA!'), (3.8, 'clock', 'MADALING-ARAW'),
        (6.2, 'aroma', 'AMOY HANGGANG KANTO')],
    10: [(4.7, 'baon', 'KAPOS SA BAON'), (6.4, 'mami', 'PARES MAMI'), (7.35, 'chicken', 'CHICKEN PARES')],
    11: [(2.25, 'qc', 'QUEZON CITY?')],
}


def _front(ctx, t, tg, li, pos):
    items = INFO.get(li)
    if not items:
        return
    s0, s1 = LINES[li]['start'], LINES[li]['end']
    for k, (sec, icon, label) in enumerate(items):
        a = s0 + sec - 0.1
        b = min(s0 + items[k + 1][0] - 0.1 if k + 1 < len(items) else s1, a + 2.8)
        b = max(b, a + 1.0)
        ax = pos.get('ANDING', (875, 1662, 430))
        info_bubble(ctx, tg, a, b, icon, label, 420, 800, (ax[0], ax[1] - ax[2] * 0.95), t)


# ── GROUPS ────────────────────────────────────────────────────────────────────

GROUPS = [
    dict(lines=[0, 1, 2, 3], cast=['LOLO_LIMS', 'ANDING'], vo=(), lay='duo_w', bg='binondo_market', hand=(),
         no_gesture=False, ex='happy', wardrobe='none', front=_front, title='BINONDO, MAYNILA', sfx=_cues(0, 3, LANES_BIN) + AMB_BIN),
    dict(lines=[4, 5, 6, 7], cast=['MANONG_ROGER', 'ANDING'], vo=(), lay='duo_w', bg='avenida_night', weather='rain',
         hand=(), no_gesture=False, ex='happy', wardrobe='none', front=_front, title='AVENIDA RIZAL, MAYNILA', sfx=_cues(4, 7, LANES_AVE) + AMB_AVE),
    dict(lines=[8, 9, 10, 11], cast=['ESTUDIANTE', 'ANDING'], vo=(), lay='duo_w', bg='sampaloc_street', hand=(),
         no_gesture=False, ex='happy', wardrobe='none', front=_front, title='SAMPALOC · ESPAÑA, MAYNILA', sfx=_cues(8, 11, LANES_SAM) + AMB_SAM),
]

LISTEN = {}
for _G in GROUPS:
    for _i in _G['lines']:
        LISTEN[_i] = {c: _G['ex'] for c in _G['cast']}
for _i in (2, 3, 6, 7, 10, 11):
    LISTEN[_i]['ANDING'] = 'serious'

ADDR = {0: 'ANDING', 1: 'LOLO_LIMS', 2: None, 3: None, 4: 'ANDING', 5: 'MANONG_ROGER', 6: None, 7: None,
        8: 'ANDING', 9: 'ESTUDIANTE', 10: None, 11: None}
LABELS = {0: ('PINAKAMATANDANG CHINATOWN', 'ITINATAG NOONG 1594'), 4: ('DEKADA SITENTA', 'KAINAN SA LANSANGAN'),
          8: ('ESTUDYANTE TERRITORY', 'UNIVERSITY BELT')}
VISION = {}
VSPAN = {}
OPEN_LOOP = {}
SLANG = {}

HOOK = dict(
    bg='binondo_market',
    people=[('LOLO_LIMS', 205, 1660, 430, 'front', 'happy'), ('ANDING', 875, 1662, 430, 'front', 'happy')],
    vision=None, vx=540,
    promise=('BAKIT "PARES"?', 'PART 1: PINAGMULAN'),
    rewind='NAGSIMULA SA BINONDO...',
    title='PARES CULTURE',
)

OUTRO = dict(cta='SUBSCRIBE', cta_sub='para sa Part 2 ng Pares Culture!', banner='PARES CULTURE', title='ANDINGTV')

# info bubble pop-in sound
SFX = [(li, max(0.0, sec - 0.05), 'pop', -28) for li, its in INFO.items() for sec, _i, _l in its]
