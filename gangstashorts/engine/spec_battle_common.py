# MOTOR CITY CYPHER - original 3-part battle-rap skit (exec'd by spec_battle1/2/3.py). Not a remake of any film.
# Slim (pizza rider) meets the Wu (bus broke down in the snow); Snoop hosts the roller-rink cypher; OG ANDING (villain,
# Red Cap Crew) steals Slim's rhyme book. All verses original.
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_compton_common.py')).read())   # O_, slang_card, layouts
exec(open(os.path.join(_HERE, 'iconic.py')).read())                # iconic looks, real heights
use_iconic('EM', 'ODB', 'METH', 'RAE', 'SNOOP')
PALETTE = 'none'            # real artists + Anding keep their looks (red NYC cap)
ANDING = Person('#a8744f', 'short', '#151010', glasses=True, heritage='east_asian', build=1.05)
O_ANDING = O_(shirt='#111111', jacket='#b5121b', pants='#3d405b', shoes='#c68b59', hat=('cap_text', '#d00000', 'NYC', '#ffffff', 'Anton'),
              tag='OG ANDING', chain='gold', fit='baggy', tex={'pants': 'denim'})
O_ANDING['footwear'] = 'boots_leather'
CAST['ANDING'] = (ANDING, O_ANDING)
if 'ANDING' not in ORDER:
    ORDER.append('ANDING')
NICK['ANDING'] = 'OG'   # each character uses his own title for him: Snoop nephew/cuz, Wu son/God/boss, Slim boss/OG
LAY['ride4'] = [(205, 1640, 375), (480, 1655, 385), (680, 1655, 385), (865, 1635, 370)]
LAY['rink4'] = [(255, 1645, 385), (455, 1660, 390), (650, 1660, 390), (845, 1645, 385)]
LAY['five_b'] = [(240, 1640, 345), (390, 1655, 355), (540, 1668, 365), (690, 1655, 355), (845, 1640, 345)]

_XR = random.Random(21)
_EXTRAS = []
for _k in range(6):            # street extras of every background, walking past both ways
    _sk = ('#f1c27d', '#8d5524', '#c68642', '#e0ac69', '#3b2219', '#ffdbac')[_k]
    _hr = ('long', 'fade', 'bun', 'curly', 'locs', 'ponytail')[_k]
    _P = Person(_sk, _hr, ('#2b1d14', '#0d0907', '#3d2314', '#7a4a2a', '#0d0907', '#e9c46a')[_k], heritage='white')
    _P.female = _hr in ('long', 'bun', 'ponytail')
    _O = O_(shirt=('#457b9d', '#2a9d8f', '#e76f51', '#6d597a', '#264653', '#bc6c25')[_k],
            jacket=('#1d3557', '#3a5a40', '#7f5539', '#22223b', '#9d0208', '#344e41')[_k], pants='#2b2d42', shoes='#111111',
            hat=(('beanie', '#e63946'), None, ('beanie', '#ffd166'), None, ('cap', '#111'), None)[_k], fit='baggy')
    _EXTRAS.append((_P, _O, 1 if _k % 2 == 0 else -1, _XR.uniform(0, 1), _XR.uniform(0.55, 0.9)))


def street_extras(ctx, t, y=1215, h=235):
    for P, O, d, ph, spd in _EXTRAS:
        span = W + 400
        x = ((ph * span + d * t * 95 * spd) % span) - 200
        draw_person(ctx, P, O, x, y, h, 'r' if d > 0 else 'l', t, 'walk', 'neutral', phase=ph * 3)


def _moon_stars(ctx, t, x=860, y=260):
    rnd = random.Random(9)
    for k in range(55):
        a = 0.35 + 0.35 * math.sin(t * 2 + k)
        fill_ellipse(ctx, rnd.uniform(0, W), rnd.uniform(60, 700), 1.8, 1.8, '#ffffff', a)
    for r, a in ((150, 0.05), (110, 0.08), (85, 0.12)):
        fill_ellipse(ctx, x, y, r, r, '#fff3b0', a)
    fill_ellipse(ctx, x, y, 62, 62, '#fefae0')
    for dx, dy, rr in ((-18, -10, 11), (14, 16, 8), (20, -22, 6)):
        fill_ellipse(ctx, x + dx, y + dy, rr, rr, '#e9e3c9')


def _bus(ctx, t, x0=110, y0=1240, w=640, h=260):
    fill_ellipse(ctx, x0 + w / 2, y0 + h + 6, w * 0.55, 22, '#000000', 0.35)          # contact shadow
    fill_rrect(ctx, x0, y0, w, h, 26, '#f1f1f1'); rect(ctx, x0, y0 + h * 0.58, w, h * 0.16, '#7b2cbf')
    rect(ctx, x0, y0 + h * 0.76, w, h * 0.06, '#ffd166')
    for k in range(6):
        fill_rrect(ctx, x0 + 40 + k * 95, y0 + 30, 78, 88, 8, '#14213d'); fill_rrect(ctx, x0 + 46 + k * 95, y0 + 36, 30, 76, 6, '#3a86ff', 0.25)
    fill_rrect(ctx, x0 + w - 70, y0 + 30, 55, 150, 6, '#14213d')                   # door
    text(ctx, 'ON TOUR', x0 + w * 0.45, y0 + h * 0.66, 34, '#ffffff')
    rect(ctx, x0 - 4, y0 - 14, w + 8, 18, '#ffffff'); 
    for k in range(9):
        fill_ellipse(ctx, x0 + 30 + k * 70, y0 - 8, 40, 14, '#ffffff')               # snow on the roof
    for wx in (x0 + 110, x0 + w - 130):
        fill_ellipse(ctx, wx, y0 + h, 52, 52, '#111111'); fill_ellipse(ctx, wx, y0 + h, 24, 24, '#adb5bd')
    on = (int(t * 2.4) % 2) == 0                                                        # hazards blinking
    for hx in (x0 + 18, x0 + w - 18):
        fill_ellipse(ctx, hx, y0 + h * 0.86, 13, 9, '#ff9f1c' if on else '#7a4a00')
        if on:
            fill_ellipse(ctx, hx, y0 + h * 0.86, 46, 30, '#ff9f1c', 0.25)
    for k in range(4):                                                                  # steam from the dead engine
        p = (t * 0.5 + k / 4) % 1
        fill_ellipse(ctx, x0 + w - 40 + p * 30, y0 - 20 - p * 160, 18 + p * 40, 14 + p * 30, '#dee2e6', 0.35 * (1 - p))


def snow_road(ctx, t):
    """Detroit roadside, winter night: moon + stars, lamps, the Wu tour bus broken down, slush and extras."""
    street_night(ctx, t)
    _moon_stars(ctx, t)
    street_extras(ctx, t)
    for k in range(10):                                                                # slush + oil stains on the road
        fill_ellipse(ctx, 120 + (k * 113) % 860, 1520 + (k * 71) % 330, 70 + (k % 3) * 20, 16, ('#6c757d', '#3d3d3d', '#8d99ae')[k % 3], 0.45)
    rect(ctx, 0, 1300, W, 26, '#f8f9fa', 0.85)                                         # snow bank on the curb
    _bus(ctx, t)


def rink(ctx, t):
    """Roller-rink cypher: disco lights, neon, DJ booth, wood floor with soda spills, skaters behind."""
    club_set(ctx, t)
    neon_sign(ctx, 'MOTOR CITY CYPHER', 540, 440, 84, '#ffd60a', t)
    neon_sign(ctx, 'ROLLER RINK', 540, 535, 62, '#4cc9f0', t)
    fill_rrect(ctx, 650, 1060, 360, 140, 14, '#212529'); rect(ctx, 650, 1060, 360, 14, '#f72585')   # DJ booth
    for tx in (720, 900):
        fill_ellipse(ctx, tx, 1080, 60, 16, '#111'); fill_ellipse(ctx, tx, 1080, 18, 6, '#e63946')
    for k in range(4):
        P, O, d, ph, spd = _EXTRAS[k]
        span = W + 300
        x = ((ph * span + d * t * 160) % span) - 150
        draw_person(ctx, P, O, x, 1180, 220, 'r' if d > 0 else 'l', t, 'walk', 'happy', phase=ph * 3)
    for k in range(6):
        fill_ellipse(ctx, 160 + (k * 151) % 780, 1450 + (k * 97) % 380, 48, 12, ('#9c6644', '#e9c46a', '#e63946')[k % 3], 0.35)


def auto_social(groups, mood=None):
    """LISTEN + ADDR from the groups: each line is said to the last different speaker (else the next one);
    everyone else listens with the group's mood (or a per-line override)."""
    mood = mood or {}
    who = [l['who'] for l in LINES]
    lis, adr = {}, {}
    for G in groups:
        ls = G['lines']
        for i in ls:
            s = who[i]
            prev = [who[j] for j in ls if j < i and who[j] != s]
            nxt = [who[j] for j in ls if j > i and who[j] != s]
            tgt = prev[-1] if prev else (nxt[0] if nxt else None)
            adr[i] = tgt if tgt in G['cast'] else [c for c in G['cast'] if c != s][0]
            m = mood.get(i, G.get('ex', 'serious'))
            lis[i] = {c: (m.get(c, 'serious') if isinstance(m, dict) else m) for c in G['cast'] if c != s}
    return lis, adr



BG.update(snow_road=snow_road, rink=rink)
SET_WEATHER.update(snow_road='snow', rink=None)
SET_SFX.update(snow_road='car_pass', rink='crowd')


_FSK = ('#f1c27d', '#8d5524', '#c68642', '#e0ac69', '#3b2219', '#ffdbac', '#a0673f', '#6b4226')
_FHR = ('long', 'fade', 'bun', 'curly', 'locs', 'ponytail', 'short', 'braids_long', 'afro', 'buzz', 'waves', 'pixie')
_FHC = ('#2b1d14', '#0d0907', '#3d2314', '#7a4a2a', '#e9c46a', '#1a1110')
_FSH = ('#457b9d', '#2a9d8f', '#e76f51', '#6d597a', '#264653', '#bc6c25', '#e63946', '#ffd166', '#f1faee', '#8338ec')


def _fan(rng):
    """A human fan in the battle crowd (never the cow-style crowd_person)."""
    hr = rng.choice(_FHR)
    try:
        P = Person(rng.choice(_FSK), hr, rng.choice(_FHC), heritage=rng.choice(('white', 'black', 'latino', 'east_asian')))
    except Exception:
        P = Person(rng.choice(_FSK), 'short', rng.choice(_FHC), heritage='white')
    P.female = hr in ('long', 'bun', 'ponytail', 'braids_long', 'pixie')
    hat = rng.choice((None, None, ('beanie', '#e63946'), ('cap', '#111111'), ('beanie', '#ffd166'), ('cap', '#1d3557')))
    O = O_(shirt=rng.choice(_FSH), jacket=rng.choice((None, '#1d3557', '#3a5a40', '#22223b', '#9d0208')),
           pants=rng.choice(('#2b2d42', '#3d405b', '#1b263b')), shoes='#111111', hat=hat, fit='baggy')
    return P, O


def _audience(ctx, t, seed=77):
    """Battle crowd (user 2026-12-10): two packed rows of fans facing the battle, cheering, clapping, hands up."""
    rng = random.Random(seed)
    acts = ('cheer', 'clap', 'hands_up', 'cheer', 'stand', 'clap')
    for row, (y, h, n) in enumerate(((1250, 230, 12), (1345, 265, 10))):
        for i in range(n):
            P, O = _fan(rng)
            x = 45 + i * (990 / (n - 1)) + (row * 40) + rng.uniform(-14, 14)
            draw_person(ctx, P, O, x, y, h, 'front', t, acts[(i + row * 3) % len(acts)], 'happy', phase=i * 0.7 + row)


def battle_rink(ctx, t):
    """The roller-rink cypher with a packed crowd watching the battle."""
    rink(ctx, t)
    _audience(ctx, t)


BG.update(battle_rink=battle_rink)
SET_WEATHER.update(battle_rink=None)
SET_SFX.update(battle_rink='crowd')
