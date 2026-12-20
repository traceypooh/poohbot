#!/usr/bin/env python3
"""
Generates the "detective conspiracy board" featured image for the horror films post:
cork board, pinned index cards (one per film, w/ a simple drawn icon), and red string
linking films that share DNA.

  claude-pod exec 'python3 bin/horror-board.py > /tmp/board.svg && chromium --headless=new \
    --no-sandbox --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
    --window-size=1200,630 --screenshot=img/2026-horror-board.jpg file:///tmp/board.svg'

(raster jpg, not svg: og:image / social previews need a raster)
Fonts (render-time only, baked into the jpg): Permanent Marker, Special Elite
(google/fonts, Apache 2.0) -- install to ~/.fonts + `fc-cache -f` before rendering.
"""
import math

W, H = 1200, 630

# id: (x, y, rotation, title lines, year, icon)
FILMS = {
  'annihilation': (116, 128, -4, ['Annihilation'], 2018, 'shimmer'),
  'thing':        (448, 118,  3, ['The Thing'], 1982, 'snowflake'),
  'halloween':    (718, 120, -2, ['Halloween'], 1978, 'knife'),
  'tcm':          (986, 116,  4, ['Texas Chain', 'Saw Massacre'], 1974, 'chainsaw'),
  'alien':        (272, 322,  2, ['Alien'], 1979, 'egg'),
  'ring':         (928, 322, -3, ['The Ring'], 2002, 'vhs'),
  'blair':        (1098, 326, 3, ['Blair Witch'], 1999, 'twigs'),
  'resident':     (110, 508,  3, ['Resident Evil'], 2002, 'syringe'),
  'hellraiser':   (300, 520, -3, ['Hellraiser'], 1987, 'cube'),
  'interview':    (498, 526,  2, ['Interview w/', 'the Vampire'], 1994, 'drop'),
  'nightmare':    (698, 520, -2, ['Nightmare on', 'Elm Street'], 1984, 'claws'),
  'friday':       (900, 516,  3, ['Friday the 13th'], 1980, 'mask'),
  'evildead':     (1094, 518, -3, ['The Evil Dead'], 1981, 'cabin'),
}

# (a, b, label, sag[, t = where along the string its tag sits])
LINKS = [
  ('tcm', 'halloween', 'slasher DNA', 18),
  ('halloween', 'thing', 'CARPENTER!!', 16),
  ('halloween', 'friday', 'copycat empire', 30, 0.44),
  ('friday', 'nightmare', 'Freddy vs. Jason', 14),
  ('thing', 'alien', 'trust no one', 24, 0.62),
  ('alien', 'annihilation', 'into the unknown', 20, 0.36),
  ('alien', 'resident', 'evil corporations', 22, 0.62),
  ('tcm', 'blair', '"a true story"', 26, 0.58),
  ('blair', 'ring', 'cursed tape', 14),
  ('blair', 'evildead', 'stay out of the woods', 18, 0.76),
  ('thing', 'hellraiser', 'practical gore', 30),
  ('hellraiser', 'interview', 'eternal suffering', 14),
  ('nightmare', 'ring', 'watch / sleep = die', 22),
]

CW, CH = 152, 128  # card size
YEAR_DX = {'blair': 40}  # nudge a year sideways, out from under a string

MARKER = "'Permanent Marker', cursive"
TYPE = "'Special Elite', monospace"


def pin_xy(fid):
  x, y, rot, *_ = FILMS[fid]
  # pin sits at top-center of the (rotated) card
  r = math.radians(rot)
  dx, dy = 0, -CH / 2 + 6
  return x + dx * math.cos(r) - dy * math.sin(r), y + dx * math.sin(r) + dy * math.cos(r)


ICONS = {
  'shimmer': '''
    <circle r="24" fill="url(#iridescent)" opacity="0.9"/>
    <path d="M-16,-6 C-6,-22 14,-18 16,-2 C18,12 0,18 -8,8 C-14,0 -4,-8 4,-4" fill="none" stroke="#fff" stroke-width="2" opacity="0.7"/>''',
  'snowflake': '''
    <g stroke="#3b6fa0" stroke-width="3" stroke-linecap="round">
      <line x1="0" y1="-24" x2="0" y2="24"/><line x1="-21" y1="-12" x2="21" y2="12"/><line x1="-21" y1="12" x2="21" y2="-12"/>
      <path d="M-6,-18 L0,-12 L6,-18 M-6,18 L0,12 L6,18 M-18,-3 L-11,-6 L-13,-14 M18,3 L11,6 L13,14 M-18,3 L-11,6 L-13,14 M18,-3 L11,-6 L13,-14" fill="none" stroke-width="2"/>
    </g>''',
  'knife': '''
    <g transform="rotate(-28)">
      <path d="M-14,-5 L34,-9 Q42,-6 34,1 L-14,3 Z" fill="#cfd4d8" stroke="#7d858c" stroke-width="1.2"/>
      <rect x="-40" y="-6" width="27" height="11" rx="3" fill="#3a2414"/>
      <circle cx="-33" cy="-0.5" r="1.4" fill="#c9a227"/><circle cx="-22" cy="-0.5" r="1.4" fill="#c9a227"/>
    </g>''',
  'chainsaw': '''
    <g transform="rotate(-8)">
      <path d="M-4,-8 L40,-8 Q46,-3 40,2 L-4,2 Z" fill="#9aa1a6" stroke="#555" stroke-width="1"/>
      <path d="M-2,-8 l3,-3 l3,3 l3,-3 l3,3 l3,-3 l3,3 l3,-3 l3,3 l3,-3 l3,3 l3,-3 l3,3 l3,-3 l3,3" fill="none" stroke="#444" stroke-width="1.2"/>
      <rect x="-38" y="-16" width="36" height="26" rx="5" fill="#d9731a" stroke="#7a3d08" stroke-width="1.2"/>
      <path d="M-34,-16 Q-24,-30 -10,-16" fill="none" stroke="#333" stroke-width="3.5"/>
      <rect x="-31" y="-9" width="14" height="5" rx="2" fill="#333"/>
    </g>''',
  'egg': '''
    <ellipse cx="0" cy="2" rx="19" ry="25" fill="url(#eggshade)" stroke="#4b4232" stroke-width="1.2"/>
    <path d="M0,-22 L0,-10 M-10,-16 L10,-16 M-7,-21 L7,-11 M7,-21 L-7,-11" stroke="#2b2418" stroke-width="2" stroke-linecap="round"/>
    <path d="M-12,8 Q-6,14 -10,22 M10,4 Q4,12 9,20" fill="none" stroke="#5c5240" stroke-width="1.2" opacity="0.7"/>''',
  'vhs': '''
    <rect x="-32" y="-19" width="64" height="38" rx="3" fill="#1b1b1b"/>
    <rect x="-24" y="-15" width="48" height="10" fill="#e8e2cf"/>
    <text x="0" y="-7.5" font-family="''' + TYPE + '''" font-size="7" text-anchor="middle" fill="#a11">DON'T WATCH</text>
    <rect x="-20" y="0" width="40" height="13" rx="2" fill="#333"/>
    <circle cx="-11" cy="6.5" r="5" fill="#ddd"/><circle cx="11" cy="6.5" r="5" fill="#ddd"/>
    <circle cx="-11" cy="6.5" r="2" fill="#333"/><circle cx="11" cy="6.5" r="2" fill="#333"/>''',
  'twigs': '''
    <g stroke="#5a3b1c" stroke-width="3.2" stroke-linecap="round" fill="none">
      <line x1="0" y1="-26" x2="0" y2="20"/>
      <line x1="-22" y1="-12" x2="22" y2="-8"/>
      <line x1="0" y1="12" x2="-15" y2="26"/><line x1="0" y1="12" x2="15" y2="26"/>
      <line x1="-22" y1="-12" x2="-26" y2="-2"/><line x1="22" y1="-8" x2="27" y2="-17"/>
    </g>
    <path d="M-4,-13 L4,-7 M4,-13 L-4,-7 M-4,9 L4,15 M4,9 L-4,15" stroke="#c9b48a" stroke-width="1.6"/>''',
  'syringe': '''
    <g transform="rotate(-30)">
      <rect x="-22" y="-8" width="40" height="16" rx="2" fill="#e9f3f6" stroke="#6f8a93" stroke-width="1.2"/>
      <rect x="-10" y="-6" width="27" height="12" fill="#3cd070" opacity="0.85"/>
      <rect x="-30" y="-2" width="9" height="4" fill="#6f8a93"/><rect x="-34" y="-9" width="4" height="18" rx="1" fill="#6f8a93"/>
      <line x1="18" y1="0" x2="40" y2="0" stroke="#888" stroke-width="1.6"/>
      <path d="M-6,-8 v4 M0,-8 v4 M6,-8 v4 M12,-8 v4" stroke="#6f8a93" stroke-width="1"/>
    </g>''',
  'cube': '''
    <path d="M0,-26 L23,-13 L0,0 L-23,-13 Z" fill="#e2bd4a" stroke="#6b5310" stroke-width="1.2"/>
    <path d="M-23,-13 L0,0 L0,26 L-23,13 Z" fill="#b8901f" stroke="#6b5310" stroke-width="1.2"/>
    <path d="M23,-13 L0,0 L0,26 L23,13 Z" fill="#9a7614" stroke="#6b5310" stroke-width="1.2"/>
    <path d="M0,-19 L12,-13 L0,-6 L-12,-13 Z M-15,-4 L-6,1 L-6,13 L-15,8 Z M15,-4 L6,1 L6,13 L15,8 Z" fill="none" stroke="#3a2c06" stroke-width="1.1"/>''',
  'drop': '''
    <path d="M0,-26 C10,-10 18,0 18,10 A18,18 0 0 1 -18,10 C-18,0 -10,-10 0,-26 Z" fill="#9e0b16"/>
    <path d="M-9,4 Q-10,12 -4,17" fill="none" stroke="#fff" stroke-width="2.5" opacity="0.45" stroke-linecap="round"/>''',
  'claws': '''
    <g fill="none" stroke="#a3121c" stroke-width="4" stroke-linecap="round">
      <path d="M-24,-22 Q-14,0 -18,24"/><path d="M-9,-24 Q0,0 -5,25"/><path d="M6,-24 Q15,0 9,25"/><path d="M21,-22 Q29,0 23,23"/>
    </g>''',
  'mask': '''
    <path d="M0,-27 C17,-27 22,-12 21,4 C20,20 10,28 0,28 C-10,28 -20,20 -21,4 C-22,-12 -17,-27 0,-27 Z" fill="#f1ede2" stroke="#8a8579" stroke-width="1.2"/>
    <ellipse cx="-8" cy="-3" rx="5.5" ry="4" fill="#222"/><ellipse cx="8" cy="-3" rx="5.5" ry="4" fill="#222"/>
    <path d="M-5,-20 l5,6 l5,-6 M-17,6 l4,4 l4,-4 M9,6 l4,4 l4,-4" fill="none" stroke="#c4161c" stroke-width="2.2"/>
    <g fill="#555"><circle cx="0" cy="8" r="1.3"/><circle cx="-3" cy="15" r="1.3"/><circle cx="3" cy="15" r="1.3"/><circle cx="0" cy="21" r="1.3"/><circle cx="-11" cy="-11" r="1.1"/><circle cx="11" cy="-11" r="1.1"/></g>''',
  'cabin': '''
    <path d="M-26,-2 L0,-24 L26,-2" fill="#5b3a1e" stroke="#3a2412" stroke-width="2"/>
    <rect x="-20" y="-4" width="40" height="28" fill="#7a5130" stroke="#3a2412" stroke-width="1.2"/>
    <path d="M-20,3 h40 M-20,10 h40 M-20,17 h40" stroke="#4d321b" stroke-width="1"/>
    <rect x="-14" y="2" width="11" height="9" fill="#f6c453"/>
    <rect x="5" y="6" width="9" height="18" fill="#2a1a0c"/>''',
}


def card(fid):
  x, y, rot, lines, year, icon = FILMS[fid]
  n = len(lines)
  fs = 19 if max(len(l) for l in lines) <= 12 else 16.5
  ty = 28 if n == 1 else 15
  text = ''.join(
    f'<text x="0" y="{ty + i * 17}" font-family="{MARKER}" font-size="{fs}" text-anchor="middle" fill="#1d1d1d">{l}</text>'
    for i, l in enumerate(lines))
  return f'''
  <g transform="translate({x},{y}) rotate({rot})">
    <rect x="{-CW/2}" y="{-CH/2}" width="{CW}" height="{CH}" fill="#f4ecd6" filter="url(#shadow)"/>
    <line x1="{-CW/2}" y1="{-CH/2 + 22}" x2="{CW/2}" y2="{-CH/2 + 22}" stroke="#d98c8c" stroke-width="0.8" opacity="0.6"/>
    <g transform="translate(0,-17) scale(0.78)">{ICONS[icon]}</g>
    {text}
    <text x="{YEAR_DX.get(fid, 0)}" y="{CH/2 - 7}" font-family="{TYPE}" font-size="15" text-anchor="middle" fill="#6b3b2a">{year}</text>
  </g>'''


def string(a, b, label, sag, t=0.5):
  (x1, y1), (x2, y2) = pin_xy(a), pin_xy(b)
  mx, my = (x1 + x2) / 2, (y1 + y2) / 2 + sag
  # point on the quadratic curve at t
  u = 1 - t
  lx, ly = u*u*x1 + 2*u*t*mx + t*t*x2, u*u*y1 + 2*u*t*my + t*t*y2
  ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
  if ang > 90: ang -= 180
  if ang < -90: ang += 180
  ang = max(-28, min(28, ang))
  w = len(label) * 7.2 + 14
  path = f'M{x1:.1f},{y1:.1f} Q{mx:.1f},{my:.1f} {x2:.1f},{y2:.1f}'
  yarn = f'''
  <path d="{path}" fill="none" stroke="#000" stroke-opacity="0.28" stroke-width="3" transform="translate(2,4)"/>
  <path d="{path}" fill="none" stroke="#c0141e" stroke-width="2.4"/>'''
  tag = f'''
  <g transform="translate({lx:.1f},{ly:.1f}) rotate({ang * 0.6:.1f})">
    <rect x="{-w/2:.1f}" y="-11" width="{w:.1f}" height="21" fill="#fff8b8" filter="url(#shadow)"/>
    <text x="0" y="4.5" font-family="{TYPE}" font-size="12.5" text-anchor="middle" fill="#2a2a2a">{label}</text>
  </g>'''
  return yarn, tag


def pin(fid):
  x, y = pin_xy(fid)
  return f'''
  <circle cx="{x + 1.5:.1f}" cy="{y + 3:.1f}" r="6.5" fill="#000" opacity="0.3"/>
  <circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="#d1202a" stroke="#7c0a10" stroke-width="1"/>
  <circle cx="{x - 2:.1f}" cy="{y - 2:.1f}" r="2" fill="#fff" opacity="0.7"/>'''


def title():
  return f'''
  <g transform="translate(598,318) rotate(-1.5)">
    <rect x="-152" y="-74" width="304" height="148" fill="#efe6cc" filter="url(#shadow)"/>
    <text x="0" y="-46" font-family="{TYPE}" font-size="13" text-anchor="middle" fill="#7a2a20" letter-spacing="3">CASE FILE · FRI. 13TH</text>
    <text x="0" y="-12" font-family="{MARKER}" font-size="30" text-anchor="middle" fill="#a30f19">THE UNSPEAKABLE</text>
    <text x="0" y="26" font-family="{MARKER}" font-size="38" text-anchor="middle" fill="#a30f19">HORROR</text>
    <text x="0" y="56" font-family="{TYPE}" font-size="13" text-anchor="middle" fill="#333">50 years · 13 suspects · it's all connected</text>
  </g>
  <g transform="translate(456,240) rotate(-9)">
    <rect x="-26" y="-20" width="52" height="40" fill="#ffd84d" filter="url(#shadow)"/>
    <text x="0" y="10" font-family="{MARKER}" font-size="26" text-anchor="middle" fill="#a30f19">?!</text>
  </g>'''


def svg():
  yarns, tags = zip(*(string(*l) for l in LINKS))
  return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <filter id="cork" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" seed="13"/>
      <feColorMatrix values="0 0 0 0 0.30  0 0 0 0 0.17  0 0 0 0 0.07  0 0 0 2.2 -0.95"/>
      <feComposite in2="SourceGraphic" operator="in"/>
    </filter>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="150%">
      <feDropShadow dx="2" dy="4" stdDeviation="3" flood-opacity="0.45"/>
    </filter>
    <radialGradient id="vignette" cx="50%" cy="50%" r="70%">
      <stop offset="55%" stop-color="#000" stop-opacity="0"/>
      <stop offset="100%" stop-color="#000" stop-opacity="0.55"/>
    </radialGradient>
    <linearGradient id="iridescent" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#ff6ec7"/><stop offset="0.25" stop-color="#ffd86e"/>
      <stop offset="0.5" stop-color="#6effa8"/><stop offset="0.75" stop-color="#6ec8ff"/><stop offset="1" stop-color="#b06eff"/>
    </linearGradient>
    <radialGradient id="eggshade" cx="40%" cy="35%" r="70%">
      <stop offset="0" stop-color="#b3a37c"/><stop offset="1" stop-color="#5e533b"/>
    </radialGradient>
  </defs>
  <rect width="{W}" height="{H}" fill="#b98656"/>
  <rect width="{W}" height="{H}" fill="#fff" filter="url(#cork)"/>
  <rect width="{W}" height="{H}" fill="url(#vignette)"/>
  {''.join(card(f) for f in FILMS)}
  {title()}
  {''.join(yarns)}
  {''.join(pin(f) for f in FILMS)}
  {''.join(tags)}
  <rect x="7" y="7" width="{W - 14}" height="{H - 14}" fill="none" stroke="#5a3a1e" stroke-width="14"/>
  <rect x="14" y="14" width="{W - 28}" height="{H - 28}" fill="none" stroke="#2e1d0e" stroke-width="2" opacity="0.6"/>
</svg>
'''


print(svg())
