"""Readable English (Latin) font library, user rule 2026-12-06.
All are free, open-licensed Google Fonts (OFL / Apache), installed in ~/.fonts/gf (TTF, Regular / Bold / Black where the
family has them), so they are safe for monetized videos. Use with engine.text(..., family='Poppins').
Pick for readability on a phone first: captions and bubbles use 'sans' or 'condensed'; titles may use 'display';
'handwritten' only for short notes/signs; 'serif' for history / formal cards; 'mono' for code / data looks.
"""
import random

FONTS = {
 "sans": [
  "Roboto",
  "Open Sans",
  "Lato",
  "Montserrat",
  "Poppins",
  "Nunito",
  "Nunito Sans",
  "Source Sans 3",
  "Raleway",
  "Work Sans",
  "Noto Sans",
  "Ubuntu",
  "Fira Sans",
  "PT Sans",
  "Mulish",
  "Rubik",
  "Manrope",
  "DM Sans",
  "Outfit",
  "Plus Jakarta Sans",
  "Lexend",
  "Atkinson Hyperlegible",
  "Barlow",
  "Archivo",
  "Josefin Sans",
  "Quicksand",
  "Karla",
  "Figtree",
  "Urbanist",
  "Sora",
  "Space Grotesk",
  "Red Hat Display",
  "IBM Plex Sans",
  "Cabin",
  "Heebo",
  "Exo 2",
  "Titillium Web",
  "Asap",
  "Hind",
  "Signika",
  "Varela Round",
  "Comfortaa",
  "Kanit",
  "Baloo 2",
  "Fredoka",
  "Comic Neue",
  "Inter"
 ],
 "condensed": [
  "Oswald",
  "Barlow Condensed",
  "Fjalla One",
  "Teko",
  "Saira Condensed",
  "Archivo Narrow",
  "Roboto Condensed",
  "PT Sans Narrow",
  "Antonio",
  "League Gothic"
 ],
 "serif": [
  "Merriweather",
  "Lora",
  "Playfair Display",
  "PT Serif",
  "Noto Serif",
  "Libre Baskerville",
  "EB Garamond",
  "Crimson Text",
  "Source Serif 4",
  "Roboto Slab",
  "Zilla Slab",
  "Bitter",
  "Arvo",
  "Domine",
  "DM Serif Display",
  "Abril Fatface",
  "Cormorant Garamond",
  "Alfa Slab One",
  "Libre Bodoni"
 ],
 "display": [
  "Archivo Black",
  "Lilita One",
  "Luckiest Guy",
  "Bungee",
  "Passion One",
  "Righteous",
  "Russo One",
  "Titan One",
  "Carter One",
  "Chewy",
  "Bowlby One SC",
  "Days One",
  "Knewave",
  "Bebas Neue",
  "Anton",
  "Bangers",
  "Black Ops One",
  "Staatliches",
  "Rubik Mono One",
  "Paytone One",
  "Concert One",
  "Changa One",
  "Bungee Shade",
  "Sedgwick Ave",
  "Sedgwick Ave Display",
  "Lobster",
  "Pacifico",
  "Shrikhand",
  "Racing Sans One",
  "Squada One",
  "UnifrakturMaguntia"
 ],
 "handwritten": [
  "Caveat",
  "Kalam",
  "Patrick Hand",
  "Indie Flower",
  "Shadows Into Light",
  "Gochi Hand",
  "Amatic SC",
  "Permanent Marker",
  "Dancing Script",
  "Satisfy",
  "Sniglet",
  "Bubblegum Sans",
  "Architects Daughter",
  "Gloria Hallelujah",
  "Covered By Your Grace"
 ],
 "mono": [
  "Roboto Mono",
  "Source Code Pro",
  "Fira Code",
  "Space Mono",
  "IBM Plex Mono",
  "Inconsolata",
  "JetBrains Mono"
 ]
}

ALL_FONTS = tuple(f for v in FONTS.values() for f in v)

# readable pairings: (title font, body / caption font)
PAIRS = [('Archivo Black', 'Inter'), ('Bebas Neue', 'Montserrat'), ('Anton', 'Roboto'), ('Lilita One', 'Nunito'),
         ('Luckiest Guy', 'Poppins'), ('Oswald', 'Lato'), ('Bungee', 'Rubik'), ('Playfair Display', 'Source Sans 3'),
         ('DM Serif Display', 'DM Sans'), ('Titan One', 'Fredoka'), ('Russo One', 'Exo 2'), ('Staatliches', 'Barlow'),
         ('Bangers', 'Comic Neue'), ('Righteous', 'Quicksand'), ('Abril Fatface', 'Lora'), ('Passion One', 'Open Sans')]


def pick_pair(seed=None):
    return random.Random(seed).choice(PAIRS)
