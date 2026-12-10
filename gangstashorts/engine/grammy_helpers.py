def trophy(ctx, x, y, s, t, glow=True):
    """Generic gold award trophy (original design, not a real award statue)."""
    if glow:
        radial_glow(ctx, x, y - s * 0.6, s * 1.4, '#ffe066', 0.35 + 0.1 * math.sin(t * 3))
    fill_rrect(ctx, x - s * 0.45, y - s * 0.12, s * 0.9, s * 0.22, s * 0.05, '#3d2b1f')
    rect(ctx, x - s * 0.08, y - s * 0.55, s * 0.16, s * 0.45, '#d4a017')
    ctx.new_path()
    ctx.move_to(x - s * 0.42, y - s * 1.15)
    ctx.curve_to(x - s * 0.42, y - s * 0.6, x + s * 0.42, y - s * 0.6, x + s * 0.42, y - s * 1.15)
    ctx.close_path()
    col(ctx, '#ffb703')
    ctx.fill()
    for sx in (-1, 1):
        ctx.arc(x + sx * s * 0.47, y - s * 0.95, s * 0.14, 0, 2 * PI)
        ctx.set_line_width(s * 0.05)
        col(ctx, '#d4a017')
        ctx.stroke()
    fill_ellipse(ctx, x - s * 0.15, y - s * 1.0, s * 0.06, s * 0.12, '#fff3c4', 0.8)
    star(ctx, x, y - s * 1.35, s * 0.18, s * 0.08, 5, t * 0.5, '#ffe066')


def tv_set(ctx, x, y, w, h, t, live=True, screen=None):
    fill_rrect(ctx, x - w / 2, y - h / 2, w, h, 24, '#5a3a22')
    fill_rrect(ctx, x - w / 2 + 26, y - h / 2 + 26, w - 52, h - 52, 18, screen or '#0b132b')
    for k in range(int((h - 52) / 8)):
        line(ctx, x - w / 2 + 30, y - h / 2 + 30 + k * 8, x + w / 2 - 30, y - h / 2 + 30 + k * 8, 1, '#ffffff', 0.04)
    line(ctx, x - 60, y - h / 2, x - 120, y - h / 2 - 90, 4, '#888')
    line(ctx, x + 60, y - h / 2, x + 120, y - h / 2 - 90, 4, '#888')
    if live:
        fill_rrect(ctx, x + w / 2 - 170, y - h / 2 + 40, 120, 44, 8, '#e63946' if int(t * 2) % 2 else '#7a1c24')
        text(ctx, 'LIVE', x + w / 2 - 110, y - h / 2 + 62, 28, '#ffffff')


def big_x(ctx, x, y, s, t, appear):
    p = ease_out_back(clamp((t - appear) / 0.35))
    if p <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(p, p)
    for sg in (1, -1):
        ctx.save()
        ctx.rotate(sg * 0.78)
        fill_rrect(ctx, -s, -s * 0.2, s * 2, s * 0.4, s * 0.1, '#e63946')
        ctx.restore()
    ctx.restore()


