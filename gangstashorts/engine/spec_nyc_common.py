# NY STATE OF MIND - shared cast + backdrops for the 3-part sequel (exec'd by spec_nyc1/2/3.py)
# Snoop + Pac return the visit in New York -> Jay-Z & Beyonce -> Mobb Deep blocks them in Queensbridge ->
# OutKast, Missy, Bone Thugs, Cardi B and Puffy pile in -> twist: Beyonce set it all up for a cookout.
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_compton_common.py')).read())   # O_, slang_card (region tag), layouts
exec(open(os.path.join(_HERE, 'iconic.py')).read())                # iconic looks, real heights
use_iconic('SNOOP', 'TUPAC', 'BIGGIE', 'METH', 'FIFTY', 'JAY', 'BEY', 'PRODIGY', 'HAVOC', 'ANDRE', 'BIGBOI',
           'KRAYZIE', 'LAYZIE', 'PUFFY', 'CARDI', 'MISSY')


def _pavement(ctx, y0=1300, c='#9d9d9d'):
    rect(ctx, 0, y0, W, H - y0, c)
    for k in range(9):
        line(ctx, 0, y0 + k * 70, W, y0 + k * 70, 3, '#000', 0.25)
    for k in range(10):
        line(ctx, k * 130, y0, k * 130 - 160, H, 3, '#000', 0.2)


def _sign(ctx, x, y, w, txt, sub=None, bg='#2d6a4f'):
    rect(ctx, x + w / 2 - 6, y + 60, 12, 140, '#495057')
    fill_rrect(ctx, x, y, w, 64 if not sub else 84, 8, bg)
    ctx.set_line_width(4); col(ctx, '#ffffff'); rrect(ctx, x + 5, y + 5, w - 10, (54 if not sub else 74), 6); ctx.stroke()
    text(ctx, txt, x + w / 2, y + 30, 28, '#ffffff')
    if sub:
        text(ctx, sub, x + w / 2, y + 62, 18, '#ffd166')


def brooklyn(ctx, t):
    """Bed-Stuy: a row of walk-ups with a bodega, record shop and barber on Fulton St."""
    SS.block_row(ctx, t, sky_kind='day', signs=('FULTON ST', 'BEDFORD AVE'), seed=11,
                 stores=[('BODEGA', '#ffd23f', '#9b2226'), ('RECORDS', '#1d3557', '#ffd166'),
                         ('BARBER', '#fefae0', '#b5121b'), ('PIZZA', '#fefae0', '#9b2226')])


def marcy(ctx, t):
    """Marcy Houses, Brooklyn: brick towers, sunny afternoon."""
    SS.projects(ctx, t, sky_kind='day', night=False, seed=8)
    _pavement(ctx)
    _sign(ctx, 160, 1040, 300, 'MARCY HOUSES', 'BROOKLYN, NY', bg='#1d3557')


def qb(ctx, t):
    """Queensbridge Houses: the big brick projects, the bridge's steel in the sky, overcast."""
    SS.projects(ctx, t, sky_kind='overcast', night=False, seed=3)
    for k in range(7):                                     # Queensboro Bridge steel peeking over the roofs
        x = 640 + k * 70
        line(ctx, x, 330, x + 35, 430, 6, '#6c757d', 0.8); line(ctx, x + 70, 330, x + 35, 430, 6, '#6c757d', 0.8)
    rect(ctx, 600, 322, 520, 14, '#6c757d', 0.85); rect(ctx, 600, 430, 520, 12, '#6c757d', 0.85)
    _pavement(ctx, c='#8d8d8d')
    _sign(ctx, 150, 1040, 330, 'QUEENSBRIDGE', 'HOUSES  -  QUEENS, NY', bg='#6a040f')


def rooftop(ctx, t):
    """Night rooftop cookout: skyline, string lights, a grill smoking, a DJ table."""
    vgrad(ctx, 0, 0, W, 1250, [(0, '#0b132b'), (0.6, '#3a0ca3'), (1, '#f72585')])
    rnd = random.Random(4)
    for k in range(60):
        fill_ellipse(ctx, rnd.uniform(0, W), rnd.uniform(0, 600), 1.6, 1.6, '#ffffff', 0.6)
    x = 0
    while x < W:                                           # skyline silhouettes with lit windows
        w = rnd.uniform(90, 170); h = rnd.uniform(250, 620)
        rect(ctx, x, 1180 - h, w, h, '#14213d')
        for wy in range(int(1180 - h + 30), 1150, 46):
            for wx in range(int(x + 14), int(x + w - 20), 34):
                if rnd.random() < 0.45:
                    rect(ctx, wx, wy, 16, 22, '#ffd166', 0.85)
        x += w + 6
    rect(ctx, 0, 1180, W, 80, '#8d5b4c')                    # brick parapet
    for k in range(0, W, 60):
        line(ctx, k, 1180, k, 1260, 2, '#5c3a2e', 0.6)
    line(ctx, 0, 1220, W, 1220, 2, '#5c3a2e', 0.6)
    rect(ctx, 0, 1260, W, H - 1260, '#4a4e69')               # tar roof
    for k in range(8):
        line(ctx, 0, 1260 + k * 80, W, 1260 + k * 80, 2, '#000', 0.2)
    for row, y0 in enumerate((640, 760)):                   # string lights
        pts = [(i * W / 20, y0 + 90 * math.sin(math.pi * i / 20)) for i in range(21)]
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.set_line_width(2); col(ctx, '#222'); ctx.stroke()
        for i, (px, py) in enumerate(pts):
            on = 0.6 + 0.4 * math.sin(t * 4 + i + row)
            c = ['#ffd166', '#f72585', '#4cc9f0', '#06d6a0'][(i + row) % 4]
            fill_ellipse(ctx, px, py + 10, 22, 22, c, 0.25 * on); fill_ellipse(ctx, px, py + 10, 8, 10, c)
    fill_rrect(ctx, 60, 1230, 150, 70, 10, '#222'); rect(ctx, 80, 1300, 8, 90, '#222'); rect(ctx, 180, 1300, 8, 90, '#222')
    for k in range(4):                                     # grill smoke
        tt = (t * 0.4 + k / 4) % 1
        fill_ellipse(ctx, 135 + math.sin(tt * 6) * 20, 1220 - tt * 300, 30 + tt * 50, 24 + tt * 40, '#dee2e6', 0.4 * (1 - tt))
    fill_rrect(ctx, 840, 1200, 220, 90, 8, '#111'); fill_ellipse(ctx, 895, 1215, 38, 12, '#333'); fill_ellipse(ctx, 1005, 1215, 38, 12, '#333')
    text(ctx, 'DJ', 950, 1265, 24, '#f72585')


BG.update(brooklyn=brooklyn, marcy=marcy, qb=qb, rooftop=rooftop)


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


def flash_end(ctx, t, tg, li, pos):
    """Final group picture: camera flash on the last line."""
    t0 = LINES[-1]['start'] + 1.6
    if tg > t0:
        a = max(0.0, 1 - (tg - t0) * 2.5)
        rect(ctx, 0, 0, W, H, '#ffffff', 0.85 * a)
