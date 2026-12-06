import cairo, sys, math, random
import engine as B
ns = {k: getattr(B, k) for k in dir(B) if not k.startswith('__')}
ns.update(math=math, random=random, PI=math.pi, W=1080, H_FRONT=380)
exec(open('pets.py').read(), ns)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 2400, 1000); c = cairo.Context(s)
B.vgrad(c, 0, 0, 2400, 1000, [(0, '#2a9d8f'), (1, '#264653')])
B.text(c, 'ANDINGTV PETS', 1200, 60, 54, '#ffd60a')
names = list(ns['PET_CAST'])
for i, n in enumerate(names):
    x = 220 + i * 390
    ns['draw_pet'](c, n, x, 420, 2.6, 1, 0.3, 'walk')
    ns['draw_pet'](c, n, x, 820, 2.6, 1, 0.3, 'sit' if i % 3 != 1 else ('jump' if i < 3 else 'sleep'))
    ns['_pet_tag'](c, n, x, 860, 1.6)
s.write_to_png(sys.argv[1])
