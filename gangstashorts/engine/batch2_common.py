"""Shared helpers for batch-2 scene modules."""
import random
from engine import *
from scenes_missy import chip, O_
from scenes_firstrap import vinyl45


def crowd_backs(ctx, t, seed, y0=1720, rows=2, n=6, h=480, acts=('cheer', 'clap'), fit='baggy'):
    rng = random.Random(seed)
    for row in range(rows):
        for i in range(n):
            P, O = crowd_person(rng)
            O['fit'] = fit
            draw_person(ctx, P, O, 200 + i * 140 + row * 70, y0 + row * 150, h, 'back', t, acts[(i + row) % len(acts)],
                        'happy', phase=i + row * 0.5, upper_only=True)


def spots(ctx, xs, y, w, t, c='#fff3c4', a=0.14):
    for x in xs:
        ctx.move_to(x, 230)
        ctx.line_to(x - w, y)
        ctx.line_to(x + w, y)
        ctx.close_path()
        col(ctx, c, a + 0.04 * math.sin(t * 3 + x))
        ctx.fill()


def turntables(ctx, x, y, t, w=420):
    fill_rrect(ctx, x - w / 2, y, w, 90, 10, '#2b2b2b')
    for k in (-1, 1):
        cx_ = x + k * w * 0.27
        vinyl45(ctx, cx_, y + 30, 52, t * (1.4 if k < 0 else 1.0), label='#e63946' if k < 0 else '#ffb703', txt='')
        line(ctx, cx_ + 50, y - 10, cx_ + 20, y + 20, 4, '#bbb')
    fill_rrect(ctx, x - 26, y + 10, 52, 60, 6, '#111')
    for k in range(3):
        fill_ellipse(ctx, x - 12 + k * 12, y + 30, 4, 4, '#3ae0ff' if int(t * 4 + k) % 2 else '#155')


def speaker_stack(ctx, x, y, t, h=420):
    for r in range(int(h // 140)):
        fill_rrect(ctx, x - 70, y - (r + 1) * 140, 140, 136, 8, '#1a1a1a')
        pr = 42 + 5 * abs(math.sin(t * 9 + r))
        fill_ellipse(ctx, x, y - r * 140 - 68, pr, pr, '#333')
        fill_ellipse(ctx, x, y - r * 140 - 68, 12, 12, '#111')


def outro_lines(ctx, t, gold, red):
    lines = [('Stay tuned to', '#ffffff', 58), ('gangstashorts', gold, 92), ('for more Hip Hop', '#ffffff', 58),
             ("legends' stories!", red, 62)]
    for k, (s, c, sz) in enumerate(lines):
        pp = ease_out_back(clamp((t - 0.1 - k * 0.15) / 0.45))
        ctx.save()
        ctx.translate(540, 440 + k * 95)
        ctx.scale(pp, pp)
        text(ctx, s, 0, 0, sz, c, outline='#000000', ow=7, shadow=True)
        ctx.restore()


# ---- standard uniforms (rule: proper attire; police always with cap, duty belt + holster, badge, radio)
def police_uniform(color='#1d3557', tag='POLICE', **kw):
    return O_(shirt=color, pants=color, shoes='#111', hat=('police', color), tag=tag, collar=True, sleeves='long',
              acc=('duty_belt', 'badge'), **kw)


def fbi_agent(**kw):
    return O_(shirt='#f1faee', jacket='#1b263b', pants='#2b2d42', shoes='#111', collar=True, acc=('fbi',), tag='FBI', **kw)


def judge_robe(tag='JUDGE'):
    return O_(shirt='#f1faee', jacket='#0b0b0b', pants='#0b0b0b', shoes='#111', tag=tag, collar=True, sleeves='long')


# ---- motion library (rule: every scene has moving graphics: cars, animals, gear, lights)
CAR_COLORS = ['#e63946', '#3a86ff', '#ffbe0b', '#2a9d8f', '#8338ec', '#f1faee', '#264653', '#fb8500']


def cars_pass(ctx, t, y, n=3, L=300, speed=260, seed=1, kinds=('sedan', 'cadillac', 'sedan', 'bmw')):
    """cars driving across the frame, wrapping around; alternate directions per lane."""
    rng = random.Random(seed)
    span = W + 2 * L
    for k in range(n):
        d = 1 if k % 2 == 0 else -1
        off = rng.uniform(0, span)
        sp = speed * rng.uniform(0.8, 1.25)
        x = ((off + t * sp) % span) - L
        if d < 0:
            x = W - x
        draw_car(ctx, x, y + (k % 2) * 26, L, rng.choice(CAR_COLORS), facing=d, t=t, kind=rng.choice(kinds), speed=1)


def birds(ctx, t, n=5, y0=420, seed=3, c='#1a1a1a', size=18):
    rng = random.Random(seed)
    for k in range(n):
        sp = rng.uniform(60, 120)
        x = ((rng.uniform(0, W) + t * sp) % (W + 200)) - 100
        y = y0 + rng.uniform(-60, 80) + 12 * math.sin(t * 1.5 + k)
        f = math.sin(t * 9 + k * 2)
        s = size * rng.uniform(0.7, 1.2)
        ctx.move_to(x - s, y - s * 0.4 * f)
        ctx.line_to(x, y)
        ctx.line_to(x + s, y - s * 0.4 * f)
        ctx.set_line_width(max(2, s * 0.18))
        col(ctx, c)
        ctx.stroke()


def pigeons(ctx, t, y, n=3, x0=200, dx=90, seed=5):
    rng = random.Random(seed)
    for k in range(n):
        x = x0 + k * dx + 10 * math.sin(t * 0.7 + k)
        peck = max(0.0, math.sin(t * 3 + k * 1.7))
        fill_ellipse(ctx, x, y - 14, 20, 12, '#8d99ae')
        fill_ellipse(ctx, x + 16, y - 24 + peck * 10, 8, 8, '#6c757d')
        poly(ctx, [(x + 23, y - 24 + peck * 10), (x + 30, y - 22 + peck * 10), (x + 23, y - 20 + peck * 10)], '#f4a261')
        line(ctx, x - 3, y - 4, x - 6, y + 2, 2, '#f4a261')
        line(ctx, x + 3, y - 4, x + 5, y + 2, 2, '#f4a261')
        poly(ctx, [(x - 20, y - 16), (x - 34, y - 10), (x - 20, y - 10)], '#6c757d')


def dog_walk(ctx, t, y, x0=-100, speed=120, c='#a0522d', scale=1.0, wrap=True):
    x = ((x0 + t * speed) % (W + 300)) - 150 if wrap else x0 + t * speed
    s = scale
    leg = math.sin(t * 10) * 8 * s
    fill_ellipse(ctx, x, y - 40 * s, 46 * s, 20 * s, c)
    fill_ellipse(ctx, x + 44 * s, y - 58 * s, 18 * s, 15 * s, c)
    fill_ellipse(ctx, x + 56 * s, y - 54 * s, 9 * s, 7 * s, shade(c, 0.7))
    fill_ellipse(ctx, x + 38 * s, y - 70 * s, 7 * s, 11 * s, shade(c, 0.7))
    fill_ellipse(ctx, x + 50 * s, y - 62 * s, 2.5 * s, 2.5 * s, '#111')
    for k, ph in ((-30, 1), (-18, -1), (20, -1), (32, 1)):
        line(ctx, x + k * s, y - 25 * s, x + k * s + leg * ph, y, 6 * s, shade(c, 0.85))
    line(ctx, x - 44 * s, y - 46 * s, x - 62 * s, y - 62 * s + 6 * math.sin(t * 12), 5 * s, c)


def moving_beams(ctx, t, n=4, top=230, bottom=1200, colors=('#ff006e', '#3a86ff', '#ffbe0b', '#8338ec'), a=0.12):
    for k in range(n):
        x0 = 200 + k * (680 / max(1, n - 1))
        ang = 0.45 * math.sin(t * 0.9 + k * 1.3)
        x1 = x0 + math.tan(ang) * (bottom - top)
        ctx.move_to(x0 - 10, top)
        ctx.line_to(x1 - 130, bottom)
        ctx.line_to(x1 + 130, bottom)
        ctx.line_to(x0 + 10, top)
        ctx.close_path()
        col(ctx, colors[k % len(colors)], a)
        ctx.fill()
        fill_ellipse(ctx, x0, top + 8, 18, 12, '#222')


def particles(ctx, t, n=24, seed=9, c='#ffffff', a=0.35, y0=250, y1=1500):
    rng = random.Random(seed)
    for k in range(n):
        x = rng.uniform(170, 910)
        sp = rng.uniform(15, 45)
        y = y1 - ((rng.uniform(0, y1 - y0) + t * sp) % (y1 - y0))
        r = rng.uniform(1.5, 4)
        fill_ellipse(ctx, x + 8 * math.sin(t + k), y, r, r, c, a * (0.5 + 0.5 * math.sin(t * 2 + k)))


def studio_gear(ctx, t, floor=1150):
    """full studio: back wall foam, racks with blinking LEDs, monitors with waveforms, speakers, mic stand, desk, lights."""
    vgrad(ctx, 0, 0, W, H, [(0, '#1b263b'), (1, '#0d0d0d')])
    for r in range(5):
        for c in range(8):
            fill_rrect(ctx, 175 + c * 92, 380 + r * 70, 84, 62, 6, '#2b2d42' if (r + c) % 2 else '#252838')
    moving_beams(ctx, t, n=3, top=240, bottom=floor, a=0.08)
    # racks
    for x in (175, 815):
        fill_rrect(ctx, x, 700, 90, 450, 6, '#111')
        for i in range(9):
            rect(ctx, x + 6, 712 + i * 48, 78, 40, '#1f1f1f')
            for j in range(4):
                on = (int(t * 6) + i * 3 + j) % 5 < 2
                fill_ellipse(ctx, x + 18 + j * 16, 732 + i * 48, 4, 4, ('#06d6a0', '#ef476f', '#ffd166')[j % 3] if on else '#333')
    # monitors with waveforms
    for k, x in enumerate((330, 600)):
        fill_rrect(ctx, x, 740, 180, 120, 8, '#111')
        fill_rrect(ctx, x + 8, 748, 164, 104, 4, '#0b132b')
        ctx.move_to(x + 12, 800)
        for i in range(40):
            ctx.line_to(x + 12 + i * 4, 800 + 30 * math.sin(t * 6 + i * 0.5 + k) * abs(math.sin(t * 2 + i * 0.13)))
        ctx.set_line_width(2)
        col(ctx, '#06d6a0')
        ctx.stroke()
    # speakers
    for x in (290, 790):
        fill_rrect(ctx, x - 40, 880, 80, 120, 8, '#111')
        pr = 26 + 3 * abs(math.sin(t * 9))
        fill_ellipse(ctx, x, 950, pr, pr, '#333')
        fill_ellipse(ctx, x, 905, 10, 10, '#444')
    # desk + faders
    fill_rrect(ctx, 160, floor, 760, 110, 10, '#2b2d42')
    for k in range(24):
        h_ = 20 + 30 * abs(math.sin(t * 4 + k * 0.6))
        rect(ctx, 180 + k * 31, floor + 80 - h_, 14, h_, '#06d6a0' if k % 3 else '#ffd166')
    rect(ctx, 0, floor + 110, W, H - floor - 110, '#1a1a1a')
    # cables
    ctx.move_to(210, floor + 110)
    ctx.curve_to(300, floor + 200, 500, floor + 160, 560, floor + 260)
    ctx.set_line_width(5)
    col(ctx, '#0a0a0a')
    ctx.stroke()
    particles(ctx, t, n=14, seed=4, a=0.2)


def stage_rig(ctx, t, floor=1150):
    vgrad(ctx, 0, 0, W, H, [(0, '#10002b'), (1, '#000000')])
    rect(ctx, 160, 300, 760, 22, '#2b2b2b')
    moving_beams(ctx, t, n=4, top=322, bottom=floor, a=0.14)
    for k in range(10):
        on = (int(t * 5) + k) % 3 == 0
        fill_ellipse(ctx, 190 + k * 78, 340, 12, 12, ('#ff006e', '#3a86ff', '#ffbe0b')[k % 3] if on else '#444')
    rect(ctx, 140, floor, 800, 50, '#240046')
    speaker_stack(ctx, 210, floor, t, 420)
    speaker_stack(ctx, 870, floor, t, 420)
    particles(ctx, t, n=20, seed=7, c='#ffd166', a=0.25)


def lowrider_hop(ctx, x, y, L, color, t, facing=1, kind='cadillac', phase=0.0, period=1.4, height=None):
    """hydraulic lowrider: front end pops up, body hops, wheels plant; repeating 'bounce' hook."""
    hgt = height if height is not None else L * 0.28
    u = ((t + phase) % period) / period
    hop = math.sin(math.pi * min(1.0, u / 0.55)) if u < 0.55 else 0.0
    tilt = -0.18 * facing * hop
    ctx.save()
    ctx.translate(x, y - hgt * hop)
    ctx.rotate(tilt)
    draw_car(ctx, 0, 0, L, color, facing=facing, t=t, kind=kind, speed=0)
    ctx.restore()
    # shadow stays on the ground
    fill_ellipse(ctx, x, y + 4, L * 0.48 * (1 - 0.3 * hop), L * 0.03, '#000000', 0.35)
    if u > 0.52 and u < 0.62:
        star(ctx, x - facing * L * 0.38, y, L * 0.08, L * 0.03, 8, t, '#ffd166', 0.8)


def lowrider_lane(ctx, t, y, n=2, L=300, seed=3):
    rng = random.Random(seed)
    for k in range(n):
        x = 290 + k * 500
        lowrider_hop(ctx, x, y + (k % 2) * 20, L, rng.choice(['#7209b7', '#e63946', '#2a9d8f', '#ffbe0b', '#3a86ff']), t,
                     facing=1 if k % 2 == 0 else -1, phase=k * 0.6, period=1.3 + 0.2 * k)
