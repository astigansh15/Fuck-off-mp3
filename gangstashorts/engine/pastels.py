"""Pastel colour library (user rule 2026-12-06): every kind of pastel colour + ready combinations.

PASTELS      named pastel colours by family
COMBOS       named 4-5 colour combinations (outfits, sets, bubbles, thumbnails)
INK          dark text colours that stay readable on any pastel (text on pastel is NEVER white)
pastel_outfit(O, name, combo=None)  -> outfit recoloured in a pastel combo (uniforms untouched)
ink_for(hex) -> readable text colour for that background
"""
import random

PASTELS = {
    'pink':     {'baby pink': '#f8c8dc', 'blush': '#f4c2c2', 'cotton candy': '#ffbcd9', 'rose quartz': '#f7cac9',
                 'bubblegum': '#ffc1e3', 'ballet slipper': '#f9d5e5', 'strawberry milk': '#fbcfe8'},
    'red':      {'pastel red': '#ff9e9e', 'salmon': '#ffb3a7', 'watermelon': '#ffadad', 'coral': '#ffb5a7'},
    'orange':   {'peach': '#ffd8b1', 'apricot': '#fbceb1', 'cantaloupe': '#ffc89a', 'creamsicle': '#ffd3a5', 'papaya': '#ffe0c2'},
    'yellow':   {'butter': '#fff1a8', 'lemon chiffon': '#fffacd', 'banana': '#fdf2a0', 'vanilla': '#f3e5ab', 'buttercup': '#fbe7a1'},
    'green':    {'mint': '#b5ead7', 'pistachio': '#c7f0bd', 'sage': '#c8d5b9', 'honeydew': '#d8f3dc', 'matcha': '#cfe1b9',
                 'seafoam': '#a8e6cf', 'celadon': '#ace1af'},
    'teal':     {'aqua': '#a0e7e5', 'tiffany': '#b4ece8', 'pastel teal': '#99d5c9', 'glacier': '#c6f1ee'},
    'blue':     {'baby blue': '#bde0fe', 'powder blue': '#b0e0e6', 'sky': '#a2d2ff', 'periwinkle': '#c3c8f5', 'cornflower': '#aec6ff',
                 'denim mist': '#b8c9e6'},
    'purple':   {'lavender': '#e0bbe4', 'lilac': '#d8b4f8', 'wisteria': '#c9b6e4', 'orchid': '#e4c1f9', 'thistle': '#d8bfd8',
                 'ube': '#cdb4db'},
    'neutral':  {'cream': '#fff8e7', 'oat': '#efe6d8', 'latte': '#e6d5c3', 'mocha mist': '#d9c5b2', 'cloud grey': '#e3e6ea',
                 'dove': '#d6d6d6', 'pearl': '#f5f3f0', 'sand': '#eedbc5'},
}
ALL = {n: c for fam in PASTELS.values() for n, c in fam.items()}

COMBOS = {
    'cotton candy':   ['#ffbcd9', '#bde0fe', '#fff1a8', '#ffffff'],
    'unicorn':        ['#e0bbe4', '#ffbcd9', '#a0e7e5', '#fff1a8', '#c3c8f5'],
    'mint choco':     ['#b5ead7', '#d9c5b2', '#fff8e7', '#8d6e63'],
    'peaches & cream':['#ffd8b1', '#fff8e7', '#f7cac9', '#e6d5c3'],
    'spring garden':  ['#c7f0bd', '#f8c8dc', '#fffacd', '#d8b4f8'],
    'ocean breeze':   ['#a2d2ff', '#a0e7e5', '#b4ece8', '#fff8e7'],
    'sunset sherbet': ['#ffadad', '#ffd6a5', '#fdffb6', '#ffc6ff'],
    'rainbow pastel': ['#ffadad', '#ffd6a5', '#fdffb6', '#caffbf', '#9bf6ff', '#a0c4ff', '#bdb2ff', '#ffc6ff'],
    'lavender field': ['#e0bbe4', '#c9b6e4', '#d8bfd8', '#c8d5b9'],
    'ube halaya':     ['#cdb4db', '#e4c1f9', '#fff8e7', '#f3e5ab'],          # Pinoy dessert colours
    'halo-halo':      ['#cdb4db', '#ffbcd9', '#fff1a8', '#b5ead7', '#fff8e7'],
    'buko pandan':    ['#c7f0bd', '#d8f3dc', '#fff8e7', '#cfe1b9'],
    'mango float':    ['#ffd3a5', '#fff1a8', '#fff8e7', '#efe6d8'],
    'beach day':      ['#a0e7e5', '#ffd8b1', '#fffacd', '#ffb5a7'],
    'baby shower':    ['#bde0fe', '#f8c8dc', '#fffacd', '#ffffff'],
    'retro diner':    ['#ffadad', '#a8e6cf', '#fff1a8', '#ffffff'],
    'y2k':            ['#d8b4f8', '#a2d2ff', '#ffc1e3', '#c6f1ee'],
    'scandi calm':    ['#e3e6ea', '#efe6d8', '#c8d5b9', '#b8c9e6'],
    'macaron box':    ['#f9d5e5', '#c7f0bd', '#fff1a8', '#c3c8f5', '#ffd8b1'],
    'easter':         ['#fffacd', '#b5ead7', '#e0bbe4', '#bde0fe', '#f8c8dc'],
    'sakura':         ['#fbcfe8', '#f9d5e5', '#fff8e7', '#c8d5b9'],
    'sea glass':      ['#99d5c9', '#b0e0e6', '#c6f1ee', '#e3e6ea'],
    'boho neutral':   ['#e6d5c3', '#d9c5b2', '#eedbc5', '#c8d5b9', '#f4c2c2'],
    'candy shop':     ['#ffc1e3', '#a0e7e5', '#fff1a8', '#d8b4f8', '#c7f0bd'],
    'monochrome pink':['#fbcfe8', '#f8c8dc', '#ffbcd9', '#f4c2c2'],
    'monochrome blue':['#c6f1ee', '#bde0fe', '#a2d2ff', '#aec6ff'],
    'monochrome green':['#d8f3dc', '#c7f0bd', '#b5ead7', '#a8e6cf'],
    'monochrome lilac':['#e4c1f9', '#e0bbe4', '#d8b4f8', '#c9b6e4'],
}

INK = {'dark': '#2b2433', 'navy': '#1f2a44', 'cocoa': '#4a3428', 'plum': '#4b2e4f', 'forest': '#24402f'}


def _lum(h):
    h = h.lstrip('#'); r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ink_for(bg):
    """Readable text colour on a background: dark ink on pastels, white only on genuinely dark colours."""
    return '#ffffff' if _lum(bg) < 0.45 else INK['dark']


def _seed(s):
    return sum(ord(c) * (i + 1) for i, c in enumerate(str(s)))


def pastel_outfit(O, name='', combo=None):
    """Recolour an outfit with a pastel combination. O['uniform'] and real artists' signature looks are left alone."""
    if not isinstance(O, dict) or O.get('uniform') or O.get('signature'):
        return O
    rng = random.Random(_seed(name) + _seed(combo or ''))
    cols = list(COMBOS.get(combo) or COMBOS[rng.choice(sorted(COMBOS))])
    rng.shuffle(cols)
    pick = lambda i: cols[i % len(cols)]
    O = dict(O)
    for i, k in enumerate(('shirt', 'pants', 'jacket', 'shorts', 'skirt', 'dress', 'sundress', 'tank', 'hoodie', 'coat',
                           'puffer', 'scarf', 'shoes')):
        if O.get(k) and isinstance(O[k], str) and O[k].startswith('#'):
            O[k] = pick(i)
    if O.get('hat') and isinstance(O['hat'], tuple) and len(O['hat']) > 1:
        O['hat'] = (O['hat'][0], pick(5)) + tuple(O['hat'][2:])
    return O
