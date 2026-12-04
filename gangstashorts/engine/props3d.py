"""Pseudo-3D props drawn from any camera angle: cars, houses, apartment buildings, street signs,
traffic lights, the street itself, plus natural weather, light and shadows.

Everything is built from flat faces in 3D (metres), rotated by a yaw angle and a downward pitch,
projected orthographically, shaded by a key light, and back-face culled. Face details (windows,
doors, grilles, text) are drawn in each face's own 2D coordinates via an affine cairo matrix,
so they follow the angle automatically. Shapes are generic: no logos or real brands.
"""
import math
import random
import cairo
from engine import *

LIGHT = (-0.55, 0.75, 0.45)          # key light from upper left, slightly toward camera


def _rgb(c):
    if isinstance(c, tuple):
        return c[:3]
    c = c.lstrip('#')
    return tuple(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))


def _mix(c, k):
    r, g, b = _rgb(c)
    if k >= 1:
        t = min(1.0, k - 1)
        return (r + (1 - r) * t, g + (1 - g) * t, b + (1 - b) * t)
    return (r * k, g * k, b * k)


class Cam:
    """yaw: degrees, 0 = object's front (+x) points right, 90 = front faces the camera.
    pitch: degrees the camera looks down. S: pixels per metre. (ox, oy): screen point of the object's origin on the ground."""

    def __init__(self, ox, oy, S, yaw=30.0, pitch=14.0):
        self.ox, self.oy, self.S = ox, oy, S
        self.yaw, self.pitch = math.radians(yaw), math.radians(pitch)
        self.cy, self.sy = math.cos(self.yaw), math.sin(self.yaw)
        self.cp, self.sp = math.cos(self.pitch), math.sin(self.pitch)

    def rot(self, x, y, z):
        xr = x * self.cy - z * self.sy
        zr = x * self.sy + z * self.cy
        return xr, y, zr

    def p(self, x, y, z):
        xr, y, zr = self.rot(x, y, z)
        up = y * self.cp - zr * self.sp
        return self.ox + xr * self.S, self.oy - up * self.S

    def depth(self, x, y, z):
        xr, y, zr = self.rot(x, y, z)
        return y * self.sp + zr * self.cp

    def facing(self, n):
        """n: world normal. >0 means the face looks toward the camera."""
        xr, y, zr = self.rot(*n)
        return y * self.sp + zr * self.cp

    def bright(self, n):
        m = math.sqrt(n[0] ** 2 + n[1] ** 2 + n[2] ** 2) or 1.0
        xr, y, zr = self.rot(n[0] / m, n[1] / m, n[2] / m)
        lx, ly, lz = LIGHT
        d = xr * lx + y * ly + zr * lz
        return 0.62 + 0.5 * max(0.0, d) - 0.12 * max(0.0, -d)

    def face_matrix(self, o, U, V):
        """Matrix mapping face coords (u along U metres, v DOWN along -V metres) to screen."""
        x0, y0 = self.p(*o)
        x1, y1 = self.p(o[0] + U[0], o[1] + U[1], o[2] + U[2])
        x2, y2 = self.p(o[0] - V[0], o[1] - V[1], o[2] - V[2])
        return cairo.Matrix(x1 - x0, y1 - y0, x2 - x0, y2 - y0, x0, y0)


def _poly3(ctx, cam, pts, c, a=1.0, outline=True, lw=2.0):
    sp = [cam.p(*q) for q in pts]
    ctx.new_path()
    ctx.move_to(*sp[0])
    for q in sp[1:]:
        ctx.line_to(*q)
    ctx.close_path()
    col(ctx, c, a)
    if outline:
        ctx.fill_preserve()
        ctx.set_line_width(lw)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        col(ctx, OUTLINE, 0.85)
        ctx.stroke()
    else:
        ctx.fill()


class Face:
    def __init__(self, pts, normal, color, deco=None, origin=None, U=None, V=None, glass=False):
        self.pts, self.n, self.c, self.deco = pts, normal, color, deco
        self.o, self.U, self.V, self.glass = origin, U, V, glass


def draw_faces(ctx, cam, faces, lw=2.0, sort=True):
    vis = [f for f in faces if cam.facing(f.n) > 1e-3]
    if sort:
        vis.sort(key=lambda f: sum(cam.depth(*q) for q in f.pts) / len(f.pts))
    for f in vis:
        b = cam.bright(f.n)
        _poly3(ctx, cam, f.pts, _mix(f.c, b), lw=lw)
        if f.glass:
            sp = [cam.p(*q) for q in f.pts]
            xs = [q[0] for q in sp]; ys = [q[1] for q in sp]
            g = cairo.LinearGradient(min(xs), min(ys), max(xs), max(ys))
            g.add_color_stop_rgba(0, 1, 1, 1, 0.35); g.add_color_stop_rgba(0.45, 1, 1, 1, 0.05); g.add_color_stop_rgba(1, 0.6, 0.8, 1, 0.2)
            ctx.new_path(); ctx.move_to(*sp[0])
            for q in sp[1:]:
                ctx.line_to(*q)
            ctx.close_path(); ctx.set_source(g); ctx.fill()
        if f.deco and f.o is not None:
            ctx.save()
            ctx.transform(f.face_m if hasattr(f, 'face_m') else cam.face_matrix(f.o, f.U, f.V))
            f.deco(ctx, b)
            ctx.restore()


def box_faces(x0, x1, y0, y1, z0, z1, c, decos=None):
    """Axis-aligned box. decos: dict side->fn(ctx, bright) in face coords (metres, origin top-left, v down).
    sides: front(+x) back(-x) left(+z, toward camera at yaw 0) right(-z) top bottom."""
    d = decos or {}
    F = []
    F.append(Face([(x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1)], (1, 0, 0), c, d.get('front'), (x1, y1, z1), (0, 0, -1), (0, 1, 0)))
    F.append(Face([(x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0)], (-1, 0, 0), c, d.get('back'), (x0, y1, z0), (0, 0, 1), (0, 1, 0)))
    F.append(Face([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], (0, 0, 1), c, d.get('left'), (x0, y1, z1), (1, 0, 0), (0, 1, 0)))
    F.append(Face([(x1, y0, z0), (x0, y0, z0), (x0, y1, z0), (x1, y1, z0)], (0, 0, -1), c, d.get('right'), (x1, y1, z0), (-1, 0, 0), (0, 1, 0)))
    F.append(Face([(x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0)], (0, 1, 0), c, d.get('top'), (x0, y1, z0), (1, 0, 0), (0, 0, -1)))
    return F


def ground_shadow(ctx, cam, x0, x1, z0, z1, a=0.35, soft=0.6):
    """Soft cast shadow on the ground, pushed away from the light."""
    lx, ly, lz = LIGHT
    off = (-lx * soft, -lz * soft)
    pts = [(x0 + off[0], 0, z0 + off[1]), (x1 + off[0], 0, z0 + off[1]), (x1 + off[0], 0, z1 + off[1]), (x0 + off[0], 0, z1 + off[1])]
    sp = [cam.p(*q) for q in pts]
    cx = sum(q[0] for q in sp) / 4; cy = sum(q[1] for q in sp) / 4
    for k, aa in ((1.15, a * 0.35), (1.0, a * 0.6)):
        ctx.new_path()
        for i, q in enumerate(sp):
            qx, qy = cx + (q[0] - cx) * k, cy + (q[1] - cy) * k
            (ctx.move_to if i == 0 else ctx.line_to)(qx, qy)
        ctx.close_path(); col(ctx, '#000000', aa); ctx.fill()


# ================================================================== CAR
def _disc(cam, cx, cy, cz, r, n=20, scale_z=0.0):
    return [cam.p(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n), cz) for k in range(n)]


def _wheel(ctx, cam, x, z, r, side, t, style, speed=0.0):
    pts_out = _disc(cam, x, r, z, r)
    pts_in = _disc(cam, x, r, z - side * 0.22, r)
    for pts, c in ((pts_in, '#0b0b0b'), (pts_out, '#151515')):
        ctx.new_path(); ctx.move_to(*pts[0])
        for q in pts[1:]:
            ctx.line_to(*q)
        ctx.close_path(); col(ctx, c); ctx.fill_preserve(); ctx.set_line_width(2); col(ctx, OUTLINE); ctx.stroke()
    if cam.facing((0, 0, side)) <= 0:
        return
    # rim on the outer face
    o = (x, r, z)
    ctx.save()
    ctx.transform(cam.face_matrix((x, r, z), (side, 0, 0) if side > 0 else (-1, 0, 0), (0, 1, 0)))
    rr = r * 0.62
    if style == 'pimp':
        g = cairo.RadialGradient(-rr * 0.3, -rr * 0.3, rr * 0.05, 0, 0, rr)
        g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(0.6, 0.78, 0.8, 0.84); g.add_color_stop_rgb(1, 0.42, 0.44, 0.48)
        ctx.new_path(); ctx.arc(0, 0, rr, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
        a0 = t * 3.0
        for k in range(6):
            a = a0 + k * math.pi / 3
            ctx.new_path(); ctx.move_to(0, 0); ctx.arc(0, 0, rr * 0.9, a, a + 0.3); ctx.close_path(); col(ctx, '#f1f3f5'); ctx.fill()
        ctx.new_path(); ctx.arc(0, 0, rr * 0.18, 0, 2 * math.pi); col(ctx, '#7b2cbf'); ctx.fill()
    elif style == 'rusty':
        ctx.new_path(); ctx.arc(0, 0, rr * 0.9, 0, 2 * math.pi); col(ctx, '#3a3a3a'); ctx.fill()
        for k in range(5):
            a = k * 2 * math.pi / 5
            ctx.new_path(); ctx.arc(math.cos(a) * rr * 0.5, math.sin(a) * rr * 0.5, rr * 0.08, 0, 2 * math.pi); col(ctx, '#8d8d8d'); ctx.fill()
    else:
        ctx.new_path(); ctx.arc(0, 0, rr, 0, 2 * math.pi); col(ctx, '#b8bec6'); ctx.fill()
        a0 = -speed * t / max(0.1, r)
        for k in range(5):
            a = a0 + k * 2 * math.pi / 5
            ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(math.cos(a) * rr * 0.9, math.sin(a) * rr * 0.9)
            ctx.set_line_width(rr * 0.14); col(ctx, '#6c737c'); ctx.stroke()
        ctx.new_path(); ctx.arc(0, 0, rr * 0.2, 0, 2 * math.pi); col(ctx, '#e8ecf1'); ctx.fill()
    ctx.restore()


def car3d(ctx, x, y, size, yaw, t, color='#1d3557', style='plain', bounce=0.0, pitch=14.0, lights=None, speed=0.0):
    """Car with its ground centre at screen (x, y). size: on-screen length in px at yaw 0.
    yaw 0 = side view facing right, 30-60 = front three-quarter, 90 = straight front, 180 = facing left, 210-240 = rear three-quarter.
    style: 'plain', 'rusty' (rust, primer door, dents, cracked glass, smoke) or 'pimp' (candy paint, flames, chrome spinners, underglow, hydraulics)."""
    L, Wd = 4.6, 1.85
    S = size / L
    hop = 0.0
    if style == 'pimp' and bounce:
        hop = abs(math.sin(t * 3.0)) * 0.25 * bounce
    cam = Cam(x, y, S, yaw, pitch)
    lit = lights if lights is not None else True
    # shadow + underglow
    ground_shadow(ctx, cam, -L / 2, L / 2, -Wd / 2, Wd / 2, a=0.45, soft=0.35)
    if style == 'pimp':
        sp = [cam.p(*q) for q in ((-L / 2, 0, -Wd / 2), (L / 2, 0, -Wd / 2), (L / 2, 0, Wd / 2), (-L / 2, 0, Wd / 2))]
        cx_ = sum(q[0] for q in sp) / 4; cy_ = sum(q[1] for q in sp) / 4
        radial_glow(ctx, cx_, cy_, size * 0.55, '#f15bb5', 0.45 + 0.15 * math.sin(t * 6))
    r = 0.36
    wheels = [(1.45, Wd / 2 - 0.02, 1), (-1.45, Wd / 2 - 0.02, 1), (1.45, -Wd / 2 + 0.02, -1), (-1.45, -Wd / 2 + 0.02, -1)]
    near_side = 1 if cam.facing((0, 0, 1)) > 0 else -1
    far = [w for w in wheels if w[2] != near_side]
    near = [w for w in wheels if w[2] == near_side]
    for (wx, wz, sd) in sorted(far, key=lambda w: cam.depth(w[0], 0, w[1])):
        _wheel(ctx, cam, wx, wz, r, sd, t, style, speed)

    body_c = {'rusty': '#8d6e63', 'pimp': '#7b2cbf'}.get(style, color)
    yb0, yb1 = 0.32 + hop, 1.0 + hop
    yc1 = 1.45 + hop

    def side_deco(sd):
        def fn(c, b):
            # face coords: u along length from back(0) to front(L) for left side; v down from top (yb1)
            h = yb1 - yb0
            # wheel arches
            for wx in (-1.45, 1.45):
                u = (wx + L / 2) if sd > 0 else (L / 2 - wx)
                c.new_path(); c.arc(u, h + 0.0, r * 1.12, math.pi, 2 * math.pi); col(c, '#1a1a1a'); c.fill()
            # doors
            for u in (L * 0.38, L * 0.62):
                c.new_path(); c.move_to(u, 0.04); c.line_to(u, h - 0.12); c.set_line_width(0.025); col(c, OUTLINE, 0.6); c.stroke()
            for u in (L * 0.47, L * 0.71):
                uu = u if sd > 0 else L - u
                c.new_path(); c.rectangle(uu - 0.1, 0.12, 0.2, 0.05); col(c, '#cfd4da'); c.fill()
            c.new_path(); c.rectangle(0.05, h * 0.42, L - 0.1, 0.035); col(c, _mix(body_c, 0.7)); c.fill()
            if style == 'rusty':
                rng = random.Random(7 + sd)
                c.new_path(); c.rectangle(L * 0.38 if sd > 0 else L * 0.38, 0.02, L * 0.24, h - 0.16); col(c, '#9aa0a6', 0.95); c.fill()
                for k in range(6):
                    ux, vy, rr = rng.uniform(0.2, L - 0.2), rng.uniform(0.1, h - 0.1), rng.uniform(0.08, 0.2)
                    c.new_path()
                    for j in range(9):
                        a = j * 2 * math.pi / 9; q = rr * rng.uniform(0.6, 1.15)
                        (c.move_to if j == 0 else c.line_to)(ux + math.cos(a) * q, vy + math.sin(a) * q * 0.7)
                    c.close_path(); col(c, '#5d4037', 0.9); c.fill()
                    c.new_path(); c.arc(ux, vy, rr * 0.55, 0, 2 * math.pi); col(c, '#a0522d', 0.9); c.fill()
                c.new_path(); c.arc(L * 0.2, h * 0.5, 0.14, 0.2 * math.pi, 0.8 * math.pi); c.set_line_width(0.02); col(c, '#3e2723'); c.stroke()
            elif style == 'pimp':
                for cc, sc in (('#ff6d00', 1.0), ('#ffbe0b', 0.62)):
                    c.new_path()
                    front = L if sd > 0 else 0.0
                    dirn = -1 if sd > 0 else 1
                    c.move_to(front, h * 0.3)
                    for j in range(5):
                        tip = front + dirn * (0.5 + j * 0.45) * sc * 1.2
                        c.line_to(tip, h * (0.22 if j % 2 else 0.28)); c.line_to(tip - dirn * 0.15, h * 0.42)
                    c.line_to(front + dirn * 2.9 * sc, h * 0.47)
                    for j in range(4, -1, -1):
                        tip = front + dirn * (0.5 + j * 0.45) * sc * 1.2
                        c.line_to(tip - dirn * 0.1, h * 0.55); c.line_to(tip, h * (0.7 if j % 2 else 0.64))
                    c.line_to(front, h * 0.66); c.close_path(); col(c, cc, 0.95); c.fill()
                c.new_path(); c.move_to(0.05, h * 0.18); c.line_to(L - 0.05, h * 0.18); c.set_line_width(0.02); col(c, '#ffd6ff'); c.stroke()
                g = (t * 0.4) % 1.0 * L
                c.new_path(); c.move_to(g, 0); c.line_to(g + 0.25, 0); c.line_to(g + 0.05, h); c.line_to(g - 0.2, h); c.close_path(); col(c, '#ffffff', 0.2); c.fill()
        return fn

    def front_deco(c, b):
        h = yb1 - yb0
        # grille
        c.new_path(); c.rectangle(Wd * 0.3, h * 0.25, Wd * 0.4, h * 0.38); col(c, '#1b1b1b'); c.fill()
        for k in range(5):
            c.new_path(); c.rectangle(Wd * 0.3, h * 0.25 + k * h * 0.08, Wd * 0.4, h * 0.025); col(c, '#adb5bd' if style != 'rusty' else '#6c757d'); c.fill()
        for u in (Wd * 0.14, Wd * 0.86):
            c.new_path(); c.arc(u, h * 0.38, 0.13, 0, 2 * math.pi); col(c, '#fff8d6' if lit else '#ced4da'); c.fill()
            c.new_path(); c.arc(u, h * 0.38, 0.13, 0, 2 * math.pi); c.set_line_width(0.025); col(c, OUTLINE); c.stroke()
        if style == 'rusty':
            c.new_path(); c.arc(Wd * 0.86, h * 0.38, 0.13, 0, 2 * math.pi); col(c, '#6c757d'); c.fill()   # broken light
        c.new_path(); c.rectangle(0.0, h * 0.72, Wd, h * 0.16); col(c, '#adb5bd'); c.fill()
        c.new_path(); c.rectangle(Wd * 0.38, h * 0.74, Wd * 0.24, h * 0.13); col(c, '#f8f9fa'); c.fill()

    def back_deco(c, b):
        h = yb1 - yb0
        for u in (Wd * 0.1, Wd * 0.72):
            c.new_path(); c.rectangle(u, h * 0.22, Wd * 0.18, h * 0.2); col(c, '#e63946'); c.fill()
        c.new_path(); c.rectangle(0.0, h * 0.72, Wd, h * 0.16); col(c, '#adb5bd'); c.fill()
        c.new_path(); c.rectangle(Wd * 0.38, h * 0.48, Wd * 0.24, h * 0.16); col(c, '#f8f9fa'); c.fill()

    faces = box_faces(-L / 2, L / 2, yb0, yb1, -Wd / 2, Wd / 2, body_c,
                      {'left': side_deco(1), 'right': side_deco(-1), 'front': front_deco, 'back': back_deco})
    # cabin (prism with slanted windshield and rear window)
    cb0, cb1, ct0, ct1 = -1.25, 1.0, -0.95, 0.5
    zw = Wd / 2 - 0.08
    yc0 = yb1
    glass = '#5c7d99'
    cabin = []
    cabin.append(Face([(cb1, yc0, zw), (cb1, yc0, -zw), (ct1, yc1, -zw), (ct1, yc1, zw)], (yc1 - yc0, cb1 - ct1, 0), glass, None, glass=True))
    cabin.append(Face([(cb0, yc0, -zw), (cb0, yc0, zw), (ct0, yc1, zw), (ct0, yc1, -zw)], (-(yc1 - yc0), ct0 - cb0, 0), glass, None, glass=True))
    cabin.append(Face([(ct0, yc1, zw), (ct1, yc1, zw), (ct1, yc1, -zw), (ct0, yc1, -zw)], (0, 1, 0), body_c))

    def cab_side(sd):
        def fn(c, b):
            # face coords: u from back-bottom corner along length; v down from roof line
            hh = yc1 - yc0
            pts = [(ct0 - cb0 + 0.06, 0.06), (ct1 - cb0 - 0.04, 0.06), (cb1 - cb0 - 0.12, hh - 0.03), (0.12, hh - 0.03)]
            if sd < 0:
                pts = [((cb1 - cb0) - u, v) for u, v in pts]
            c.new_path(); c.move_to(*pts[0])
            for q in pts[1:]:
                c.line_to(*q)
            c.close_path(); col(c, glass); c.fill()
            mid = (cb1 - cb0) * 0.52
            c.new_path(); c.rectangle(mid - 0.04, 0.0, 0.08, hh); col(c, _mix(body_c, 0.8)); c.fill()
            c.new_path(); c.move_to(pts[0][0] + 0.2, pts[0][1] + 0.02); c.line_to(pts[0][0] + 0.45, pts[0][1] + 0.02); c.line_to(pts[3][0] + 0.25, pts[3][1] - 0.02); c.line_to(pts[3][0] + 0.05, pts[3][1] - 0.02); c.close_path(); col(c, '#ffffff', 0.25); c.fill()
        return fn
    for sd in (1, -1):
        z = zw * sd
        if sd > 0:
            pts = [(cb0, yc0, z), (cb1, yc0, z), (ct1, yc1, z), (ct0, yc1, z)]
            o, U = (cb0, yc1, z), (1, 0, 0)
        else:
            pts = [(cb1, yc0, z), (cb0, yc0, z), (ct0, yc1, z), (ct1, yc1, z)]
            o, U = (cb1, yc1, z), (-1, 0, 0)
        cabin.append(Face(pts, (0, 0, sd), body_c, cab_side(sd), o, U, (0, 1, 0)))
    draw_faces(ctx, cam, faces, lw=max(1.5, S * 0.03))
    draw_faces(ctx, cam, cabin, lw=max(1.5, S * 0.03))
    if style == 'rusty':
        # crack on the windshield
        cx_, cy_ = cam.p((cb1 + ct1) / 2, (yc0 + yc1) / 2, 0.2)
        for a in (-2.6, -1.9, -1.0, 0.3, 2.2):
            line(ctx, cx_, cy_, cx_ + math.cos(a) * S * 0.35, cy_ + math.sin(a) * S * 0.25, max(1, S * 0.015), '#ffffff', 0.85)
        for k in range(4):
            ph = (t * 0.7 + k * 0.25) % 1.0
            ex, ey = cam.p(-L / 2 - ph * 1.2, 0.35 + ph * 0.6, -0.5)
            fill_ellipse(ctx, ex, ey, (0.1 + ph * 0.3) * S, (0.08 + ph * 0.25) * S, '#6c757d', 0.5 * (1 - ph))
    for (wx, wz, sd) in sorted(near, key=lambda w: cam.depth(w[0], 0, w[1])):
        _wheel(ctx, cam, wx, wz, r, sd, t, style, speed)
    # headlight beams when the front is visible
    if lit and cam.facing((1, 0, 0)) > 0.05:
        for zz in (Wd * 0.36, -Wd * 0.36):
            hx, hy = cam.p(L / 2, yb0 + (yb1 - yb0) * 0.62, zz)
            radial_glow(ctx, hx, hy, S * 0.6, '#fff3c4', 0.5)
    if style == 'pimp':
        for k in range(4):
            sx, sy = cam.p(-1.5 + k, yc1 + 0.1, 0)
            sparkle(ctx, sx, sy + 8 * math.sin(t * 4 + k), max(6, S * 0.12), '#fff', 0.9)
    return cam


# ================================================================== HOUSE
def house3d(ctx, x, y, size, yaw, t, wall='#f4a261', roof='#6d4c41', trim='#ffffff', door='#6d4c41',
            pitch=16.0, night=False, snow=0.0, porch_light=True):
    """Suburban house with gable roof, siding, shingles, framed windows with curtains, door with steps,
    chimney, porch light, lawn and path. size = on-screen width in px at yaw 0."""
    Wh, D, H, R = 9.0, 7.0, 3.2, 5.3
    S = size / Wh
    cam = Cam(x, y, S, yaw, pitch)
    # lawn + path
    lawn = [(-Wh / 2 - 2, 0, -D / 2 - 1), (Wh / 2 + 2, 0, -D / 2 - 1), (Wh / 2 + 2, 0, D / 2 + 4), (-Wh / 2 - 2, 0, D / 2 + 4)]
    _poly3(ctx, cam, lawn, '#f8f9fa' if snow > 0.5 else '#74a65a', outline=False)
    _poly3(ctx, cam, [(-0.6, 0.01, D / 2), (0.6, 0.01, D / 2), (0.6, 0.01, D / 2 + 4), (-0.6, 0.01, D / 2 + 4)], '#ced4da', outline=False)
    ground_shadow(ctx, cam, -Wh / 2, Wh / 2, -D / 2, D / 2, a=0.4, soft=1.6)
    win_c = '#ffe8a3' if night else '#8ecae6'

    def window(c, u, v, w, h):
        c.new_path(); c.rectangle(u - 0.08, v - 0.08, w + 0.16, h + 0.16); col(c, trim); c.fill()
        g = cairo.LinearGradient(u, v, u + w, v + h)
        r_, g_, b_ = _rgb(win_c)
        g.add_color_stop_rgb(0, min(1, r_ * 1.15), min(1, g_ * 1.15), min(1, b_ * 1.15)); g.add_color_stop_rgb(1, r_ * 0.75, g_ * 0.75, b_ * 0.75)
        c.new_path(); c.rectangle(u, v, w, h); c.set_source(g); c.fill()
        c.new_path(); c.move_to(u + w / 2, v); c.line_to(u + w / 2, v + h); c.move_to(u, v + h / 2); c.line_to(u + w, v + h / 2)
        c.set_line_width(0.06); col(c, trim); c.stroke()
        for k in (0, 1):   # curtains
            c.new_path(); c.rectangle(u + (0.02 if k == 0 else w - 0.22), v + 0.02, 0.2, h - 0.04); col(c, '#e5989b', 0.85); c.fill()
        c.new_path(); c.rectangle(u - 0.15, v + h + 0.08, w + 0.3, 0.1); col(c, trim); c.fill()   # sill
        if night:
            c.new_path(); c.rectangle(u, v, w, h); col(c, '#ffd166', 0.25); c.fill()

    def siding(c, w, h):
        for k in range(int(h / 0.22)):
            c.new_path(); c.move_to(0, k * 0.22); c.line_to(w, k * 0.22); c.set_line_width(0.02); col(c, '#000000', 0.12); c.stroke()

    def front(c, b):
        siding(c, Wh, H)
        for u in (1.0, 6.4):
            window(c, u, 0.8, 1.6, 1.3)
        # door
        c.new_path(); c.rectangle(Wh / 2 - 0.55, H - 2.1, 1.1, 2.1); col(c, door); c.fill()
        for k in range(2):
            for j in range(2):
                c.new_path(); c.rectangle(Wh / 2 - 0.42 + j * 0.5, H - 1.95 + k * 0.9, 0.34, 0.7); c.set_line_width(0.04); col(c, '#000000', 0.25); c.stroke()
        c.new_path(); c.arc(Wh / 2 + 0.35, H - 1.0, 0.06, 0, 2 * math.pi); col(c, '#f2c14e'); c.fill()
        c.new_path(); c.rectangle(Wh / 2 - 0.9, H - 0.18, 1.8, 0.18); col(c, '#adb5bd'); c.fill()
        if porch_light:
            c.new_path(); c.rectangle(Wh / 2 + 0.75, H - 2.0, 0.18, 0.28); col(c, '#ffe8a3' if night else '#f8f9fa'); c.fill()
        c.new_path(); c.rectangle(Wh / 2 - 0.7, H - 2.55, 0.8, 0.28); col(c, trim); c.fill()   # number plate
        c.save(); c.set_source_rgb(0.1, 0.1, 0.1); c.select_font_face('Sans', 0, 1); c.set_font_size(0.24); c.move_to(Wh / 2 - 0.6, H - 2.33); c.show_text('1 2 3'); c.restore()

    def side(c, b):
        siding(c, D, H)
        window(c, D / 2 - 0.7, 0.9, 1.4, 1.2)

    walls = box_faces(-Wh / 2, Wh / 2, 0, H, -D / 2, D / 2, wall)
    # remap: our "left" box side (z+) is the house front (faces camera at yaw 0)
    walls[2].deco = front
    walls[0].deco = side; walls[1].deco = side
    walls = [f for f in walls if f.n != (0, 1, 0)]
    # gable ends (triangles)
    gab = []
    for sx in (1, -1):
        X = sx * Wh / 2
        pts = [(X, H, D / 2), (X, H, -D / 2), (X, R, 0)] if sx > 0 else [(X, H, -D / 2), (X, H, D / 2), (X, R, 0)]
        gab.append(Face(pts, (sx, 0, 0), wall))
    ov = 0.45
    roofs = []
    for sz in (1, -1):
        pts = [(-Wh / 2 - ov, H - 0.2, sz * (D / 2 + ov)), (Wh / 2 + ov, H - 0.2, sz * (D / 2 + ov)), (Wh / 2 + ov, R, 0), (-Wh / 2 - ov, R, 0)]
        if sz < 0:
            pts = [pts[1], pts[0], pts[3], pts[2]]
        n = (0, (D / 2 + ov), sz * (R - H + 0.2))

        def shingles(c, b, sz=sz):
            run = math.hypot(D / 2 + ov, R - H + 0.2)
            for k in range(int(run / 0.3)):
                c.new_path(); c.move_to(0, k * 0.3); c.line_to(Wh + 2 * ov, k * 0.3); c.set_line_width(0.035); col(c, '#000000', 0.25); c.stroke()
                for j in range(int((Wh + 2 * ov) / 0.5)):
                    off = 0.25 if k % 2 else 0
                    c.new_path(); c.move_to(j * 0.5 + off, k * 0.3); c.line_to(j * 0.5 + off, k * 0.3 + 0.3); c.set_line_width(0.02); col(c, '#000000', 0.15); c.stroke()
            if snow > 0:
                c.new_path(); c.rectangle(0, 0, Wh + 2 * ov, run * min(1, snow)); col(c, '#f8f9fa', 0.95); c.fill()
        if sz > 0:
            o, U = (-Wh / 2 - ov, R, 0), (1, 0, 0)
            V = (0, (R - (H - 0.2)), -(D / 2 + ov))
            Vn = math.hypot(*V); V = (0, V[1] / Vn, V[2] / Vn)
        else:
            o, U = (Wh / 2 + ov, R, 0), (-1, 0, 0)
            V = (0, (R - (H - 0.2)), (D / 2 + ov))
            Vn = math.hypot(*V); V = (0, V[1] / Vn, V[2] / Vn)
        roofs.append(Face(pts, n, roof, shingles, o, U, V))
    chim = box_faces(2.0, 2.7, H, R + 0.9, -1.6, -0.9, '#9c6644')
    chim = [f for f in chim]
    allf = walls + gab
    draw_faces(ctx, cam, allf, lw=max(1.5, S * 0.05))
    # draw chimney behind roof if it is on the far slope
    far_chim = cam.facing((0, 0, -1)) < 0
    if far_chim:
        draw_faces(ctx, cam, chim, lw=max(1.5, S * 0.05))
    draw_faces(ctx, cam, roofs, lw=max(1.5, S * 0.05))
    if not far_chim:
        draw_faces(ctx, cam, chim, lw=max(1.5, S * 0.05))
    # chimney smoke
    for k in range(4):
        ph = (t * 0.25 + k * 0.25) % 1.0
        sx, sy = cam.p(2.35 + ph * 1.2, R + 1.0 + ph * 2.0, -1.25)
        fill_ellipse(ctx, sx, sy, S * (0.25 + ph * 0.5), S * (0.2 + ph * 0.4), '#dee2e6', 0.45 * (1 - ph))
    if night and porch_light and cam.facing((0, 0, 1)) > 0:
        lx, ly = cam.p(Wh / 2 * 0 + 0.85, H - 1.85, D / 2)
        radial_glow(ctx, lx, ly, S * 1.8, '#ffd166', 0.55)
    return cam


# ================================================================== APARTMENT BUILDING
def building3d(ctx, x, y, size, yaw, t, floors=6, wall='#a26769', trim='#e9e3d5', pitch=12.0, night=False, snow=0.0, fire_escape=True, water_tower=True, seed=3):
    """Brick apartment block: window grid with sills and lit rooms, entrance with awning and steps,
    fire escape, AC units, cornice, rooftop water tower. size = on-screen width in px at yaw 0."""
    Wb, D = 12.0, 10.0
    fh = 3.0
    H = floors * fh + 0.6
    S = size / Wb
    cam = Cam(x, y, S, yaw, pitch)
    ground_shadow(ctx, cam, -Wb / 2, Wb / 2, -D / 2, D / 2, a=0.45, soft=3.0)
    rng = random.Random(seed)
    lit = [[rng.random() < (0.55 if night else 0.15) for _ in range(12)] for _ in range(floors)]

    def bricks(c, w, h):
        for k in range(int(h / 0.25)):
            c.new_path(); c.move_to(0, k * 0.25); c.line_to(w, k * 0.25); c.set_line_width(0.015); col(c, '#000000', 0.12); c.stroke()

    def grid(c, w, n, entrance):
        bricks(c, w, H)
        ww, wh = 1.1, 1.6
        gap = w / n
        for f in range(floors):
            v = 0.9 + f * fh
            for i in range(n):
                u = gap * i + (gap - ww) / 2
                if entrance and f == floors - 1 and i in (n // 2 - 1, n // 2):
                    continue
                c.new_path(); c.rectangle(u - 0.12, v - 0.12, ww + 0.24, wh + 0.24); col(c, trim); c.fill()
                on = lit[f][i % 12]
                c.new_path(); c.rectangle(u, v, ww, wh); col(c, '#ffd166' if on else ('#1d2d44' if night else '#7aa6c2')); c.fill()
                if not on and not night:
                    c.new_path(); c.move_to(u, v); c.line_to(u + ww * 0.5, v); c.line_to(u, v + wh * 0.6); c.close_path(); col(c, '#ffffff', 0.3); c.fill()
                c.new_path(); c.move_to(u + ww / 2, v); c.line_to(u + ww / 2, v + wh); c.set_line_width(0.06); col(c, trim); c.stroke()
                c.new_path(); c.rectangle(u - 0.2, v + wh + 0.12, ww + 0.4, 0.14); col(c, trim); c.fill()
                if rng.random() < 0.18 and f < floors - 1:   # AC unit
                    c.new_path(); c.rectangle(u + 0.15, v + wh - 0.45, 0.8, 0.45); col(c, '#ced4da'); c.fill()
                    for k in range(4):
                        c.new_path(); c.move_to(u + 0.2, v + wh - 0.4 + k * 0.1); c.line_to(u + 0.9, v + wh - 0.4 + k * 0.1); c.set_line_width(0.02); col(c, '#6c757d'); c.stroke()
        # cornice
        c.new_path(); c.rectangle(-0.1, 0.0, w + 0.2, 0.45); col(c, trim); c.fill()
        for k in range(int(w / 0.5)):
            c.new_path(); c.rectangle(k * 0.5 + 0.1, 0.45, 0.25, 0.18); col(c, trim); c.fill()
        if entrance:
            u0 = w / 2 - 1.1
            c.new_path(); c.rectangle(u0, H - 2.6, 2.2, 2.6); col(c, '#3d2b1f'); c.fill()
            c.new_path(); c.rectangle(u0 + 0.15, H - 2.45, 0.85, 2.3); col(c, '#6f9bb5'); c.fill()
            c.new_path(); c.rectangle(u0 + 1.2, H - 2.45, 0.85, 2.3); col(c, '#6f9bb5'); c.fill()
            c.new_path(); c.move_to(u0 - 0.5, H - 2.8); c.line_to(u0 + 2.7, H - 2.8); c.line_to(u0 + 2.4, H - 3.4); c.line_to(u0 - 0.2, H - 3.4); c.close_path(); col(c, '#2a9d8f'); c.fill()
            c.new_path(); c.rectangle(u0 - 0.3, H - 0.25, 2.8, 0.25); col(c, '#adb5bd'); c.fill()
            c.save(); c.set_source_rgb(1, 1, 1); c.select_font_face('Sans', 0, 1); c.set_font_size(0.35); c.move_to(u0 + 0.55, H - 3.0); c.show_text('1 4 0'); c.restore()
            if fire_escape:
                fx = w * 0.12
                for f in range(1, floors):
                    v = f * fh + 2.6
                    c.new_path(); c.rectangle(fx - 0.2, v, 2.4, 0.08); col(c, '#212529'); c.fill()
                    for k in range(9):
                        c.new_path(); c.move_to(fx - 0.2 + k * 0.3, v); c.line_to(fx - 0.2 + k * 0.3, v - 0.9); c.set_line_width(0.04); col(c, '#212529'); c.stroke()
                    c.new_path(); c.move_to(fx - 0.2, v - 0.9); c.line_to(fx + 2.2, v - 0.9); c.set_line_width(0.05); col(c, '#212529'); c.stroke()
                    if f < floors - 1:
                        c.new_path(); c.move_to(fx + (0.2 if f % 2 else 1.8), v); c.line_to(fx + (1.8 if f % 2 else 0.2), v + fh); c.set_line_width(0.07); col(c, '#212529'); c.stroke()
        if snow > 0:
            c.new_path(); c.rectangle(-0.1, -0.12, w + 0.2, 0.16); col(c, '#f8f9fa'); c.fill()

    faces = box_faces(-Wb / 2, Wb / 2, 0, H, -D / 2, D / 2, wall,
                      {'left': lambda c, b: grid(c, Wb, 6, True), 'front': lambda c, b: grid(c, D, 5, False),
                       'back': lambda c, b: grid(c, D, 5, False), 'right': lambda c, b: grid(c, Wb, 6, False)})
    faces[4].c = '#6c757d'
    draw_faces(ctx, cam, faces, lw=max(1.5, S * 0.05))
    if water_tower:
        # wooden water tower on legs (10-sided prism)
        cx0, cz0, rr, y0 = 2.5, -1.5, 1.3, H + 1.4
        for k in range(4):
            a = k * math.pi / 2 + math.pi / 4
            p0 = cam.p(cx0 + math.cos(a) * rr * 0.8, H, cz0 + math.sin(a) * rr * 0.8)
            p1 = cam.p(cx0 + math.cos(a) * rr * 0.8, y0, cz0 + math.sin(a) * rr * 0.8)
            line(ctx, p0[0], p0[1], p1[0], p1[1], max(2, S * 0.08), '#343a40')
        n = 12
        sides = []
        for k in range(n):
            a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
            am = (a0 + a1) / 2
            pts = [(cx0 + math.cos(a0) * rr, y0, cz0 + math.sin(a0) * rr), (cx0 + math.cos(a1) * rr, y0, cz0 + math.sin(a1) * rr),
                   (cx0 + math.cos(a1) * rr, y0 + 2.4, cz0 + math.sin(a1) * rr), (cx0 + math.cos(a0) * rr, y0 + 2.4, cz0 + math.sin(a0) * rr)]
            sides.append(Face(pts, (math.cos(am), 0, math.sin(am)), '#8b5e3c'))
        draw_faces(ctx, cam, sides, lw=max(1, S * 0.03))
        cone = []
        for k in range(n):
            a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
            am = (a0 + a1) / 2
            pts = [(cx0 + math.cos(a0) * rr * 1.08, y0 + 2.4, cz0 + math.sin(a0) * rr * 1.08), (cx0 + math.cos(a1) * rr * 1.08, y0 + 2.4, cz0 + math.sin(a1) * rr * 1.08), (cx0, y0 + 3.4, cz0)]
            cone.append(Face(pts, (math.cos(am), 0.8, math.sin(am)), '#5c4033' if snow <= 0 else '#f1f3f5'))
        draw_faces(ctx, cam, cone, lw=max(1, S * 0.03))
        for hh in (0.6, 1.8):
            pts = [cam.p(cx0 + math.cos(2 * math.pi * k / 24) * rr * 1.01, y0 + hh, cz0 + math.sin(2 * math.pi * k / 24) * rr * 1.01) for k in range(25)
                   if cam.facing((math.cos(2 * math.pi * k / 24), 0, math.sin(2 * math.pi * k / 24))) > 0]
            if len(pts) > 1:
                ctx.new_path(); ctx.move_to(*pts[0])
                for q in pts[1:]:
                    ctx.line_to(*q)
                ctx.set_line_width(max(1.5, S * 0.05)); col(ctx, '#343a40'); ctx.stroke()
    return cam


# ================================================================== STREET + SIGNS
def street(ctx, t, horizon=900, vx=540, bottom=None, width_bottom=1500, lanes=2, crosswalk=True, wet=0.0, snow=0.0, night=False):
    """Perspective street from the bottom of the frame to a vanishing point (vx, horizon):
    asphalt with texture and cracks, dashed centre line, edge lines, curbs, sidewalks with slab joints,
    a crosswalk, manhole cover, and wet reflections or snow when the weather calls for it."""
    bottom = bottom or H
    half = width_bottom / 2

    def at(f, side):   # f: 0 at the bottom, 1 at the horizon; side -1..1 across the road
        y = bottom + (horizon - bottom) * f
        w = half * (1 - f) ** 1.0
        return vx + (540 - vx) * (1 - f) + side * w, y
    # ground beyond the curbs (lots, yards) so nothing floats over black
    vgrad(ctx, 0, horizon, W, bottom - horizon, [(0, '#8d8a83' if snow < 0.5 else '#e9ecef'), (1, '#6b675f' if snow < 0.5 else '#dee2e6')])
    if night:
        rect(ctx, 0, horizon, W, bottom - horizon, '#0b132b', 0.45)
    # sidewalks
    for s_ in (-1, 1):
        pts = [at(0, s_ * 1.0), at(0, s_ * 1.55), at(0.98, s_ * 1.55), at(0.98, s_ * 1.0)]
        poly(ctx, pts, '#d6d3cc' if snow < 0.5 else '#f1f3f5')
        for k in range(1, 18):
            f = 1 - (1 - k / 18) ** 1.6
            a, b = at(f, s_ * 1.0), at(f, s_ * 1.55)
            line(ctx, a[0], a[1], b[0], b[1], max(1, 3 * (1 - f)), '#a8a49c', 0.7)
        a, b, c_, d_ = at(0, s_ * 1.0), at(0.98, s_ * 1.0), at(0.98, s_ * 1.04), at(0, s_ * 1.04)
        poly(ctx, [a, b, c_, d_], '#9e9a92')   # curb
    # asphalt
    g = cairo.LinearGradient(0, horizon, 0, bottom)
    g.add_color_stop_rgb(0, 0.30, 0.31, 0.34); g.add_color_stop_rgb(1, 0.17, 0.18, 0.20)
    pts = [at(0, -1.0), at(0, 1.0), at(0.98, 1.0), at(0.98, -1.0)]
    ctx.new_path(); ctx.move_to(*pts[0])
    for q in pts[1:]:
        ctx.line_to(*q)
    ctx.close_path(); ctx.set_source(g); ctx.fill()
    rng = random.Random(11)
    for k in range(220):   # aggregate texture
        f = rng.random() ** 1.6 * 0.95
        sx = rng.uniform(-0.95, 0.95)
        px, py = at(f, sx)
        fill_ellipse(ctx, px, py, 2.2 * (1 - f) + 0.3, 1.2 * (1 - f) + 0.2, rng.choice(['#3d3f44', '#26282c', '#4a4c51']), 0.8)
    for k in range(5):     # cracks
        f0 = rng.uniform(0.05, 0.5); s0 = rng.uniform(-0.8, 0.8)
        x0, y0 = at(f0, s0)
        ctx.new_path(); ctx.move_to(x0, y0)
        for j in range(5):
            x0 += rng.uniform(-18, 18) * (1 - f0); y0 += rng.uniform(4, 14) * (1 - f0)
            ctx.line_to(x0, y0)
        ctx.set_line_width(2 * (1 - f0) + 0.5); col(ctx, '#111214', 0.7); ctx.stroke()
    # edge lines
    for s_ in (-0.93, 0.93):
        a, b = at(0, s_), at(0.98, s_)
        poly(ctx, [a, b, (b[0] + 1, b[1]), (a[0] + 10 * (1 if s_ > 0 else -1), a[1])], '#f1f3f5', 0.85)
    # dashed centre line (moves when driving)
    off = (t * 0.35) % 1.0
    for k in range(14):
        f0 = 1 - max(0.0, 1 - (k + off) / 14) ** 1.5
        f1 = 1 - max(0.0, 1 - (k + off + 0.45) / 14) ** 1.5
        if f1 > 0.97:
            continue
        a0, a1 = at(f0, -0.018), at(f0, 0.018)
        b0, b1 = at(f1, -0.018), at(f1, 0.018)
        poly(ctx, [a0, a1, b1, b0], '#ffbe0b', 0.95)
    if crosswalk:
        for k in range(9):
            s0 = -0.9 + k * 0.2
            poly(ctx, [at(0.18, s0), at(0.18, s0 + 0.11), at(0.26, s0 + 0.11), at(0.26, s0)], '#f8f9fa', 0.9)
    mx, my = at(0.38, 0.45)
    fill_ellipse(ctx, mx, my, 34, 11, '#2b2d31'); fill_ellipse(ctx, mx, my, 28, 8.5, '#45474c')
    for k in range(-2, 3):
        line(ctx, mx - 22, my + k * 3, mx + 22, my + k * 3, 1.5, '#2b2d31', 0.8)
    if wet > 0:
        for k in range(6):   # puddles with reflections
            f = rng.uniform(0.05, 0.6); s0 = rng.uniform(-0.8, 0.8)
            px, py = at(f, s0)
            fill_ellipse(ctx, px, py, 90 * (1 - f), 16 * (1 - f), '#8fb8de', 0.25 * wet)
            line(ctx, px - 40 * (1 - f), py, px + 40 * (1 - f), py, 2, '#ffffff', 0.35 * wet)
        g = cairo.LinearGradient(0, horizon, 0, bottom)
        g.add_color_stop_rgba(0, 1, 1, 1, 0.0); g.add_color_stop_rgba(1, 0.7, 0.85, 1, 0.12 * wet)
        ctx.new_path(); ctx.move_to(*pts[0])
        for q in pts[1:]:
            ctx.line_to(*q)
        ctx.close_path(); ctx.set_source(g); ctx.fill()
    if snow > 0:
        for s_ in (-1, 1):
            poly(ctx, [at(0, s_ * 0.93), at(0, s_ * 1.0), at(0.98, s_ * 1.0), at(0.98, s_ * 0.93)], '#f8f9fa', 0.9 * snow)
        rng2 = random.Random(5)
        for k in range(60):
            f = rng2.random() ** 1.5 * 0.9; px, py = at(f, rng2.uniform(-0.9, 0.9))
            fill_ellipse(ctx, px, py, 20 * (1 - f) + 2, 5 * (1 - f) + 1, '#ffffff', 0.5 * snow)
    return at


def street_sign(ctx, x, y, h, yaw, names=('MAIN ST', '1ST AVE'), pitch=10.0, t=0.0):
    """Corner street-name sign: pole with two crossed blades that turn with the camera angle."""
    S = h / 3.2
    cam = Cam(x, y, S, yaw, pitch)
    ground_shadow(ctx, cam, -0.1, 0.1, -0.1, 0.1, a=0.3, soft=0.8)
    pole = box_faces(-0.05, 0.05, 0, 3.0, -0.05, 0.05, '#4a4e54')
    draw_faces(ctx, cam, pole, lw=1.2)
    blades = []
    for k, (nm, ang) in enumerate(((names[0], 0.0), (names[1], 90.0))):
        yy = 2.85 - k * 0.32
        a = math.radians(ang)
        ux, uz = math.cos(a), math.sin(a)
        nx, nz = -uz, ux
        L = 1.4

        def deco(c, b, nm=nm, L=L):
            c.new_path(); c.rectangle(0.03, 0.03, L - 0.06, 0.22); c.set_line_width(0.02); col(c, '#ffffff'); c.stroke()
            c.save(); c.set_source_rgb(1, 1, 1); c.select_font_face('Sans', 0, 1); c.set_font_size(0.16)
            ext = c.text_extents(nm); c.move_to(L / 2 - ext.width / 2 - ext.x_bearing, 0.2); c.show_text(nm); c.restore()
        p = lambda s, v, d: (ux * s + nx * d, v, uz * s + nz * d)
        for sd in (1, -1):
            d = 0.012 * sd
            if sd > 0:
                pts = [p(-L / 2, yy - 0.28, d), p(L / 2, yy - 0.28, d), p(L / 2, yy, d), p(-L / 2, yy, d)]
                o, U = p(-L / 2, yy, d), (ux, 0, uz)
            else:
                pts = [p(L / 2, yy - 0.28, d), p(-L / 2, yy - 0.28, d), p(-L / 2, yy, d), p(L / 2, yy, d)]
                o, U = p(L / 2, yy, d), (-ux, 0, -uz)
            blades.append(Face(pts, (nx * sd, 0, nz * sd), '#1b7f3b', deco, o, U, (0, 1, 0)))
    draw_faces(ctx, cam, blades, lw=1.2)
    return cam


def stop_sign(ctx, x, y, h, yaw, pitch=8.0):
    S = h / 2.6
    cam = Cam(x, y, S, yaw, pitch)
    ground_shadow(ctx, cam, -0.06, 0.06, -0.06, 0.06, a=0.3, soft=0.7)
    draw_faces(ctx, cam, box_faces(-0.04, 0.04, 0, 2.1, -0.04, 0.04, '#6c757d'), lw=1.0)
    face_vis = cam.facing((0, 0, 1)) > 0
    pts = [(0.38 * math.cos(math.pi / 8 + k * math.pi / 4), 2.25 + 0.38 * math.sin(math.pi / 8 + k * math.pi / 4), 0.05) for k in range(8)]
    _poly3(ctx, cam, pts, '#c1121f' if face_vis else '#adb5bd', lw=1.5)
    if face_vis:
        inner = [(0.33 * math.cos(math.pi / 8 + k * math.pi / 4), 2.25 + 0.33 * math.sin(math.pi / 8 + k * math.pi / 4), 0.051) for k in range(8)]
        sp = [cam.p(*q) for q in inner]
        ctx.new_path(); ctx.move_to(*sp[0])
        for q in sp[1:]:
            ctx.line_to(*q)
        ctx.close_path(); ctx.set_line_width(max(1, S * 0.02)); col(ctx, '#ffffff'); ctx.stroke()
        ctx.save(); ctx.transform(cam.face_matrix((-0.3, 2.37, 0.052), (1, 0, 0), (0, 1, 0)))
        ctx.set_source_rgb(1, 1, 1); ctx.select_font_face('Sans', 0, 1); ctx.set_font_size(0.2); ctx.move_to(0.02, 0.19); ctx.show_text('STOP'); ctx.restore()


def traffic_light(ctx, x, y, h, yaw, t, pitch=8.0, phase=0.0):
    S = h / 4.2
    cam = Cam(x, y, S, yaw, pitch)
    ground_shadow(ctx, cam, -0.08, 0.08, -0.08, 0.08, a=0.3, soft=0.9)
    draw_faces(ctx, cam, box_faces(-0.07, 0.07, 0, 3.0, -0.07, 0.07, '#343a40'), lw=1.0)
    head = box_faces(-0.22, 0.22, 3.0, 4.2, -0.18, 0.18, '#212529')
    draw_faces(ctx, cam, head, lw=1.2)
    state = int((t + phase) / 3.0) % 3
    if cam.facing((0, 0, 1)) > 0:
        for k, c_ in enumerate(('#ff3b30', '#ffcc00', '#34c759')):
            on = (2 - k) == state
            px, py = cam.p(0, 3.95 - k * 0.37, 0.19)
            fill_ellipse(ctx, px, py, S * 0.13, S * 0.13, c_ if on else _mix(c_, 0.3))
            if on:
                radial_glow(ctx, px, py, S * 0.6, c_, 0.55)


def street_lamp(ctx, x, y, h, t, on=True):
    line(ctx, x, y, x, y - h, max(4, h * 0.03), '#343a40')
    line(ctx, x, y - h, x + h * 0.22, y - h * 0.98, max(3, h * 0.025), '#343a40')
    fill_rrect(ctx, x + h * 0.16, y - h * 0.99, h * 0.14, h * 0.05, 4, '#212529')
    if on:
        lx, ly = x + h * 0.23, y - h * 0.94
        radial_glow(ctx, lx, ly, h * 0.35, '#ffd27a', 0.75)
        ctx.new_path(); ctx.move_to(lx - h * 0.05, ly); ctx.line_to(lx + h * 0.05, ly); ctx.line_to(lx + h * 0.3, y); ctx.line_to(lx - h * 0.3, y); ctx.close_path()
        g = cairo.LinearGradient(0, ly, 0, y)
        g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.28); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0.0)
        ctx.set_source(g); ctx.fill()
        fill_ellipse(ctx, lx, y, h * 0.32, h * 0.05, '#ffd27a', 0.18)


# ================================================================== WEATHER, LIGHT, SHADOW
def sky(ctx, t, kind='day', y1=None):
    """Sky gradient for day / sunset / night / overcast / storm, with sun or moon and drifting clouds."""
    y1 = y1 or H
    stops = {
        'day': [(0, '#5aa9e6'), (0.7, '#a9d6f5'), (1, '#e3f2fd')],
        'sunset': [(0, '#3a0ca3'), (0.45, '#f72585'), (0.8, '#ff9e00'), (1, '#ffd166')],
        'night': [(0, '#03045e'), (0.7, '#0b132b'), (1, '#1c2541')],
        'overcast': [(0, '#8d99ae'), (1, '#dee2e6')],
        'storm': [(0, '#22223b'), (0.6, '#4a4e69'), (1, '#6c757d')],
        'snow': [(0, '#adb5bd'), (1, '#e9ecef')],
    }[kind]
    vgrad(ctx, 0, 0, W, y1, stops)
    rng = random.Random(9)
    if kind == 'day':
        radial_glow(ctx, 820, 330, 260, '#fff3b0', 0.55); fill_ellipse(ctx, 820, 330, 60, 60, '#fff8d6')
    elif kind == 'sunset':
        radial_glow(ctx, 540, y1 - 60, 420, '#ffd166', 0.7); fill_ellipse(ctx, 540, y1 - 40, 110, 110, '#ffe8a3', 0.95)
    elif kind == 'night':
        for k in range(70):
            sx, sy = rng.uniform(0, W), rng.uniform(0, y1 * 0.7)
            fill_ellipse(ctx, sx, sy, 1.6, 1.6, '#ffffff', 0.4 + 0.5 * abs(math.sin(t * 2 + k)))
        fill_ellipse(ctx, 800, 360, 55, 55, '#f8f9fa'); fill_ellipse(ctx, 822, 348, 50, 50, '#0b132b')
        radial_glow(ctx, 800, 360, 160, '#e0e1dd', 0.25)
    n = {'day': 4, 'sunset': 3, 'night': 2, 'overcast': 9, 'storm': 10, 'snow': 8}[kind]
    cc = {'day': '#ffffff', 'sunset': '#ffb4a2', 'night': '#3a506b', 'overcast': '#ced4da', 'storm': '#3d405b', 'snow': '#dee2e6'}[kind]
    for k in range(n):
        cx = (rng.uniform(0, W + 400) + t * rng.uniform(8, 20)) % (W + 400) - 200
        cy = rng.uniform(250, y1 * 0.55)
        s = rng.uniform(0.7, 1.4)
        for j in range(5):
            fill_ellipse(ctx, cx + (j - 2) * 55 * s, cy - (0 if j in (0, 4) else 25 * s), 70 * s, 45 * s, _mix(cc, 0.82), 0.9)
        for j in range(5):
            fill_ellipse(ctx, cx + (j - 2) * 55 * s, cy - 8 - (0 if j in (0, 4) else 25 * s), 66 * s, 40 * s, cc, 0.95)


def rain(ctx, t, amount=1.0, wind=0.25, ground=None, seed=2, color='#cfe8ff'):
    """Natural rain: three depth layers of streaks (far = thin/faint/slow), splashes and ripples on the ground."""
    ground = ground or H
    rng = random.Random(seed)
    for layer, (n, ln, lw, a, sp) in enumerate(((140, 26, 1.2, 0.25, 900), (90, 44, 1.8, 0.4, 1300), (40, 70, 2.6, 0.55, 1800))):
        for k in range(int(n * amount)):
            x0 = rng.uniform(-200, W + 200); ph = rng.random()
            y = (ph * (ground + 200) + t * sp) % (ground + 200) - 200
            x = x0 + wind * y
            line(ctx, x, y, x - wind * ln, y - ln, lw, color, a)
    for k in range(int(30 * amount)):
        x = rng.uniform(0, W); ph = (t * 2.5 + rng.random()) % 1.0
        gy = ground - rng.uniform(0, ground * 0.25)
        ctx.new_path(); ctx.save(); ctx.translate(x, gy); ctx.scale(1, 0.3); ctx.arc(0, 0, 6 + ph * 26, 0, 2 * math.pi); ctx.restore()
        ctx.set_line_width(1.5); col(ctx, color, 0.5 * (1 - ph)); ctx.stroke()
        if ph < 0.3:
            for j in (-1, 1):
                line(ctx, x, gy, x + j * 8 * ph * 3, gy - 10 * ph * 3, 1.5, color, 0.6)
    vgrad(ctx, 0, 0, W, H, [(0, '#8d99ae'), (1, '#8d99ae')]) if False else None
    rect(ctx, 0, 0, W, H, '#5c677d', 0.12 * amount)   # rain haze


def snowfall(ctx, t, amount=1.0, wind=0.15, seed=4):
    """Natural snow: three layers of flakes drifting and swaying, near flakes larger and slightly blurred."""
    rng = random.Random(seed)
    for layer, (n, r, a, sp) in enumerate(((120, 2.0, 0.55, 40), (70, 3.6, 0.75, 70), (30, 6.5, 0.85, 110))):
        for k in range(int(n * amount)):
            x0 = rng.uniform(0, W); ph = rng.random(); sw = rng.uniform(10, 40)
            y = (ph * (H + 40) + t * sp) % (H + 40) - 20
            x = (x0 + math.sin(t * 1.3 + k) * sw + wind * y) % W
            if layer == 2:
                radial_glow(ctx, x, y, r * 2.2, '#ffffff', 0.35)
            fill_ellipse(ctx, x, y, r, r, '#ffffff', a)
    rect(ctx, 0, 0, W, H, '#e9ecef', 0.06 * amount)


def fog(ctx, t, amount=1.0, y0=700, y1=1500):
    for k in range(6):
        y = y0 + (y1 - y0) * k / 6
        x = (t * 20 * (1 + k * 0.3)) % (W * 2) - W
        for j in range(3):
            fill_ellipse(ctx, x + j * W, y, W * 0.7, 90, '#e9ecef', 0.10 * amount)


def lightning(ctx, t, every=5.0, seed=6):
    ph = t % every
    if ph < 0.18:
        rect(ctx, 0, 0, W, H, '#ffffff', 0.35 * (1 - ph / 0.18))
        rng = random.Random(int(t / every) + seed)
        x, y = rng.uniform(200, 880), 240
        ctx.new_path(); ctx.move_to(x, y)
        while y < 900:
            x += rng.uniform(-60, 60); y += rng.uniform(40, 90); ctx.line_to(x, y)
        ctx.set_line_width(5); col(ctx, '#ffffff', 0.9); ctx.stroke()


def light_rays(ctx, t, x=860, y=260, n=7, c='#fff3b0', a=0.10):
    for k in range(n):
        ang = math.radians(100 + k * 12 + 2 * math.sin(t * 0.5 + k))
        ctx.new_path(); ctx.move_to(x, y)
        ctx.line_to(x + math.cos(ang) * 2200, y + math.sin(ang) * 2200)
        ctx.line_to(x + math.cos(ang + 0.05) * 2200, y + math.sin(ang + 0.05) * 2200)
        ctx.close_path(); col(ctx, c, a); ctx.fill()


def color_grade(ctx, kind='day'):
    """Final light pass: warm day, golden sunset, cool night, grey storm/rain, bright snow."""
    tint = {'day': ('#fff3c4', 0.06), 'sunset': ('#ff9e00', 0.12), 'night': ('#1d3557', 0.22),
            'rain': ('#5c677d', 0.14), 'storm': ('#22223b', 0.2), 'snow': ('#e3f2fd', 0.08), 'overcast': ('#8d99ae', 0.1)}[kind]
    rect(ctx, 0, 0, W, H, tint[0], tint[1])
