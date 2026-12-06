# C.R.E.A.M. Parts 2-3: shared extra backdrops (exec'd after spec_cream1.py)
BOSS = Person('#3d2314', 'short', '#0d0907', facial='beard', build=1.3, heritage='black')
O_BOSS = O_(shirt='#111111', jacket='#5c3d2e', pants='#111111', shoes='#111111', chain='gold', fit='baggy',
            tex={'jacket': 'leather'})
CAST['BOSS'] = (BOSS, O_BOSS); ORDER.append('BOSS')


def ph_night(ctx, t):
    park_hill(ctx, t)
    rect(ctx, 0, 1300, W, H - 1300, '#3a3f45')
    for k in range(9):
        line(ctx, 0, 1300 + k * 70, W, 1300 + k * 70, 3, '#000', 0.3)
    for k in range(10):
        line(ctx, k * 130, 1300, k * 130 - 160, H, 3, '#000', 0.25)
    _bench(ctx, 300, 1250, 320); _bench(ctx, 820, 1250, 320)


def ph_apt(ctx, t):
    """Mom's Park Hill apartment (same furniture, new calendar)."""
    _apt(ctx, t)
    fill_rrect(ctx, 260, 640, 160, 190, 6, '#ffffff'); rect(ctx, 260, 640, 160, 44, RED)
    text(ctx, 'PARK HILL', 340, 662, 20, '#ffffff'); text(ctx, YEAR_APT, 340, 750, 48, '#111')


def basement(ctx, t):
    """RZA's basement: foam on the walls, turntables, a drum machine, one bare bulb."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#3d405b'), (1, '#2b2d42')])
    for r in range(9):
        for c in range(9):
            fill_rrect(ctx, 130 + c * 92, 420 + r * 92, 84, 84, 6, '#4a4e69')
            line(ctx, 140 + c * 92, 430 + r * 92, 204 + c * 92, 494 + r * 92, 3, '#22223b', 0.6)
    line(ctx, 540, 250, 540, 360, 4, '#111'); fill_ellipse(ctx, 540, 380, 24, 30, '#fff3b0')
    fill_ellipse(ctx, 540, 420, 330, 180, '#fff3b0', 0.10)
    fill_rrect(ctx, 600, 1060, 330, 40, 6, '#6c757d'); rect(ctx, 620, 1100, 14, 200, '#495057'); rect(ctx, 896, 1100, 14, 200, '#495057')
    for x in (680, 840):
        fill_ellipse(ctx, x, 1045, 60, 16, '#111'); fill_ellipse(ctx, x, 1043, 12, 4, RED)
    fill_rrect(ctx, 720, 1000, 80, 40, 4, '#adb5bd'); text(ctx, 'SP', 760, 1020, 18, '#111')
    fill_rrect(ctx, 170, 600, 180, 240, 6, '#ffcc00'); text(ctx, 'KUNG', 260, 690, 40, '#111'); text(ctx, 'FU', 260, 750, 52, RED)
    rect(ctx, 0, 1300, W, H - 1300, '#6c757d')
    for k in range(9):
        line(ctx, 0, 1300 + k * 70, W, 1300 + k * 70, 3, '#000', 0.3)
    for k in range(10):
        line(ctx, k * 130, 1300, k * 130 - 160, H, 3, '#000', 0.22)


def studio(ctx, t):
    """1993 recording studio: big console, monitors, vocal booth glass with a mic, ON AIR light."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#22223b'), (1, '#141420')])
    fill_rrect(ctx, 200, 480, 680, 380, 12, '#adb5bd'); vgrad(ctx, 215, 495, 650, 350, [(0, '#1b263b'), (1, '#0d1b2a')])
    line(ctx, 540, 600, 540, 760, 6, '#adb5bd'); fill_ellipse(ctx, 540, 590, 26, 34, '#6c757d')
    fill_rrect(ctx, 470, 420, 140, 46, 8, RED if int(t * 2) % 2 else '#6a040f'); text(ctx, 'ON AIR', 540, 443, 24, '#ffffff')
    fill_rrect(ctx, 150, 1000, 780, 120, 10, '#343a40')
    for k in range(26):
        h = 20 + 30 * abs(math.sin(t * 3 + k * 0.7))
        rect(ctx, 175 + k * 29, 1080 - h, 10, h, '#06d6a0')
        fill_ellipse(ctx, 180 + k * 29, 1100, 6, 6, '#ffd166')
    for x in (150, 830):
        fill_rrect(ctx, x, 900, 100, 100, 6, '#111'); fill_ellipse(ctx, x + 50, 950, 30, 30, '#495057')
    rect(ctx, 0, 1300, W, H - 1300, '#5c4033')
    for k in range(10):
        line(ctx, 0, 1300 + k * 65, W, 1300 + k * 65, 3, '#2b1d14', 0.4)
    for k in range(12):
        line(ctx, (k * 157 + (k % 2) * 60) % W, 1300, (k * 157 + (k % 2) * 60) % W, H, 3, '#2b1d14', 0.3)


def ph_radio(ctx, t):
    ph_apt(ctx, t)
    fill_rrect(ctx, 300, 1040, 160, 80, 8, '#adb5bd')
    for x in (335, 425):
        fill_ellipse(ctx, x, 1080, 26, 26, '#212529')
    for k in range(3):
        u = (t * 0.7 + k / 3) % 1
        nx, ny = 400 + 40 * math.sin(u * 6 + k), 1020 - u * 200
        fill_ellipse(ctx, nx, ny, 14, 10, '#ffcc00', 1 - u); line(ctx, nx + 12, ny, nx + 12, ny - 44, 4, '#ffcc00', 1 - u)


BG.update({'ph_night': ph_night, 'ph_apt': ph_apt, 'basement': basement, 'studio': studio, 'ph_radio': ph_radio})
YEAR_APT = '1987'
