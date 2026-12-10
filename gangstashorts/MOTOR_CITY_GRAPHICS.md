# Motor City Cypher — Graphics Reference ("8 Mile" look)

The house look for gangstashorts skits since 2026-12-10 ("do it same Eminem 8 Mile render"). Original sets and an original story; not a remake of any film. This file pulls together everything that makes up the look, so any new skit can copy it.

![Hook · Snow road · Roller rink · Battle rink](motorcity_graphics/contact_sheet.jpg)

| Hook card | Snow road | Roller rink | Battle rink (crowd) |
|---|---|---|---|
| ![](motorcity_graphics/hook.jpg) | ![](motorcity_graphics/snow_road.jpg) | ![](motorcity_graphics/rink.jpg) | ![](motorcity_graphics/battle_rink.jpg) |

---

## 1. What makes the look

1. **Real-scale sets in perspective.** `_setk(horizon)` + `ppm(y)` (pixels per metre) + `floor_x(x_m, y)`. Props are placed in metres so they sit at the same scale as the people.
2. **Layered depth.** Sky gradient, then background buildings/neon, then a mid layer (bars, DJ booth, bus), then **walking extras** behind the cast, then the cast, then the floor detail (spills, slush, confetti).
3. **Animated everything (`t`).** Sweeping light beams, a twinkling moon and stars, blinking hazards, engine steam, bouncing meters, a mirror ball, scrolling floor lights, a cheering crowd.
4. **Neon signage** with `neon_sign()`: a dark rounded plate behind glowing Bebas Neue lettering (`color_logo(..., 'neon', glow=c)`).
5. **Human extras only.** `_EXTRAS` walkers and the `_fan()` crowd, all built with `Person(...)`. Never `crowd_person` or other cow helpers (human world rule).
6. **Weather per set.** `SET_WEATHER` (`snow` on the road). Indoors is `None`. For rain/storm sets with people inside, use group `wardrobe='none'` so nobody gets a raincoat.
7. **SFX per set.** `SET_SFX` (`car_pass` on the road, `crowd` in the rink).
8. **Real artists in their iconic looks.** `use_iconic('EM','ODB','METH','RAE','SNOOP')`, real heights from `iconic.py`, `PALETTE='none'`. OG Anding: red NYC cap, glasses, red jacket, gold chain.
9. **Overlays (from render_cowvoice).**
   - Rainbow "gangstashorts" frame and gold inner border.
   - Gold scene-title pill.
   - Hook card (promise line + "rewind").
   - Word-by-word speech bubbles.
   - SLANG cards (region + meaning).
   - OPEN_LOOP "?" banners.
   - Name tags.
   - Badge line at the bottom.
   - TO BE CONTINUED / THE END outro.

## 2. Colour palette

| Use | Colours |
|---|---|
| Club / rink sky | `#10002b` → `#3c096c` gradient; floor tiles `#3c096c` / `#5a189a`; bar `#240046` + rim `#c77dff` |
| Light beams / neon | `#f72585` pink · `#4cc9f0` cyan · `#ffd60a` yellow (alpha 0.12 beams) |
| Night street | sky `#03045e` → `#1b263b`; buildings `#0d1b2a`; lit windows `#ffd166` @0.7; lamps `#fff3b0`; road `#212529`; sidewalk `#6c757d` |
| Moon | `#fefae0` with halo `#fff3b0` (0.05–0.12), craters `#e9e3c9` |
| Tour bus | body `#f1f1f1`, stripe `#7b2cbf`, trim `#ffd166`, windows `#14213d`, hazards `#ff9f1c` |
| DJ booth | `#212529` + top `#f72585`, platters `#111` / `#e63946` |
| Extras' clothes | `#457b9d #2a9d8f #e76f51 #6d597a #264653 #bc6c25` + jackets `#1d3557 #3a5a40 #7f5539 #22223b #9d0208 #344e41` |

> **New rule (2026-12-10):** next skits push these **more vivid**, and the cast must **contrast** with the set (bright outfits on dark sets, soft rim light, calmer area behind people).

## 3. Layouts (x, feet_y, height in px)

| Name | Positions |
|---|---|
| `ride4` | (205,1640,375) (480,1655,385) (680,1655,385) (865,1635,370) |
| `rink4` | (255,1645,385) (455,1660,390) (650,1660,390) (845,1645,385) |
| `five_b` | (240,1640,345) (390,1655,355) (540,1668,365) (690,1655,355) (845,1640,345) |
| `porch3` (Ms. Jackson) | (300,1665,430) (610,1600,405) (850,1585,390) |
| `porch3w` (wider) | (250,1665,430) (575,1600,405) (875,1585,390) |
| `porch2` | (380,1610,420) (720,1600,405) |

## 4. How to render

Run from `engine/`:

```bash
# still check (no full render), writes <dir>/still_<t>.png
STILLS=3,12,40 SKIT_DIR=battle1 SKIT_SPEC=spec_battle1.py FEAT_SCALE=1.0 ARTIST_MOVES=1 \
  SCENES=scenes_wuskit LEGS=0.62 python3 render_cowvoice.py ../battle1/plan.json

# full render (runs rule_check first) -> <dir>/<prefix>_FINAL.mp4 + previews_out/<name>
cd .. && bash engine/render_part.sh battle1 spec_battle1.py gangstashorts_battle1_preview.mp4
```

Exec chain: `spec_battleN.py` → `spec_battle_common.py` → `spec_compton_common.py` (O_, slang cards, layouts) + `iconic.py` (+ `iconic_top100.py`) → base kit `skit_kit.py` (`club_set`, `street_night`, `neon_sign`, `floor_tiles`, `draw_person`...).

### Checklist for a new skit in this look
- [ ] `exec` `spec_battle_common.py` (or a spec that does), then `use_iconic(...)` for the cast.
- [ ] Each speaking character's Person variable is named exactly like its CAST key (rule_check enforces this).
- [ ] Sets built in the same layered style and registered with `BG.update`, `SET_WEATHER.update` and `SET_SFX.update`.
- [ ] Groups use `hand=()` and `no_gesture=True`, and `wardrobe='none'` when weather shouldn't dress people.
- [ ] LABELS, SLANG, OPEN_LOOP (≤ ~18 chars), HOOK, OUTRO, `auto_social(GROUPS, moods)`.
- [ ] Wavs: leave ~0.4 s trailing silence (the renderer drops pad beyond the file end; maxgap caps pauses).
- [ ] Check STILLS, render, aim for 56–60 s, make the std_thumb.py thumbnail, and use it as the first frame of the posted video.

---

## 5. Characters

![Main cast](motorcity_graphics/characters_lineup.png)

**Character style = the 8 Mile chibi look, NOT the old flat engine figures.** `scenes_wuskit.py` sets `STYLE_25D = True`, and `render.py` then applies `E.STYLE.update(head=2.45, eye=1.28, blush=0.2, legs=0.62, norm=0.93, shade=True, face='ref')`. That gives big round heads, big eyes, short legs and soft shading. `render_cowvoice.py` also imports `cows`, which wraps `draw_person`; with `COW_ALL` off the characters stay human. Drawing a character outside the renderer without these settings brings back the old graphics, so always set them first.

All drawn by `engine.draw_person(ctx, P, O, x, feet_y, h, facing, t, action, expression)`. Each character is a pair: `P` is the **Person** (body and face) and `O` is the **outfit** dict. The five real artists come from the iconic library (`engine/iconic.py`, loaded with `use_iconic('EM','ODB','METH','RAE','SNOOP')`). OG ANDING is the channel's own original character. He is defined in `spec_battle_common.py`.

### 5.1 Main cast

| Key | Tag on screen | Called (NICK) | Role in the story | Skin / hair | Build | Real height → `P.height` | Outfit |
|---|---|---|---|---|---|---|---|
| `EM` | EMINEM | Slim | pizza rider, the hero | `#f1c27d` / bleached buzz `#f3e9b5`, blue eyes `#3a6ea5` | 1.0 | 68 in → 0.972 | white tee, baggy denim `#3d5a80`, white shoes, **silver** chain |
| `ODB` | OL' DIRTY | Dirty | Wu crew | `#4f2c1d` / long braids, goatee | 1.05 | 69 in → 0.986 | charcoal tee `#2b2b2b`, black pants, tan boots `#d4a373`, gold chain |
| `METH` | METHOD MAN | Meth | Wu crew | `#6b3e26` / cornrows | 1.15 | 72 in → 1.028 | grey hoodie `#8d99ae` (long sleeves), black pants, tan boots, gold chain |
| `RAE` | RAEKWON | Rae | Wu crew | `#6b3e26` / short, full beard | 1.1 | 69 in → 0.986 | navy **satin** jacket `#1d3557` over grey `#3a3a3a`, tan boots, gold chain |
| `SNOOP` | SNOOP DOGG | Snoop | hosts the rink cypher | `#6b3e26` / long braids, goatee | 0.78 (slim) | 76 in → 1.084 | blue **flannel** `#1d4e89` buttoned to the collar, khakis `#c2a878`, white shoes |
| `ANDING` | OG ANDING | OG | villain (Red Cap Crew), steals Slim's rhyme book | `#a8744f` / short `#151010`, glasses, east-asian features | 1.05 | — → 1.0 | red jacket `#b5121b` over black tee, red **NYC** cap (`cap_text`, Anton font), baggy denim `#3d405b`, brown leather boots, gold chain |

Rules these follow:
- **Height:** `P.height = 1 + (inches - 70) * 0.014`, from the artist's real height (`HEIGHT_IN`). **Build** is body width (`BUILD` overrides, e.g. Snoop 0.78).
- **Iconic look:** each artist wears one look from a famous era (Slim Shady white tee, Doggystyle flannel, Wu-era hoodies). No real logos and no brand marks. The tag shows the stage name.
- **Heritage:** the face structure (nose width, lip fullness, eye opening) comes from `HERITAGE[heritage]`. It is subtle and never a caricature.
- **NICK:** this is what the other characters call each one in dialogue (e.g. "Slim", "Dirty", "OG").
- **PALETTE = 'none':** the real artists keep their own colours. The palette recolouring used in other skits is off here.

### 5.2 Street extras (snow road / city)

![Street extras](motorcity_graphics/extras_lineup.png)

`_EXTRAS` holds six fixed walkers with a seed of 21: mixed skin tones; long, fade, bun, curly, locs and ponytail hair; jackets in navy, olive, brown, midnight, deep red and forest; and some beanies or caps. `street_extras(ctx, t)` walks them both ways across the frame at y=1215, h=235, behind the cast.

### 5.3 Battle crowd (roller rink)

![Battle crowd fans](motorcity_graphics/crowd_fans.png)

`_fan(rng)` builds a random **human** fan. The cow-style `crowd_person` is never used here. A fan gets 12 hair styles, 4 heritages, 10 shirt colours, an optional jacket and an optional beanie or cap. `_audience(ctx, t)` packs two rows (12 at y 1250/h 230 and 10 at y 1345/h 265). They face the battle and cycle `cheer / clap / hands_up / stand` with `happy` faces.

### 5.4 Poses and faces you can use

- **Facing:** `'front'`, `'l'`, `'r'`
- **Actions:** `stand`, `walk`, `idle_talk`, `mic`, `point`, `cheer`, `clap`, `hands_up`, `dance`, `shrug`, `fistbump`, `hip`, `phone`, … (the full list is the `action ==` branches in `engine.py`)
- **Expressions:** `happy`, `serious`, `cheer`, `shock`, `sad`, `worried`, `angry`, `smirk`. Do not use `excited` or `surprised`; they are not valid.
- **Lip-sync:** the CAST key must equal the Person variable name (`CAST['EM'] = (EM, O_EM)`). `rule_check.py` enforces this.

### 5.5 Source: the iconic entries (`engine/iconic.py`)

```python
# Snoop Dogg (Doggystyle era): long braids, blue plaid flannel buttoned to the top, khakis, tall and slim
'SNOOP': (Person('#6b3e26', 'braids_long', '#0d0907', facial='goatee', build=0.82, heritage='black'),
          _O(shirt='#1d4e89', pants='#c2a878', shoes='#ffffff', tag='SNOOP DOGG', sleeves='long', collar=True,
             tex={'shirt': 'flannel'})),
# Eminem (Slim Shady era): bleached buzz, plain white tee, baggy jeans, silver chain
'EM': (Person('#f1c27d', 'buzz', '#f3e9b5', build=1.0, heritage='white', eye='#3a6ea5'),
       _O(shirt='#ffffff', pants='#3d5a80', shoes='#ffffff', tag='EMINEM', chain='silver', tex={'pants': 'denim'})),
# Method Man: cornrows, grey hoodie, gold chain
'METH': (Person('#6b3e26', 'cornrows', '#0d0907', build=1.15, heritage='black'),
         _O(shirt='#8d99ae', pants='#1f1f1f', shoes='#d4a373', tag='METHOD MAN', chain='gold', sleeves='long',
            tex={'shirt': 'hoodie'})),
# Raekwon: goose-down jacket, kangol-free, beard
'RAE': (Person('#6b3e26', 'short', '#0d0907', facial='beard', build=1.1, heritage='black'),
        _O(shirt='#3a3a3a', jacket='#1d3557', pants='#1f1f1f', shoes='#d4a373', tag='RAEKWON', chain='gold',
           tex={'jacket': 'satin'})),
# Ol' Dirty Bastard: wild braids, gold chain
'ODB': (Person('#4f2c1d', 'braids_long', '#0d0907', facial='goatee', build=1.05, heritage='black'),
        _O(shirt='#2b2b2b', pants='#1f1f1f', shoes='#d4a373', tag="OL' DIRTY", chain='gold')),

# real stature + frame
HEIGHT_IN = {..., 'SNOOP': 76, 'EM': 68, 'METH': 72, 'RAE': 69, 'ODB': 69, ...}
BUILD = {..., 'SNOOP': 0.78, ...}
for _nm, _in in HEIGHT_IN.items():
    if _nm in ICONIC:
        ICONIC[_nm][0].height = round(1 + (_in - 70) * 0.014, 3)

def use_iconic(*names):
    """Add artists from the library to the cast (in their iconic look)."""
    for n in names:
        CAST[n] = ICONIC[n]
        globals()[n] = ICONIC[n][0]
        globals()['O_' + n] = ICONIC[n][1]
        if n not in ORDER:
            ORDER.append(n)
```

OG ANDING (from `spec_battle_common.py`; the full file is in section 6):

```python
ANDING = Person('#a8744f', 'short', '#151010', glasses=True, heritage='east_asian', build=1.05)
O_ANDING = O_(shirt='#111111', jacket='#b5121b', pants='#3d405b', shoes='#c68b59',
              hat=('cap_text', '#d00000', 'NYC', '#ffffff', 'Anton'),
              tag='OG ANDING', chain='gold', fit='baggy', tex={'pants': 'denim'})
O_ANDING['footwear'] = 'boots_leather'
CAST['ANDING'] = (ANDING, O_ANDING)
NICK['ANDING'] = 'OG'
```

### 5.6 Making a new character (API)

```python
Person(skin, hair='short', hair_color='#141010', facial=None, eye='#3b2314', build=1.0, female=False,
       lashes=False, earrings=None, glasses=False, brow=1.0, lips=None, beard_color=None, age=0,
       heritage=None, curvy=False, height=1.0, muscle=None, belly=None, bust=None, hips=None,
       face_shape=None, eye_style=None, ear_style=None, lip_style=None, lip_finish=None)

outfit(shirt='#ffffff', pants='#1f2a44', shoes='#e63946', jacket=None, hat=None, chain=None, pendant=None,
       tag=None, watch=False, sleeves='short', dress=None, sole='#ffffff', stripe=None, tie=None, trunks=None,
       gloves=None, shirtless=False, collar=False, jersey=None, sock=None)
# extra wardrobe keys: shorts, skirt, coat, hoodie, puffer, raincoat, scarf,
#   footwear='sneakers'|'leather'|'flipflops'|'sandals'|'boots_rubber'|'boots_leather'|'heels'
# O_(...) in spec_compton_common.py wraps outfit() and adds fit= and tex= ({'pants':'denim','shirt':'hoodie'|'flannel','jacket':'satin'})
```

Recipe: `NEW = Person(...)`, then `O_NEW = O_(...)`, `CAST['NEW'] = (NEW, O_NEW)`, `ORDER.append('NEW')` and `NICK['NEW'] = '...'`. Give the new character a contrasting jacket or hat so they pop on the dark purple club or snow-night sets (see the VIVID COLORS + CHARACTER CONTRAST rule).

---

## 6. Source: `engine/spec_battle_common.py` (the Motor City sets)

```python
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
```

## 7. Source: `engine/spec_battle1.py` (example episode spec)

```python
# MOTOR CITY CYPHER - PART 1 "THE BOOK"  (SKIT_DIR=battle1)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_battle_common.py')).read())
LABELS = {0: ('MOTOR CITY CYPHER', 'FICTIONAL SKIT')}
SLANG = {1: ('BABY', "= Dirty's word for everybody", 'BROOKLYN'), 2: ('SON', '= my man', 'STATEN IS.'),
         4: ('FO SHIZZLE', '= for sure', 'LONG BEACH'), 6: ('WORD IS BOND', '= I promise', 'STATEN IS.')}
VISION = {}
VSPAN = {}
OPEN_LOOP = {3: ('WHO IS THE CHAMP?', 640), 9: ('CAN SLIM WIN WITHOUT IT?!', 1040)}
GROUPS = [
    dict(lines=[0, 1, 2, 3], cast=['EM', 'ODB', 'METH', 'RAE'], lay='ride4', bg='snow_road', weather='snow', hand=(),
         pose={'EM': ('ride', 'moto', '#e63946', False)}, ex='happy', title='DETROIT, WINTER NIGHT'),
    dict(lines=[4, 5, 6, 7, 8, 9], cast=['ANDING', 'EM', 'METH', 'SNOOP'], lay='rink4', bg='rink', hand=(),
         ex='serious', title='THE ROLLER RINK'),
]
ACT_OVR = {'SNOOP': (4, 4, 'dance')}
HANDOFF = {7: ('EM', 'book', 0.3)}
LISTEN, ADDR = auto_social(GROUPS, {3: 'shock', 5: 'angry', 6: 'shock', 7: 'shock', 8: 'angry', 9: 'serious'})
HOOK = dict(bg='rink', people=[('ANDING', 300, 1650, 440, 'r', 'smirk'), ('EM', 760, 1650, 440, 'l', 'angry')],
            vision=None, vx=600, promise=('A PIZZA BOY VS THE CHAMP', 'WHO RUNS THE CYPHER?'), rewind='1 HOUR EARLIER...',
            title='MOTOR CITY CYPHER')
OUTRO = dict(cta='BOOK', cta_sub='for PART 2', banner='TO BE CONTINUED...', title='PART 2 NEXT')
```

## 8. Base kit functions used (from `engine/skit_kit.py`)

```python
def club_set(ctx, t):
    _setk(1170)
    vgrad(ctx, 0, 0, W, KW, [(0, '#10002b'), (1, '#3c096c')])
    for k in range(6):
        a = math.sin(t * 0.9 + k) * 0.5
        poly(ctx, [(180 + k * 145, 380), (180 + k * 145 + math.sin(a) * 900 - 60, KW), (180 + k * 145 + math.sin(a) * 900 + 60, KW)],
             ('#f72585', '#4cc9f0', '#ffd60a')[k % 3], 0.12)
    m = ppm(KW)
    rect(ctx, 0, KW - 1.1 * m, W, 1.1 * m, '#240046'); rect(ctx, 0, KW - 1.1 * m, W, 0.06 * m, '#c77dff')
    for k in range(9):                                        # bottles on the back bar
        bx = floor_x(-5 + k * 1.25, KW); fill_rrect(ctx, bx - 0.05 * m, KW - 1.45 * m, 0.1 * m, 0.33 * m, 2, ('#2d6a4f', '#ffd166', '#e63946')[k % 3])
    neon_sign(ctx, 'VIP', floor_x(-3.5, KW), KW - 3.4 * m, max(30, int(1.0 * m)), '#ffd60a', t)
    neon_sign(ctx, 'AFTER DARK', floor_x(3.4, KW), KW - 3.4 * m, max(26, int(0.7 * m)), '#4cc9f0', t)
    ball = (540, 430); fill_ellipse(ctx, *ball, 0.35 * m, 0.35 * m, '#ced4da')
    for k in range(10):
        a = t + k; fill_ellipse(ctx, ball[0] + math.cos(a) * 0.2 * m, ball[1] + math.sin(a * 1.3) * 0.2 * m, 3, 3, '#ffffff')
    floor_tiles(ctx, '#3c096c', '#5a189a', 1.0)
    for k in range(12):
        fill_ellipse(ctx, 180 + (k * 97 + t * 60) % 720, 1250 + (k * 53) % 500, 18, 6, ('#f72585', '#4cc9f0', '#ffd60a')[k % 3], 0.25)


def street_night(ctx, t, speed=0.0):
    _setk(1150)
    """City street at night (for driving / walking). speed > 0 scrolls the buildings past (camera follows a car)."""
    vgrad(ctx, 0, 0, W, 1000, [(0, '#03045e'), (1, '#1b263b')])
    m = ppm(KW); off = (t * speed * m) % (12 * m)
    rr = random.Random(5)
    for k in range(-2, 8):
        bw = 6 * m; bx = k * bw - off * 0.5; bh = rr.uniform(9, 16) * m
        rect(ctx, bx, KW - bh, bw - 4, bh, '#0d1b2a')
        for wy in range(int(KW - bh + 10), int(KW - 30), int(1.2 * m) or 10):
            for wxp in range(int(bx + 0.5 * m), int(bx + bw - 0.5 * m), int(1.1 * m) or 10):
                if rr.random() < 0.4:
                    rect(ctx, wxp, wy, 0.5 * m, 0.6 * m, '#ffd166', 0.7)
    for k in range(-1, 6):                                       # street lamps every 12 m
        lx = k * 12 * m * 0.5 - off * 0.5 + 3 * m
        rect(ctx, lx, KW - 5 * m, 0.12 * m, 5 * m, '#495057'); fill_ellipse(ctx, lx + 0.4 * m, KW - 5 * m, 0.25 * m, 0.1 * m, '#fff3b0')
        poly(ctx, [(lx + 0.3 * m, KW - 5 * m), (lx - 1.0 * m, KW), (lx + 1.6 * m, KW)], '#fff3b0', 0.07)
    rect(ctx, 0, KW, W, 0.5 * m, '#6c757d')                          # sidewalk
    rect(ctx, 0, KW + 0.5 * m, W, H - KW, '#212529')                   # road
    ry = 1500
    for k in range(-2, 12):
        dx = (k * 3 * ppm(ry) - t * speed * ppm(ry) * 2) % (W + 6 * ppm(ry)) - 3 * ppm(ry)
        rect(ctx, dx, ry, 1.5 * ppm(ry), 0.12 * ppm(ry), '#ffd166')
    puddle_fx(ctx, t, NOW['tg'], 1300, 1800) if WX['w'] in ('rain', 'storm') else None


def neon_sign(ctx, s, x, y, size, c='#f72585', t=0.0, frame=True, family='Bebas Neue'):
    if frame:
        set_font(ctx, size, True, family); w_ = ctx.text_extents(s).x_advance
        fill_rrect(ctx, x - w_ / 2 - size * 0.4, y - size * 0.75, w_ + size * 0.8, size * 1.5, size * 0.3, '#0b0b12', 0.85)
    color_logo(ctx, s, x, y, size, 'neon', family=family, glow=c, t=t)
```
