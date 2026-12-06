# Reinstall the readable font library (engine/fonts_catalog.py) into ~/.fonts/gf, then run: fc-cache -f
import re, os, json, urllib.request, urllib.parse
CAT = {
 'sans': ['Roboto','Open Sans','Lato','Montserrat','Poppins','Nunito','Nunito Sans','Source Sans 3','Raleway','Work Sans','Noto Sans',
          'Ubuntu','Fira Sans','PT Sans','Mulish','Rubik','Manrope','DM Sans','Outfit','Plus Jakarta Sans','Lexend','Atkinson Hyperlegible',
          'Barlow','Archivo','Josefin Sans','Quicksand','Karla','Figtree','Urbanist','Sora','Space Grotesk','Red Hat Display','IBM Plex Sans',
          'Cabin','Heebo','Exo 2','Titillium Web','Asap','Hind','Signika','Varela Round','Comfortaa','Kanit','Baloo 2','Fredoka','Comic Neue'],
 'condensed': ['Oswald','Barlow Condensed','Fjalla One','Teko','Saira Condensed','Archivo Narrow','Roboto Condensed','PT Sans Narrow','Antonio','League Gothic'],
 'serif': ['Merriweather','Lora','Playfair Display','PT Serif','Noto Serif','Libre Baskerville','EB Garamond','Crimson Text','Source Serif 4',
           'Roboto Slab','Zilla Slab','Bitter','Arvo','Domine','DM Serif Display','Abril Fatface','Cormorant Garamond','Alfa Slab One','Libre Bodoni'],
 'display': ['Archivo Black','Lilita One','Luckiest Guy','Bungee','Passion One','Righteous','Russo One','Titan One','Carter One','Chewy',
             'Bowlby One SC','Days One','Knewave','Bebas Neue','Anton','Bangers','Black Ops One','Staatliches','Rubik Mono One','Paytone One',
             'Concert One','Changa One','Bungee Shade','Sedgwick Ave','Sedgwick Ave Display','Lobster','Pacifico','Shrikhand','Racing Sans One','Squada One'],
 'handwritten': ['Caveat','Kalam','Patrick Hand','Indie Flower','Shadows Into Light','Gochi Hand','Amatic SC','Permanent Marker','Dancing Script',
                 'Satisfy','Sniglet','Bubblegum Sans','Architects Daughter','Gloria Hallelujah','Covered By Your Grace','Nanum Pen Script'],
 'mono': ['Roboto Mono','Source Code Pro','Fira Code','Space Mono','IBM Plex Mono','Inconsolata','JetBrains Mono'],
}
UA = 'Wget/1.12'
out, got = '/root/.fonts/gf', {}
def css(q):
    r = urllib.request.Request('https://fonts.googleapis.com/css2?family=' + q, headers={'User-Agent': UA})
    return urllib.request.urlopen(r, timeout=30).read().decode()
for cat, fams in CAT.items():
    for f in fams:
        q = urllib.parse.quote(f).replace('%20', '+')
        t = None
        for spec in (':wght@400;700;900', ':wght@400;700', ''):
            try:
                t = css(q + spec); break
            except Exception:
                pass
        if not t:
            print('MISS', f); continue
        n = 0
        for blk in re.findall(r'@font-face\s*{[^}]*}', t):
            w = re.search(r'font-weight:\s*(\d+)', blk).group(1); u = re.search(r'url\((https://[^)]+\.ttf)\)', blk)
            if not u or 'font-style: italic' in blk:
                continue
            dst = os.path.join(out, f.replace(' ', '') + '-' + w + '.ttf')
            if not os.path.exists(dst):
                urllib.request.urlretrieve(u.group(1), dst)
            n += 1
        got.setdefault(cat, []).append(f) if n else print('NOTTF', f)
pass
print({k: len(v) for k, v in got.items()}, sum(len(v) for v in got.values()))
