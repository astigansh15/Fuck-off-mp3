import cairo, sys
import engine as B
import pinoy_cast as PC
OUT = sys.argv[1]
W, H = 2500, 1500
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
B.vgrad(c, 0, 0, W, H, [(0, '#1d2b53'), (1, '#0b1020')])
B.text(c, 'ANDINGTV  •  BAGONG CAST (draft)', 60, 80, 60, '#ffd60a', align='left')
rows = [('MIKEE','Mikee Quintos • PBB','happy'),('JEO','Jeo Ong • PBB','happy'),('KIM','Kim Chiu','happy')]
for k, (key, lab, ex) in enumerate(rows):
    P, O = PC.PINOY[key]
    x = 260 + k * 495
    B.draw_person(c, P, O, x, 1250, 980, 'front', 1.0, 'stand', ex)
    B.text(c, key if key != 'SHI' else 'SHI', x, 1320, 40, '#ffd60a'); B.text(c, lab, x, 1370, 26, '#ffffff')
s.write_to_png(OUT)
