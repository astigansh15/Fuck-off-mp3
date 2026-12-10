# Latest Graphics Reference — "Sorry, Ms. Jackson" render (Dec 10, 2026)

This is the **current** gangstashorts skit look. It is the one used to render *Sorry, Ms. Jackson* Parts 1–3, and every new skit should copy it. It is built on the Motor City Cypher (8 Mile) engine, with new sets, a bigger cast and drama-skit overlays. All the pictures below come from the finished Ms. Jackson videos or were drawn with the same settings.

![All seven sets](msjackson_graphics/contact_sheet.jpg)

| Rainy porch (P1) | Studio night (P1) | Release party (P2) | Radio living room (P2) |
|---|---|---|---|
| ![](msjackson_graphics/porch_rain.jpg) | ![](msjackson_graphics/studio_night.jpg) | ![](msjackson_graphics/release_party.jpg) | ![](msjackson_graphics/radio_room.jpg) |

| Chart studio (P3) | Sunny porch (P3) | Award stage (P3) |
|---|---|---|
| ![](msjackson_graphics/chart_studio.jpg) | ![](msjackson_graphics/porch_day.jpg) | ![](msjackson_graphics/award_stage.jpg) |

---

## 1. What makes the look

- **Frame:** a black outer border with the rainbow "gangstashorts" text running around it, gold star corners and a thin gold inner line. The footer strip reads `PART n/3 • DRAMA SKIT • inspired by a true story • dramatized cartoon re-telling`.
- **Characters:** the 2.5D chibi style: big round heads, big eyes, short legs and soft shading. `scenes_wuskit.py` sets `STYLE_25D = True`, and `render.py` then applies `E.STYLE.update(head=2.45, eye=1.28, blush=0.2, legs=0.62, norm=0.93, shade=True, face='ref')`. **Never draw characters without these settings, or the old graphics come back.**
- **Name tags:** a white tag with a red top bar on every character's chest, showing the stage name.
- **Scene title pill:** a gold-outlined black pill at the top (`ATLANTA, 1999`, `THAT NIGHT`, `RELEASE PARTY`, `THE PORCH`, `FEB 2002`, `THE SPEECH`…). It names the time or place for each group of lines.
- **Speech bubbles:** white bubbles with karaoke words. The spoken word turns purple, already-spoken words are dark and upcoming words are grey. Each bubble points at the speaker, and only the speaker's mouth moves.
- **Overlays:**
  - `LABELS`: a dark info card with a title and subtitle (the story title on line 0, then facts like `STANKONIA / released Oct 31, 2000`, `#1 ON THE HOT 100`, `TRUE STORY`).
  - `SLANG`: a red city tag plus a cream card (`BROOKLYN SLANG — BABY = Dirty's word for everybody`).
  - `OPEN_LOOP`: a yellow `?` banner (`THAT NIGHT...`, `WILL SHE HEAR IT?!`, `ONE YEAR LATER...`).
  - `FLASH-FORWARD` tag on the hook.
  - **Outro:** a `COMMENT [WORD]` call-to-action, an arrow banner (`TO BE CONTINUED...` / `THE END`) and `on gangstashorts`.
- **Set style:** every set is a full, busy, animated place. Rain, moving clouds, chimney smoke, blinking console LEDs, neon signs, confetti, moving lights, balloons, birds and an animated radio with music notes.
- **Hook:** two characters face each other on the hook set, with the story title card and a one-line question.

## 2. Sets (all original; source in sections 6–8)

| Set function | Where it is used | What's in it |
|---|---|---|
| `porch_rain` | P1 hook + porch scenes | Atlanta suburb, rainy night 1999: moon, drifting clouds, neighbour houses, a brick house with a lit porch and open door, chimney smoke, warm windows with red curtains, a picket fence, a mailbox, street lamps, a wet lawn and walkway with puddles and mud footprints |
| `studio_night` | P1 + P2 "3 A.M." | Purple foam walls, a vocal booth (mic and pop filter), an `ON AIR` neon, a rainy window, an `ATLANTA • YEAR` neon (`STUDIO_NEON`), gold plaques, rack gear with blinking LEDs, a big mixing console with meters, monitors, a couch |
| `release_party` | P2 | The club set plus a neon `RELEASE PARTY / OCT 31 • 2000`, balloons, jack-o'-lanterns, a bar, a DJ booth, walking extras, light beams, confetti |
| `radio_room` | P2 hook + "NEXT MORNING" | A sunny living room: window, curtains, picture frames, a clock, a sideboard, an **animated radio with sound waves and notes**, a couch, a lamp, a plant, a rug, a mug, a newspaper |
| `chart_studio` | P3 "FEB 2001" | `studio_night` plus a `THIS WEEK` #1 chart board |
| `porch_day` | P3 porch scenes | A sunny version of the brick house: blue sky, sun, flowers, a porch swing, birds, a green lawn |
| `award_stage` | P3 "FEB 2002" | Red curtains, a pixel LED wall, a `MUSIC AWARDS 2002` header, light beams, a generic trophy (no real award logos), confetti |
| `rink4` / `five_b` / `porch2` / `porch3` / `porch3w` | layouts | Positions (x, feet_y, height) for 2–5 characters |

## 3. Colour palette

| Use | Colours |
|---|---|
| Night sky | `#0b132b` → `#1c2541` → `#3a506b` |
| Studio walls | `#1a1033` → `#2d1b4e`, foam `#3c2a5e` / `#33244f` |
| Brick house | `#8c3b2b`, mortar `#5e2a20`, roof `#2b2d42` |
| Warm light | `#ffd166`, `#ffe8a3`, `#fff3b0` |
| Neon | pink `#ff006e`, cyan `#4cc9f0` |
| Curtains | `#9d0208` |
| Award stage | reds `#9d0208` / `#d00000`, gold `#ffd60a` |
| UI gold | `#ffd60a`; spoken word in purple |

**Next skits** (rule VIVID COLORS + CHARACTER CONTRAST, Dec 10): push these colours to be more saturated and give characters a rim light or outline, so they pop off the set.

## 4. Characters

![Cast row 1](msjackson_graphics/cast_row1.png)
![Cast row 2](msjackson_graphics/cast_row2.png)

| Key | Tag | Called | Role | Look |
|---|---|---|---|---|
| `ANDRE` | ANDRE 3000 | Dre / Three Stacks | lead: writes the apology song | platinum long wig `#f3e5ab`, shades, white shirt + cream wool jacket, **teal plaid pants** `#2a9d8f`, white shoes, slim (0.86) |
| `BIGBOI` | BIG BOI | Big | partner, pushes him to release it | cornrows, goatee, red `ATL` jersey `#c1121f`, black pants, gold chain |
| `ERYKAH` | ERYKAH BADU | E | his ex, mother of his son (never shown) | gold headwrap `#e9c46a`, bun, gold earrings, brown dress `#6b4226`, gold chain |
| `MSJACKSON` | MISS JACKSON | Ma'am | Erykah's mother | short grey hair, glasses, older (age=1), **purple wool jacket** `#7b2cbf` over a white collared shirt, grey pants |
| `EM` | EMINEM | Slim | friend in the studio | bleached buzz, white tee, denim, silver chain |
| `ANDING` | OG ANDING | OG | channel character | red NYC cap, glasses, **green satin jacket** `#2d6a4f` + white `07` jersey (Ms. Jackson outfit), denim, leather boots |
| `ODB` | OL' DIRTY | Dirty | Wu crew | long braids, charcoal tee, gold chain |
| `METH` | METHOD MAN | Meth | Wu crew | cornrows, grey hoodie, gold chain |
| `RAE` | RAEKWON | Rae | Wu crew | beard, navy satin jacket, gold chain |
| `KRAYZIE` | KRAYZIE BONE | Krayzie | Bone Thugs, 3 A.M. session | long braids, goatee, **red flannel** `#6a040f` buttoned up |
| `LAYZIE` | LAYZIE BONE | Layzie | Bone Thugs | long braids, **navy flannel** `#1d3557` |
| `KANYE` | KANYE | Ye | release party | short hair, stubble, **pink polo with bear graphic** `#f4a6c1`, denim |
| `WAYNE` | LIL WAYNE | Weezy | release party | long dreads, **red bandana**, white tee, denim, red shoes, short (0.93) |

Height = `1 + (real inches − 70) × 0.014` (Andre 71 in → 1.014, Big Boi 67 → 0.958, Wayne 65 → 0.93). The real artists wear one famous-era look each, with no brand logos. Erykah and Ms. Jackson are defined in `spec_msjackson1.py`; everyone else comes from `iconic.py` / `iconic_top100.py`.

```python
# iconic.py
ICONIC['ANDRE'] = (Person('#5a3424', 'long', '#f3e5ab', build=0.92, heritage='black'),
                   _O(shirt='#ffffff', jacket='#f1faee', pants='#2a9d8f', shoes='#ffffff', tag='ANDRE 3000',
                      acc=('shades',), tex={'pants': 'plaid', 'jacket': 'wool'}))
ICONIC['BIGBOI'] = (Person('#4f2c1d', 'cornrows', '#0d0907', facial='goatee', build=1.05, heritage='black'),
                    _O(shirt='#c1121f', pants='#111111', shoes='#ffffff', jersey='ATL', chain='gold', tag='BIG BOI'))
ICONIC['KRAYZIE'] = (Person('#5a3424', 'braids_long', '#0d0907', facial='goatee', build=0.95, heritage='black'),
                     _O(shirt='#6a040f', pants='#1f1f1f', shoes='#ffffff', tag='KRAYZIE BONE', sleeves='long', collar=True,
                        tex={'shirt': 'flannel'}))
ICONIC['LAYZIE'] = (Person('#4f2c1d', 'braids_long', '#0d0907', build=0.95, heritage='black'),
                    _O(shirt='#1d3557', pants='#1f1f1f', shoes='#ffffff', tag='LAYZIE BONE', sleeves='long', collar=True,
                       tex={'shirt': 'flannel'}))
ICONIC['WAYNE'] = (Person('#6b3e26', 'braids_long', '#0d0907', build=0.75, heritage='black'),
                   _O(shirt='#ffffff', pants='#3d5a80', shoes='#c1121f', chain='gold', tag='LIL WAYNE',
                      hat=('bandana', '#c1121f'), tex={'pants': 'denim'}))
# iconic_top100.py
_A('KANYE', M2, 'short', K, 68, dict(shirt='#f4a6c1', pants='#3d5a80', shoes='#ffffff', tag='KANYE', collar=True,
   graphic='bear', tex={'pants': 'denim'}), facial='stubble', build=1.0)
```

The Wu, Eminem and the base OG Anding come from the Motor City Cypher cast (see `MOTOR_CITY_GRAPHICS.md` section 5).

## 5. How to make a new skit in this look

1. Make a spec `engine/spec_<name>.py` that starts with `exec(open(... 'spec_battle_common.py').read())` (or execs `spec_msjackson1.py` to reuse these sets), then calls `use_iconic(...)` for the cast.
2. Define the sets as functions `def my_set(ctx, t):`. Fill the whole frame, then add animated life and the vivid colours.
3. Set `LAY`, `GROUPS` (line ranges → layout, set, title pill), `LABELS`, `SLANG`, `OPEN_LOOP`, `ADDR`, `HOOK` and `OUTRO`.
4. **The CAST key must equal the Person variable name**, or the lip-sync breaks; `rule_check.py` enforces this. Valid expressions are happy, serious, cheer, shock, sad, worried, angry and smirk.
5. Make the skit dir: `spec.json` + voice wavs, padded with 0.4 s of trailing silence. Then run `python3 ../engine/skit_build.py spec.json`.
6. Check stills: `STILLS=a,b SKIT_DIR=.. SKIT_SPEC=.. FEAT_SCALE=1.0 ARTIST_MOVES=1 SCENES=scenes_wuskit LEGS=0.62 python3 render_cowvoice.py ../<dir>/plan.json`
7. Render from `/home/user/gangstashorts`: `bash engine/render_part.sh <dir> <spec.py> <preview.mp4>`. It runs rule_check first and takes about 5–6 minutes; aim for 56–60 s.
8. Make the thumbnail with `std_thumb.py`, then overlay it on the first 4 frames to get `_POST.mp4`.

## 6. Source: `engine/spec_msjackson1.py`

```python
# "SORRY, MS. JACKSON" - original 3-part drama skit, PART 1 "THE DOOR"  (SKIT_DIR=msj1)
# Inspired by the true story: Andre 3000 and Erykah Badu had a son (1997) and split; Andre wrote an apology song to
# her mother, released on Stankonia (Oct 2000), #1 Hot 100 (Feb 2001), Grammy 2002 (Best Rap Performance by a Duo or
# Group); Badu said her mom embraced it. Dialogue is original and dramatized; no lyrics. The son is mentioned, never shown.
# Part 2 plan: the record is made + the industry reacts (Bone Thugs, Kanye, Lil Wayne, Wu, Em). Part 3: radio, #1, Grammy,
# Ms. Jackson hears it and (reportedly) embraces it -> THE END.
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_battle_common.py')).read())
use_iconic('ANDRE', 'BIGBOI')
O_ANDING = O_(shirt='#ffffff', jacket='#2d6a4f', pants='#1b263b', shoes='#c68b59', hat=('cap_text', '#d00000', 'NYC', '#ffffff', 'Anton'),
              tag='OG ANDING', chain='gold', fit='baggy', jersey='07', tex={'pants': 'denim', 'jacket': 'satin'})
O_ANDING['footwear'] = 'boots_leather'
CAST['ANDING'] = (ANDING, O_ANDING)
ERYKAH = Person('#5a3424', 'bun', '#0d0907', female=True, earrings='#ffcc00', build=0.95, heritage='black')
O_ERYKAH = O_(shirt='#9c6644', dress='#6b4226', pants='#6b4226', shoes='#3d2b1f', tag='ERYKAH BADU', chain='gold',
              hat=('headwrap', '#e9c46a'), sleeves='long')
MSJACKSON = Person('#6b3e26', 'gray_short', '#bdbdbd', female=True, glasses=True, build=1.08, age=1, heritage='black')
O_MSJ = O_(shirt='#f1faee', jacket='#7b2cbf', pants='#495057', shoes='#111111', tag='MISS JACKSON', collar=True, sleeves='long',
           tex={'jacket': 'wool'})
for _n, _c in (('ERYKAH', (ERYKAH, O_ERYKAH)), ('MSJACKSON', (MSJACKSON, O_MSJ))):
    CAST[_n] = _c
    if _n not in ORDER:
        ORDER.append(_n)
for _n in ('ANDRE', 'BIGBOI', 'ODB', 'METH', 'EM', 'ANDING'):
    if _n not in ORDER:
        ORDER.append(_n)
NICK.update(ANDRE='Dre', BIGBOI='Big', MSJACKSON='Ma\'am', ERYKAH='E')


def _moon(ctx, t, x=860, y=250):
    for r, a in ((150, 0.05), (110, 0.08), (85, 0.12)):
        fill_ellipse(ctx, x, y, r, r, '#fff3b0', a)
    fill_ellipse(ctx, x, y, 62, 62, '#fefae0')
    for dx, dy, rr in ((-18, -10, 11), (14, 16, 8), (20, -22, 6)):
        fill_ellipse(ctx, x + dx, y + dy, rr, rr, '#e9e3c9')


def _lamp(ctx, x, y0=760, y1=1320):
    rect(ctx, x - 7, y0, 14, y1 - y0, '#343a40'); fill_rrect(ctx, x - 30, y0 - 18, 60, 22, 8, '#495057')
    fill_ellipse(ctx, x, y0 + 6, 18, 9, '#ffe8a3'); radial_glow(ctx, x, y0 + 30, 200, '#ffe8a3', 0.22)
    poly(ctx, [(x - 20, y0 + 8), (x + 20, y0 + 8), (x + 120, y1), (x - 120, y1)], '#ffe8a3', 0.06)


def porch_rain(ctx, t):
    """Atlanta suburb, rainy night 1999: moon behind clouds, neighbour houses, Erykah's mom's brick house with a lit
    porch + open door, picket fence, mailbox, street lamps, parked car, neighbours walking past, wet street + puddles."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#0b132b'), (0.7, '#1c2541'), (1, '#3a506b')])
    rnd = random.Random(5)
    for k in range(45):
        fill_ellipse(ctx, rnd.uniform(0, W), rnd.uniform(40, 520), 1.7, 1.7, '#ffffff', 0.25 + 0.25 * math.sin(t * 2 + k))
    _moon(ctx, t)
    for k in range(5):                                                      # drifting rain clouds
        cx = ((k * 260 + t * 18) % (W + 400)) - 200
        fill_ellipse(ctx, cx, 300 + (k % 2) * 70, 190, 50, '#3a506b', 0.75)
    for hx, hc in ((-120, '#495057'), (1000, '#6c757d')):                   # neighbour houses
        rect(ctx, hx, 720, 300, 560, hc); poly(ctx, [(hx - 30, 730), (hx + 150, 590), (hx + 330, 730)], '#212529')
        fill_rrect(ctx, hx + 90, 840, 110, 130, 6, '#ffd166', 0.85)
    for k in range(6):                                                      # big dark trees
        fill_ellipse(ctx, 40 + k * 200, 700 + (k % 2) * 40, 150, 210, ('#0f2a1d', '#13321f')[k % 2], 0.95)
    rect(ctx, 180, 560, 720, 740, '#8c3b2b')                                # brick front
    for r in range(570, 1300, 30):
        line(ctx, 180, r, 900, r, 2, '#5e2a20', 0.55)
        for c in range(180 + (r // 30 % 2) * 30, 900, 60):
            line(ctx, c, r, c, r + 30, 1.5, '#5e2a20', 0.35)
    poly(ctx, [(140, 580), (540, 360), (940, 580)], '#2b2d42'); line(ctx, 140, 580, 940, 580, 10, '#1d1e30')
    rect(ctx, 730, 400, 60, 120, '#5e2a20')                                 # chimney + smoke
    for k in range(4):
        u = (t * 0.25 + k / 4) % 1
        fill_ellipse(ctx, 760 + u * 40, 380 - u * 160, 20 + u * 30, 14 + u * 20, '#adb5bd', 0.3 * (1 - u))
    for wx0 in (230, 720):                                                  # warm windows, curtains, a plant
        fill_rrect(ctx, wx0, 700, 130, 180, 6, '#ffd166'); radial_glow(ctx, wx0 + 65, 790, 150, '#ffd166', 0.2)
        line(ctx, wx0 + 65, 700, wx0 + 65, 880, 6, '#fefae0'); line(ctx, wx0, 790, wx0 + 130, 790, 6, '#fefae0')
        fill_rrect(ctx, wx0 - 10, 690, 40, 200, 8, '#9d0208', 0.9); fill_rrect(ctx, wx0 + 100, 690, 40, 200, 8, '#9d0208', 0.9)
        fill_rrect(ctx, wx0 - 15, 885, 160, 22, 4, '#6b4226')
    rect(ctx, 380, 860, 320, 18, '#fefae0')                                 # porch roof + posts
    rect(ctx, 395, 878, 14, 340, '#fefae0'); rect(ctx, 671, 878, 14, 340, '#fefae0')
    fill_rrect(ctx, 470, 900, 140, 320, 6, '#3d2b1f'); fill_rrect(ctx, 483, 912, 114, 308, 4, '#ffe8a3')   # open door
    radial_glow(ctx, 540, 1060, 280, '#ffe8a3', 0.25)
    fill_ellipse(ctx, 640, 930, 14, 14, '#fff3b0'); radial_glow(ctx, 640, 930, 130, '#fff3b0', 0.4)
    text(ctx, '1427', 540, 885, 22, '#3d2b1f')
    rect(ctx, 370, 1218, 340, 26, '#adb5bd'); rect(ctx, 340, 1244, 400, 30, '#8d99ae'); rect(ctx, 310, 1274, 460, 26, '#6c757d')
    for k in range(18):                                                     # picket fence
        fx = 20 + k * 60
        if 250 < fx < 830:
            continue
        poly(ctx, [(fx, 1250), (fx + 20, 1230), (fx + 40, 1250), (fx + 40, 1330), (fx, 1330)], '#e9ecef')
    rect(ctx, 0, 1270, 250, 12, '#e9ecef'); rect(ctx, 830, 1270, 250, 12, '#e9ecef')
    rect(ctx, 905, 1150, 12, 140, '#495057'); fill_rrect(ctx, 870, 1110, 82, 46, 12, '#1d3557')             # mailbox
    _lamp(ctx, 70); _lamp(ctx, 1010)
    rect(ctx, 0, 1300, W, H - 1300, '#22223b')                              # wet lawn + walkway + street
    rect(ctx, 0, 1300, W, 70, '#1b4332', 0.8)
    poly(ctx, [(400, 1300), (680, 1300), (820, 1920), (260, 1920)], '#6c757d')
    for k in range(9):
        fill_ellipse(ctx, 150 + (k * 137) % 780, 1440 + (k * 89) % 420, 75, 13, '#ffe8a3' if k % 3 == 0 else '#8d99ae', 0.32)
    for k in range(5):                                                      # mud footprints up the walkway
        fill_ellipse(ctx, 520 + (k % 2) * 40, 1820 - k * 110, 14, 22, '#3d2b1f', 0.5)


def studio_night(ctx, t):
    """Atlanta studio, 1999, late night: foam walls, vocal booth with mic + pop filter, big mixing console with
    blinking meters, monitors, rack gear, gold plaques, neon, lava lamp, couch, rainy window, coffee + paper on the floor."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#1a1033'), (1, '#2d1b4e')])
    for c in range(14):                                                     # acoustic foam
        for r in range(9):
            fill_rrect(ctx, 10 + c * 78, 120 + r * 78, 70, 70, 6, '#3c2a5e' if (c + r) % 2 else '#33244f')
    fill_rrect(ctx, 60, 300, 380, 460, 12, '#0b0c10'); fill_rrect(ctx, 72, 312, 356, 436, 8, '#3a86ff', 0.12)   # booth glass
    rect(ctx, 245, 470, 8, 260, '#adb5bd'); fill_ellipse(ctx, 249, 460, 22, 34, '#212529')                     # mic + pop filter
    fill_ellipse(ctx, 300, 470, 34, 34, '#000000', 0.55); ctx.set_line_width(4); col(ctx, '#adb5bd'); ctx.arc(300, 470, 34, 0, 2 * PI); ctx.stroke()
    neon_sign(ctx, 'ON AIR', 250, 260, 40, '#ff006e', t)
    fill_rrect(ctx, 620, 300, 300, 300, 10, '#111'); fill_rrect(ctx, 632, 312, 276, 276, 8, '#0b132b')        # rainy window
    for k in range(26):
        x0 = 640 + (k * 37) % 260; y0 = 320 + ((k * 61 + t * 520) % 250)
        line(ctx, x0, y0, x0 - 6, y0 + 22, 2, '#a8dadc', 0.6)
    fill_ellipse(ctx, 830, 380, 30, 30, '#fefae0', 0.8)
    line(ctx, 770, 300, 770, 600, 8, '#111'); line(ctx, 620, 450, 920, 450, 8, '#111')
    neon_sign(ctx, globals().get('STUDIO_NEON', 'ATLANTA • 1999'), 770, 680, 44, '#4cc9f0', t)
    for k, (px, py) in enumerate(((960, 300), (960, 470))):               # gold plaques
        fill_rrect(ctx, px, py, 100, 140, 8, '#3d2b1f'); fill_ellipse(ctx, px + 50, py + 60, 38, 38, '#ffd60a')
        fill_ellipse(ctx, px + 50, py + 60, 10, 10, '#3d2b1f')
    for k in range(3):                                                      # rack gear with blinking LEDs
        fill_rrect(ctx, 470, 330 + k * 70, 120, 56, 6, '#212529')
        for j in range(5):
            on = (int(t * 4) + j + k) % 3 == 0
            fill_ellipse(ctx, 490 + j * 20, 358 + k * 70, 5, 5, '#06d6a0' if on else '#264653')
    rect(ctx, 0, 1000, W, 300, '#24183d')                                   # back wall bottom
    fill_rrect(ctx, 820, 900, 240, 140, 30, '#6a040f'); fill_rrect(ctx, 800, 860, 280, 70, 30, '#9d0208')      # couch
    rect(ctx, 60, 860, 20, 160, '#495057'); fill_rrect(ctx, 46, 780, 48, 90, 22, '#ff9e00')                    # lava lamp
    for k in range(3):
        fill_ellipse(ctx, 70, 800 + ((t * 20 + k * 30) % 60), 9, 12, '#ffd60a', 0.9)
    radial_glow(ctx, 70, 820, 120, '#ff9e00', 0.25)
    fill_rrect(ctx, 150, 1040, 780, 150, 18, '#2b2d42'); rect(ctx, 150, 1040, 780, 14, '#8d99ae')               # mixing console
    for c in range(24):
        for r in range(3):
            fill_ellipse(ctx, 185 + c * 31, 1075 + r * 26, 6, 6, ('#ffd60a', '#e63946', '#4cc9f0')[r])
    for c in range(24):                                                     # bouncing meters
        hgt = 20 + 18 * abs(math.sin(t * 6 + c * 0.7))
        rect(ctx, 180 + c * 31, 1180 - hgt, 10, hgt, '#06d6a0' if hgt < 32 else '#ffd60a')
    for mx in (210, 870):                                                   # monitors
        fill_rrect(ctx, mx - 45, 930, 90, 120, 10, '#111'); fill_ellipse(ctx, mx, 1010, 28, 28, '#343a40'); fill_ellipse(ctx, mx, 960, 12, 12, '#343a40')
    rect(ctx, 0, 1300, W, H - 1300, '#2b1d14')                              # wood floor
    for r in range(1300, H, 46):
        line(ctx, 0, r, W, r, 2, '#1a120c', 0.6)
    fill_ellipse(ctx, 220, 1520, 46, 12, '#6f4518', 0.55); fill_ellipse(ctx, 840, 1760, 60, 14, '#6f4518', 0.45)   # coffee spills
    for k in range(5):                                                      # crumpled lyric drafts on the floor
        fill_ellipse(ctx, 150 + k * 190, 1820 - (k % 2) * 60, 20, 16, '#fefae0')


BG.update(porch_rain=porch_rain, studio_night=studio_night)
SET_WEATHER.update(porch_rain='rain', studio_night=None)
SET_SFX.update(porch_rain=None, studio_night='vinyl')
LAY['porch3'] = [(300, 1665, 430), (610, 1600, 405), (850, 1585, 390)]
LABELS = {0: ('SORRY, MS. JACKSON', 'PART 1 • DRAMA SKIT')}
SLANG = {6: ('BABY', "= Dirty's word for everybody", 'BROOKLYN'), 7: ('THREE STACKS', '= André 3000', 'ATLANTA'),
         9: ('WORD IS BOND', '= I promise', 'STATEN IS.')}
VISION = {}
VSPAN = {}
OPEN_LOOP = {3: ('THAT NIGHT...', 860), 10: ('MEANWHILE...', 860), 11: ('WILL SHE HEAR IT?!', 1040)}
LAY['porch2'] = [(380, 1610, 420), (720, 1600, 405)]
GROUPS = [
    dict(lines=[0, 1, 2, 3], cast=['ANDRE', 'MSJACKSON', 'ERYKAH'], lay='porch3', bg='porch_rain', weather='rain', wardrobe='none',
         hand=(), no_gesture=True, ex='serious', title='ATLANTA, 1999'),
    dict(lines=[4, 5, 6, 7], cast=['METH', 'ANDRE', 'BIGBOI', 'ODB'], lay='rink4', bg='studio_night', wardrobe='none',
         hand=(), no_gesture=True, ex='serious', title='THAT NIGHT'),
    dict(lines=[8, 9, 10], cast=['EM', 'ANDRE', 'BIGBOI', 'ODB', 'ANDING'], lay='five_b', bg='studio_night', wardrobe='none',
         hand=(), no_gesture=True, ex='serious', title='THE IDEA'),
    dict(lines=[11], cast=['MSJACKSON', 'ERYKAH'], lay='porch2', bg='porch_rain', weather='storm', wardrobe='none',
         hand=(), no_gesture=True, ex='serious', title='MEANWHILE...'),
]
ACT_OVR = {}
LISTEN, ADDR = auto_social(GROUPS, {0: 'serious', 1: 'worried', 2: 'sad', 3: 'sad', 5: 'serious', 6: 'shock',
                                    7: 'happy', 9: 'happy', 10: 'shock', 11: 'worried'})
LISTEN[1]['ANDRE'] = 'sad'; LISTEN[3]['ANDRE'] = 'sad'
ADDR.update({9: 'viewer'})
HOOK = dict(bg='porch_rain', people=[('ANDRE', 330, 1660, 440, 'r', 'sad'), ('MSJACKSON', 760, 1610, 420, 'l', 'angry')],
            vision=None, vx=600, promise=('ONE DOOR. ONE MAMA.', 'HOW DO YOU SAY SORRY?'), rewind='ATLANTA, 1999...',
            title='SORRY, MS. JACKSON')
OUTRO = dict(cta='SORRY', cta_sub='for PART 2', banner='TO BE CONTINUED...', title='PART 2 NEXT')
```

## 7. Source: `engine/spec_msjackson2.py`

```python
# "SORRY, MS. JACKSON" - original 3-part drama skit, PART 2 "THE RECORD"  (SKIT_DIR=msj2)
# The song gets finished (3 a.m., Atlanta 2000), the release party (Stankonia, Oct 31 2000) where other artists react,
# then the next morning Miss Jackson hears it on the radio -> cliffhanger. Dialogue original + dramatized, no lyrics.
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_msjackson1.py')).read())
use_iconic('KRAYZIE', 'LAYZIE', 'KANYE', 'WAYNE', 'RAE')
for _n in ('KRAYZIE', 'LAYZIE', 'KANYE', 'WAYNE', 'RAE'):
    if _n not in ORDER:
        ORDER.append(_n)
STUDIO_NEON = 'ATLANTA • 2000'


def release_party(ctx, t):
    """Album release party, Halloween night 2000: club lights, neon, orange/black balloons, DJ booth, bar, guests."""
    club_set(ctx, t)
    neon_sign(ctx, 'RELEASE PARTY', 540, 430, 78, '#ff9e00', t)
    neon_sign(ctx, 'OCT 31 • 2000', 540, 525, 54, '#4cc9f0', t)
    for k in range(9):                                                      # orange + black balloons bobbing
        bx = 70 + k * 118; by = 250 + (k % 3) * 40 + 10 * math.sin(t * 1.6 + k)
        line(ctx, bx, by + 40, bx + 6, by + 150, 2, '#adb5bd', 0.7)
        fill_ellipse(ctx, bx, by, 34, 42, ('#ff7b00', '#111111', '#ffb703')[k % 3])
        fill_ellipse(ctx, bx - 10, by - 14, 7, 10, '#ffffff', 0.35)
    for k in range(4):                                                      # jack-o'-lanterns on the bar
        jx = 120 + k * 70
        fill_ellipse(ctx, jx, 1005, 28, 24, '#f77f00'); rect(ctx, jx - 3, 978, 6, 10, '#2d6a4f')
        poly(ctx, [(jx - 14, 1000), (jx - 6, 990), (jx + 2, 1000)], '#ffd60a', 0.9 + 0.1 * math.sin(t * 7 + k))
    fill_rrect(ctx, 60, 1030, 340, 160, 12, '#3d2b1f'); rect(ctx, 60, 1030, 340, 14, '#b08968')     # bar
    for k in range(6):
        fill_rrect(ctx, 90 + k * 50, 1060, 22, 50, 5, ('#2a9d8f', '#e9c46a', '#e76f51')[k % 3], 0.85)
    fill_rrect(ctx, 650, 1050, 380, 140, 14, '#212529'); rect(ctx, 650, 1050, 380, 14, '#ff7b00')  # DJ booth
    for tx in (730, 930):
        fill_ellipse(ctx, tx, 1075, 62, 16, '#111'); fill_ellipse(ctx, tx, 1075, 18, 6, '#ff7b00')
    for k in range(3):                                                      # guests walking behind (no dancing)
        P, O, d, ph, spd = _EXTRAS[k]
        span = W + 300
        x = ((ph * span + d * t * 120) % span) - 150
        draw_person(ctx, P, O, x, 1190, 210, 'r' if d > 0 else 'l', t, 'walk', 'happy', phase=ph * 3)
    for k in range(7):                                                      # sweeping light beams
        a = math.sin(t * 0.9 + k) * 0.5
        poly(ctx, [(540, 120), (540 + 900 * math.sin(a - 0.05), 1300), (540 + 900 * math.sin(a + 0.05), 1300)],
             ('#ff7b00', '#4cc9f0', '#f72585')[k % 3], 0.06)
    rnd = random.Random(9)
    for k in range(60):                                                     # confetti on the floor
        fill_ellipse(ctx, rnd.uniform(0, W), rnd.uniform(1320, H), 5, 3, ('#ff7b00', '#ffd60a', '#4cc9f0', '#f72585')[k % 4], 0.7)


def radio_room(ctx, t):
    """Miss Jackson's living room, the next morning: sun through curtains, striped wallpaper, family frames, wall clock,
    sideboard with a big radio playing (sound waves + notes), couch, coffee table with mug, plant, rug, wood floor."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#f6e7cb'), (1, '#e9d8a6')])
    for c in range(0, W, 54):                                               # striped wallpaper
        rect(ctx, c, 0, 22, 1300, '#e3c88f', 0.45)
    rect(ctx, 0, 1150, W, 150, '#8c5a3c'); rect(ctx, 0, 1150, W, 12, '#5e3b28')                     # wainscot
    fill_rrect(ctx, 600, 230, 380, 420, 10, '#6f4518'); fill_rrect(ctx, 616, 246, 348, 388, 6, '#bde0fe')   # window
    vgrad(ctx, 616, 246, 348, 388, [(0, '#a2d2ff'), (1, '#fefae0')])
    fill_ellipse(ctx, 880, 330, 46, 46, '#ffd60a'); radial_glow(ctx, 880, 330, 160, '#ffd60a', 0.35)
    fill_ellipse(ctx, 700, 560, 90, 40, '#52b788'); fill_ellipse(ctx, 820, 580, 110, 46, '#40916c')    # trees outside
    line(ctx, 790, 246, 790, 634, 8, '#6f4518'); line(ctx, 616, 440, 964, 440, 8, '#6f4518')
    sway = 8 * math.sin(t * 0.8)
    poly(ctx, [(570, 210), (650 + sway, 210), (610 + sway, 690), (570, 690)], '#c1121f')                # curtains
    poly(ctx, [(1010, 210), (930 - sway, 210), (970 - sway, 690), (1010, 690)], '#c1121f')
    rect(ctx, 556, 198, 470, 14, '#3d2b1f')
    poly(ctx, [(616, 634), (964, 634), (1060, 1300), (520, 1300)], '#fff3b0', 0.18)                   # sunbeam
    for k, (fx, fy, fw, fh) in enumerate(((90, 260, 130, 160), (250, 300, 110, 130), (120, 470, 170, 120), (330, 480, 100, 120))):
        fill_rrect(ctx, fx, fy, fw, fh, 6, '#b08968'); fill_rrect(ctx, fx + 10, fy + 10, fw - 20, fh - 20, 4,
                                                                   ('#ffd6a5', '#caffbf', '#9bf6ff', '#ffc6ff')[k])
        fill_ellipse(ctx, fx + fw / 2, fy + fh / 2 - 8, 18, 22, '#6b3e26', 0.55)                     # silhouettes
    fill_ellipse(ctx, 470, 300, 60, 60, '#3d2b1f'); fill_ellipse(ctx, 470, 300, 52, 52, '#fefae0')     # wall clock 8:00
    line(ctx, 470, 300, 470, 262, 5, '#111'); line(ctx, 470, 300, 445, 315, 6, '#111')
    fill_rrect(ctx, 50, 930, 420, 230, 12, '#6f4518'); rect(ctx, 50, 930, 420, 16, '#9c6644')         # sideboard
    for k in range(3):
        fill_rrect(ctx, 70 + k * 135, 970, 120, 170, 6, '#5e3b28'); fill_ellipse(ctx, 130 + k * 135, 1055, 7, 7, '#e9c46a')
    fill_rrect(ctx, 90, 770, 340, 160, 22, '#343a40'); fill_rrect(ctx, 104, 784, 312, 132, 16, '#495057')  # big radio
    pulse = 1 + 0.12 * abs(math.sin(t * 7))
    for sx in (165, 355):
        fill_ellipse(ctx, sx, 850, 52 * pulse, 52 * pulse, '#212529'); fill_ellipse(ctx, sx, 850, 18, 18, '#6c757d')
    fill_rrect(ctx, 220, 800, 80, 34, 6, '#ffd166'); line(ctx, 236 + 48 * (0.5 + 0.5 * math.sin(t * 0.3)), 802, 236 + 48 * (0.5 + 0.5 * math.sin(t * 0.3)), 832, 3, '#e63946')
    line(ctx, 400, 772, 470, 640, 4, '#adb5bd')                                                       # antenna
    for k in range(3):                                                      # sound waves
        r = 60 + ((t * 90 + k * 50) % 150)
        ctx.set_line_width(5); col(ctx, '#e63946'); ctx.arc(260, 850, r + 130, -0.9, -0.3); ctx.stroke()
    for k in range(4):                                                      # floating notes
        ny = 740 - ((t * 60 + k * 70) % 260); nx = 470 + k * 40 + 14 * math.sin(t * 2 + k)
        fill_ellipse(ctx, nx, ny, 12, 9, '#7b2cbf', 0.85); rect(ctx, nx + 9, ny - 36, 4, 36, '#7b2cbf', 0.85)
    fill_rrect(ctx, 640, 960, 400, 200, 40, '#588157'); fill_rrect(ctx, 610, 900, 460, 100, 40, '#3a5a40')   # couch
    fill_rrect(ctx, 650, 935, 90, 70, 20, '#e9c46a'); fill_rrect(ctx, 930, 935, 90, 70, 20, '#e76f51')     # pillows
    rect(ctx, 980, 880, 14, 270, '#6c757d'); poly(ctx, [(940, 820), (1034, 820), (1012, 880), (962, 880)], '#ffe8a3')  # lamp
    fill_rrect(ctx, 0, 1000, 40, 160, 8, '#9c6644'); fill_ellipse(ctx, 20, 960, 60, 70, '#2d6a4f')    # plant
    rect(ctx, 0, 1300, W, H - 1300, '#7f5539')                              # wood floor
    for r in range(1300, H, 44):
        line(ctx, 0, r, W, r, 2, '#5e3b28', 0.6)
    fill_ellipse(ctx, 540, 1700, 470, 170, '#9d0208', 0.85); fill_ellipse(ctx, 540, 1700, 400, 130, '#e9c46a', 0.5)  # rug
    fill_rrect(ctx, 760, 1380, 260, 26, 8, '#6f4518'); rect(ctx, 780, 1406, 12, 70, '#5e3b28'); rect(ctx, 990, 1406, 12, 70, '#5e3b28')
    fill_rrect(ctx, 800, 1340, 40, 42, 6, '#fefae0'); fill_ellipse(ctx, 820, 1340, 18, 5, '#6f4518')  # coffee mug
    for k in range(3):
        fill_ellipse(ctx, 812 + k * 8, 1320 - ((t * 30 + k * 12) % 40), 4, 7, '#ffffff', 0.4)        # steam
    fill_rrect(ctx, 880, 1350, 110, 30, 4, '#f1faee'); text(ctx, 'NEWS', 935, 1372, 18, '#212529')   # newspaper


BG.update(release_party=release_party, radio_room=radio_room)
SET_WEATHER.update(release_party=None, radio_room=None)
SET_SFX.update(release_party='crowd', radio_room=None)
LABELS = {0: ('SORRY, MS. JACKSON', 'PART 2 • DRAMA SKIT'), 4: ('STANKONIA', 'released Oct 31, 2000')}
SLANG = {4: ('JOINT', '= song', 'CHICAGO'), 5: ('WEEZY', '= Lil Wayne', 'NEW ORLEANS'), 7: ('SHAOLIN', '= Staten Island', 'STATEN IS.'),
         10: ('WORD IS BOND', '= I promise', 'STATEN IS.')}
VISION = {}
VSPAN = {}
OPEN_LOOP = {3: ('OCT 31, 2000...', 860), 10: ('NEXT MORNING...', 860), 12: ('WHAT WILL SHE DO?!', 1040)}
GROUPS = [
    dict(lines=[0, 1, 2, 3], cast=['LAYZIE', 'BIGBOI', 'ANDRE', 'KRAYZIE'], lay='rink4', bg='studio_night', wardrobe='none',
         hand=(), no_gesture=True, ex='serious', title='3 A.M.'),
    dict(lines=[4, 5, 6, 7], cast=['KANYE', 'WAYNE', 'ANDRE', 'ODB', 'RAE'], lay='five_b', bg='release_party', wardrobe='none',
         hand=(), no_gesture=True, ex='happy', title='RELEASE PARTY'),
    dict(lines=[8, 9, 10], cast=['EM', 'ANDRE', 'BIGBOI', 'ANDING'], lay='rink4', bg='release_party', wardrobe='none',
         hand=(), no_gesture=True, ex='serious', title='THE HARD PART'),
    dict(lines=[11, 12], cast=['ERYKAH', 'MSJACKSON'], lay='porch2', bg='radio_room', wardrobe='none',
         hand=(), no_gesture=True, ex='serious', title='NEXT MORNING'),
]
ACT_OVR = {}
LISTEN, ADDR = auto_social(GROUPS, {0: 'happy', 1: 'worried', 2: 'serious', 3: 'serious', 4: 'cheer', 5: 'smirk', 6: 'cheer',
                                    7: 'happy', 8: 'serious', 9: 'serious', 10: 'happy', 11: 'shock', 12: 'shock'})
ADDR.update({10: 'viewer'})
HOOK = dict(bg='radio_room', people=[('ERYKAH', 360, 1640, 420, 'r', 'shock'), ('MSJACKSON', 740, 1620, 430, 'l', 'angry')],
            vision=None, vx=600, promise=('ONE SONG. ONE MAMA.', 'DID SHE HEAR IT?'), rewind='ATLANTA, 2000...',
            title='SORRY, MS. JACKSON')
OUTRO = dict(cta='SORRY', cta_sub='for PART 3', banner='TO BE CONTINUED...', title='PART 3 NEXT')
```

## 8. Source: `engine/spec_msjackson3.py`

```python
# "SORRY, MS. JACKSON" - original 3-part drama skit, PART 3 "THE ANSWER"  (SKIT_DIR=msj3)
# Feb 2001: the song hits #1 on the Hot 100. André goes back to the porch; Miss Jackson (as Badu has reportedly said
# her mom did) embraces the song. Feb 2002: the award for Best Rap Performance by a Duo or Group -> THE END.
# Dialogue is original + dramatized, no lyrics. Generic trophy, no real award logos.
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_msjackson1.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grammy_helpers.py')).read())
use_iconic('KANYE')
if 'KANYE' not in ORDER:
    ORDER.append('KANYE')
STUDIO_NEON = 'ATLANTA • 2001'


def chart_studio(ctx, t):
    """The same studio in the daytime, Feb 2001: a big chart board on the wall with the song climbing to #1."""
    studio_night(ctx, t)
    fill_rrect(ctx, 590, 250, 420, 360, 14, '#0b0c10'); fill_rrect(ctx, 602, 262, 396, 336, 10, '#1d3557')
    text(ctx, 'THIS WEEK', 800, 300, 34, '#ffd60a')
    for k in range(5):
        y = 350 + k * 52
        up = k == 0
        fill_rrect(ctx, 620, y - 22, 360, 44, 8, '#ffd60a' if up else '#264653', 0.95 if up else 0.7)
        text(ctx, f'#{k + 1}', 660, y + 8, 30, '#111' if up else '#fefae0')
        rect(ctx, 700, y - 6, 220 - k * 30, 12, '#111' if up else '#8d99ae', 0.8)
    for k in range(10):                                                     # sparkles round #1
        a = t * 2 + k * 0.63
        fill_ellipse(ctx, 800 + 210 * math.cos(a), 350 + 40 * math.sin(a), 5, 5, '#ffd60a', 0.6 + 0.4 * math.sin(t * 5 + k))


def porch_day(ctx, t):
    """Miss Jackson's house a year later, sunny afternoon: blue sky, flowers, porch swing, door open, birds."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#4cc9f0'), (0.7, '#a2d2ff'), (1, '#e0fbfc')])
    fill_ellipse(ctx, 880, 220, 70, 70, '#ffd60a'); radial_glow(ctx, 880, 220, 260, '#fff3b0', 0.45)
    for k in range(4):                                                      # drifting clouds
        cx = ((k * 300 + t * 14) % (W + 400)) - 200
        fill_ellipse(ctx, cx, 260 + (k % 2) * 80, 150, 44, '#ffffff', 0.9)
    for k in range(3):                                                      # birds
        bx = ((t * 70 + k * 220) % (W + 200)) - 100; by = 420 + k * 30 + 10 * math.sin(t * 3 + k)
        line(ctx, bx - 14, by - 6 * abs(math.sin(t * 8 + k)), bx, by, 3, '#212529'); line(ctx, bx, by, bx + 14, by - 6 * abs(math.sin(t * 8 + k)), 3, '#212529')
    for hx, hc in ((-120, '#ced4da'), (1000, '#e9ecef')):                   # neighbour houses
        rect(ctx, hx, 720, 300, 560, hc); poly(ctx, [(hx - 30, 730), (hx + 150, 590), (hx + 330, 730)], '#6c757d')
        fill_rrect(ctx, hx + 90, 840, 110, 130, 6, '#bde0fe')
    for k in range(6):
        fill_ellipse(ctx, 40 + k * 200, 700 + (k % 2) * 40, 150, 210, ('#2d6a4f', '#40916c')[k % 2], 0.95)
    rect(ctx, 180, 560, 720, 740, '#b5523b')                                # brick front (sunlit)
    for r in range(570, 1300, 30):
        line(ctx, 180, r, 900, r, 2, '#8c3b2b', 0.5)
        for c in range(180 + (r // 30 % 2) * 30, 900, 60):
            line(ctx, c, r, c, r + 30, 1.5, '#8c3b2b', 0.3)
    poly(ctx, [(140, 580), (540, 360), (940, 580)], '#495057'); line(ctx, 140, 580, 940, 580, 10, '#343a40')
    rect(ctx, 730, 400, 60, 120, '#8c3b2b')
    for wx0 in (230, 720):                                                  # windows + flower boxes
        fill_rrect(ctx, wx0, 700, 130, 180, 6, '#bde0fe')
        line(ctx, wx0 + 65, 700, wx0 + 65, 880, 6, '#fefae0'); line(ctx, wx0, 790, wx0 + 130, 790, 6, '#fefae0')
        fill_rrect(ctx, wx0 - 10, 690, 40, 200, 8, '#7b2cbf', 0.9); fill_rrect(ctx, wx0 + 100, 690, 40, 200, 8, '#7b2cbf', 0.9)
        fill_rrect(ctx, wx0 - 15, 885, 160, 26, 4, '#6b4226')
        for f in range(6):
            fill_ellipse(ctx, wx0 + f * 26, 882, 11, 11, ('#ff006e', '#ffbe0b', '#fb5607')[f % 3])
    rect(ctx, 380, 860, 320, 18, '#fefae0')
    rect(ctx, 395, 878, 14, 340, '#fefae0'); rect(ctx, 671, 878, 14, 340, '#fefae0')
    fill_rrect(ctx, 470, 900, 140, 320, 6, '#3d2b1f'); fill_rrect(ctx, 483, 912, 114, 308, 4, '#fefae0')
    text(ctx, '1427', 540, 885, 22, '#3d2b1f')
    sw = 6 * math.sin(t * 1.5)                                              # porch swing
    line(ctx, 420 + sw, 878, 420 + sw, 1000, 3, '#6c757d'); line(ctx, 460 + sw, 878, 460 + sw, 1000, 3, '#6c757d')
    fill_rrect(ctx, 410 + sw, 995, 60, 20, 4, '#9c6644')
    rect(ctx, 370, 1218, 340, 26, '#dee2e6'); rect(ctx, 340, 1244, 400, 30, '#ced4da'); rect(ctx, 310, 1274, 460, 26, '#adb5bd')
    for k in range(18):                                                     # picket fence
        fx = 20 + k * 60
        if 250 < fx < 830:
            continue
        poly(ctx, [(fx, 1250), (fx + 20, 1230), (fx + 40, 1250), (fx + 40, 1330), (fx, 1330)], '#ffffff')
    rect(ctx, 0, 1270, 250, 12, '#ffffff'); rect(ctx, 830, 1270, 250, 12, '#ffffff')
    rect(ctx, 905, 1150, 12, 140, '#495057'); fill_rrect(ctx, 870, 1110, 82, 46, 12, '#1d3557')
    rect(ctx, 0, 1300, W, H - 1300, '#52b788')                              # green lawn + walkway
    poly(ctx, [(400, 1300), (680, 1300), (820, 1920), (260, 1920)], '#ced4da')
    rnd = random.Random(4)
    for k in range(40):                                                     # lawn flowers
        x = rnd.uniform(0, W)
        if 240 < x < 840:
            continue
        fill_ellipse(ctx, x, rnd.uniform(1330, H), 7, 7, ('#ffbe0b', '#ff006e', '#ffffff')[k % 3])


def award_stage(ctx, t):
    """2002 music awards stage: red curtains, LED wall, gold rim, generic trophy on a pedestal, spotlights, confetti."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#370617'), (1, '#03071e')])
    for k in range(12):
        x = k * 92
        vgrad(ctx, x, 200, 92, 1100, [(0, '#9d0208'), (0.5, '#d00000'), (1, '#6a040f')])
        line(ctx, x, 200, x, 1300, 3, '#370617', 0.6)
    fill_rrect(ctx, 150, 300, 780, 420, 16, '#03045e')                      # LED wall
    for r in range(6):
        for c in range(11):
            on = (int(t * 6) + r + c) % 5 == 0
            rect(ctx, 170 + c * 68, 320 + r * 64, 62, 58, ('#ffd60a', '#4cc9f0', '#f72585')[(r + c) % 3] if on else '#0d1b2a', 0.85)
    rect(ctx, 0, 180, W, 70, '#d4a017'); text(ctx, 'MUSIC AWARDS  2002', 540, 216, 40, '#370617')
    for k in range(4):
        a = 0.12 + 0.06 * math.sin(t * 2 + k)
        x = 180 + k * 240 + 60 * math.sin(t * 0.8 + k)
        poly(ctx, [(x - 20, 250), (x + 20, 250), (x + 160, 1300), (x - 160, 1300)], '#fff3b0', a)
    rect(ctx, 0, 1180, W, 18, '#d4a017')                                    # stage rim
    rect(ctx, 880, 1000, 120, 180, '#6a040f'); rect(ctx, 870, 990, 140, 14, '#d4a017')
    trophy(ctx, 940, 985, 120, t)
    fill_rrect(ctx, 90, 960, 60, 220, 8, '#212529'); fill_ellipse(ctx, 120, 950, 16, 22, '#adb5bd')      # mic stand
    for k in range(36):                                                     # falling confetti
        q = (t * 0.35 + k / 36) % 1.0
        rect(ctx, (k * 137) % W, 200 + q * 1100, 12, 6, ('#ffd60a', '#f72585', '#4cc9f0', '#ffffff')[k % 4])
    rect(ctx, 0, 1300, W, H - 1300, '#3d0c11')
    for r in range(1300, H, 50):
        line(ctx, 0, r, W, r, 2, '#6a040f', 0.6)
    for k in range(12):                                                     # crowd glow at the front
        fill_ellipse(ctx, 45 + k * 92, H - 40, 46, 56, '#000000', 0.55)


LAY['porch3w'] = [(250, 1665, 430), (575, 1600, 405), (875, 1585, 390)]
BG.update(chart_studio=chart_studio, porch_day=porch_day, award_stage=award_stage)
SET_WEATHER.update(chart_studio=None, porch_day='clear', award_stage=None)
SET_SFX.update(chart_studio='vinyl', porch_day=None, award_stage='crowd')
LABELS = {0: ('SORRY, MS. JACKSON', 'PART 3 • DRAMA SKIT'), 1: ('#1 ON THE HOT 100', 'February 2001'),
          4: ('TRUE STORY', 'Badu has said her mom embraced the song'), 7: ('BEST RAP PERFORMANCE', 'by a Duo or Group • 2002')}
SLANG = {6: ('THREE STACKS', '= André 3000', 'ATLANTA'), 8: ('BABY', "= Dirty's word for everybody", 'BROOKLYN'),
         11: ('WORD IS BOND', '= I promise', 'STATEN IS.')}
VISION = {}
VSPAN = {}
OPEN_LOOP = {1: ('THAT AFTERNOON...', 860), 5: ('ONE YEAR LATER...', 860)}
GROUPS = [
    dict(lines=[0, 1], cast=['BIGBOI', 'ANDRE'], lay='porch2', bg='chart_studio', wardrobe='none',
         hand=(), no_gesture=True, ex='happy', title='FEB 2001'),
    dict(lines=[2, 3, 4, 5], cast=['ANDRE', 'MSJACKSON', 'ERYKAH'], lay='porch3w', bg='porch_day', weather='clear', wardrobe='none',
         hand=(), no_gesture=True, ex='serious', title='THE PORCH'),
    dict(lines=[6, 7, 8, 9], cast=['METH', 'EM', 'ANDRE', 'ODB', 'KANYE'], lay='five_b', bg='award_stage', wardrobe='none',
         hand=(), no_gesture=True, ex='happy', title='FEB 2002'),
    dict(lines=[10, 11], cast=['BIGBOI', 'ANDRE', 'ANDING'], lay='porch3', bg='award_stage', wardrobe='none',
         hand=(), no_gesture=True, ex='happy', title='THE SPEECH'),
]
ACT_OVR = {}
LISTEN, ADDR = auto_social(GROUPS, {0: 'cheer', 1: 'serious', 2: 'worried', 3: 'serious', 4: 'happy', 5: 'cheer', 6: 'cheer',
                                    7: 'happy', 8: 'cheer', 9: 'happy', 10: 'happy', 11: 'happy'})
LISTEN[2]['ANDRE'] = 'worried'
ADDR.update({11: 'viewer'})
HOOK = dict(bg='porch_day', people=[('ANDRE', 330, 1660, 440, 'r', 'worried'), ('MSJACKSON', 760, 1610, 420, 'l', 'serious')],
            vision=None, vx=600, promise=('SHE HEARD THE SONG.', 'WILL SHE FORGIVE HIM?'), rewind='ATLANTA, 2001...',
            title='SORRY, MS. JACKSON')
OUTRO = dict(cta='FORGIVEN', cta_sub='if you loved the series', banner='THE END', title='THE END')
```

