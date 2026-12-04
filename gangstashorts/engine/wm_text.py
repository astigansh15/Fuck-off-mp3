"""Animated text watermark: 'gangstashorts' in lowercase, decent opacity
(~70-80%) with colours cycling smoothly through the full hue wheel (seamless 6 s loop) + dark outline for readability.
usage: python3 wm_text.py <out_dir> [width height font]   -> wm_text.mov (qtrle RGBA)"""
import sys, os, math, colorsys, subprocess
import cairo
OUT = sys.argv[1]
W, H = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (300, 46)
FS = float(sys.argv[4]) if len(sys.argv) > 4 else 24
FPS, DUR = 30, 6.0
TXT, TRACK = 'gangstashorts', FS * 0.06


def draw(ctx, t):
    a = 0.55 + 0.05 * math.sin(2 * math.pi * t / DUR)
    ctx.select_font_face('Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(FS)
    adv = [ctx.text_extents(ch).x_advance for ch in TXT]
    tw = sum(adv) + TRACK * (len(TXT) - 1)
    x0, y = 6, H / 2 + FS * 0.36
    x = x0
    ctx.new_path()
    for ch, ad in zip(TXT, adv):
        ctx.move_to(x, y); ctx.text_path(ch); x += ad + TRACK
    path = ctx.copy_path()
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_rgba(0, 0, 0, a * 0.6); ctx.set_line_width(FS * 0.24); ctx.stroke()
    # colour wave: hue moves along the word and around the wheel over the loop
    g = cairo.LinearGradient(x0, 0, x0 + tw, 0)
    for k in range(7):
        f = k / 6
        r, gg, b = colorsys.hsv_to_rgb((t / DUR + f * 0.35) % 1, 0.8, 1.0)
        g.add_color_stop_rgba(f, r, gg, b, a)
    ctx.append_path(path); ctx.set_source(g); ctx.fill()


p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS),
                      '-i', '-', '-c:v', 'qtrle', os.path.join(OUT, 'wm_text.mov')], stdin=subprocess.PIPE)
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
for f in range(int(DUR * FPS)):
    ctx.save(); ctx.set_operator(cairo.OPERATOR_CLEAR); ctx.paint(); ctx.restore()
    draw(ctx, f / FPS); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    if f in (0, 60, 120):
        surf.write_to_png(os.path.join(OUT, f'wm_text_f{f}.png'))
p.stdin.close(); p.wait(); print('ok')
