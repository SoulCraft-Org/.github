"""make_svgs.py: builds hero.svg (the Halo Face brand lockup, animated) and divider.svg for SoulCraft-Org's profile README.

The lockup PNG (1280x320 on Night Blue, rendered with Lora Italic and outlined Cinzel paths) is embedded as the base
layer so typography renders accurately inside GitHub README images. Subtle twinkling stars and a soft breathing halo glow
animate in empty margins around the Halo Face center (248, 148).
"""
import base64
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).parent
# usage: python3 make_svgs.py [lockup-horizontal.png] [out dir, default: beside this script]
lockup = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "lockup-horizontal.png"
out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else HERE
png = base64.b64encode(lockup.read_bytes()).decode()

W, H = 1280, 320
CX, CY = 248, 148                     # Halo Face circle center in the 1280x320 Night Blue lockup

# Twinkling stars only in empty sky margins around the Halo Face, wordmark, and tagline.
random.seed(7)
spots = [
    (52, 44), (108, 92), (44, 198), (96, 268), (186, 282),
    (360, 34), (490, 28), (640, 26), (790, 34), (940, 28), (1090, 42),
    (1168, 66), (1228, 124), (1146, 192), (1236, 244), (1182, 288),
    (1040, 282), (880, 286), (720, 280), (560, 286), (400, 280),
]
stars = []
for i, (x, y) in enumerate(spots):
    r = random.choice([1.2, 1.5, 1.8, 2.1])
    dur = random.uniform(2.8, 5.4)
    delay = random.uniform(0, 5)
    fill = "#f5f0e1" if i % 5 else "#e8c25a"
    stars.append(f'<circle class="tw" cx="{x}" cy="{y}" r="{r}" fill="{fill}" '
                 f'style="animation-duration:{dur:.1f}s;animation-delay:-{delay:.1f}s"/>')

hero = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="SoulCraft Halo Face: crafting intelligence models today, and if possible, conscious beings someday.">
  <title>SoulCraft</title>
  <style>
    .tw {{ animation-name: tw; animation-iteration-count: infinite; animation-timing-function: ease-in-out; }}
    @keyframes tw {{ 0%, 100% {{ opacity: .15 }} 50% {{ opacity: .95 }} }}
    .breath {{ animation: breath 6s ease-in-out infinite; transform-origin: {CX}px {CY}px; }}
    @keyframes breath {{ 0%, 100% {{ opacity: .08; transform: scale(.94) }} 50% {{ opacity: .36; transform: scale(1.05) }} }}
    .shoot {{ animation: shoot 9s ease-in infinite; }}
    @keyframes shoot {{ 0%, 78% {{ opacity: 0; transform: translate(0,0) }} 80% {{ opacity: 1 }}
                         92%, 100% {{ opacity: 0; transform: translate(-220px, 85px) }} }}
    @media (prefers-reduced-motion: reduce) {{ .tw, .breath, .shoot {{ animation: none }} }}
  </style>
  <defs>
    <clipPath id="card"><rect width="{W}" height="{H}" rx="22"/></clipPath>
    <radialGradient id="glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#f6e7a8" stop-opacity=".85"/>
      <stop offset="45%" stop-color="#e8c25a" stop-opacity=".32"/>
      <stop offset="100%" stop-color="#e8c25a" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="tail" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#f6e7a8" stop-opacity=".95"/>
      <stop offset="100%" stop-color="#f5f0e1" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <g clip-path="url(#card)">
    <image width="{W}" height="{H}" href="data:image/png;base64,{png}"/>
    {"".join(stars)}
    <circle class="breath" cx="{CX}" cy="{CY}" r="105" fill="url(#glow)" style="mix-blend-mode:screen"/>
    <g class="shoot"><line x1="1150" y1="24" x2="1225" y2="-4" stroke="url(#tail)" stroke-width="2" stroke-linecap="round"/></g>
  </g>
</svg>
'''

spark = "M0,-9 Q1.4,-1.4 9,0 Q1.4,1.4 0,9 Q-1.4,1.4 -9,0 Q-1.4,-1.4 0,-9 Z"

divider = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 48" width="1600" height="48" role="img" aria-label="">
  <style>
    .tw {{ animation: tw 3.6s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
    @keyframes tw {{ 0%, 100% {{ opacity: .35; transform: scale(.8) }} 50% {{ opacity: 1; transform: scale(1.15) }} }}
    @media (prefers-reduced-motion: reduce) {{ .tw {{ animation: none }} }}
  </style>
  <defs>
    <linearGradient id="line" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#E8C25A" stop-opacity="0"/>
      <stop offset="50%" stop-color="#E8C25A" stop-opacity=".85"/>
      <stop offset="100%" stop-color="#E8C25A" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="160" y="23.5" width="1280" height="1.2" fill="url(#line)"/>
  <g transform="translate(800 24) scale(2.2)"><path class="tw" d="{spark}" fill="#E8C25A"/></g>
  <g transform="translate(738 24) scale(1.15)"><path class="tw" style="animation-delay:-1.2s" d="{spark}" fill="#8B6CE0"/></g>
  <g transform="translate(862 24) scale(1.15)"><path class="tw" style="animation-delay:-2.4s" d="{spark}" fill="#8B6CE0"/></g>
</svg>
'''

(out / "hero.svg").write_text(hero)
(out / "divider.svg").write_text(divider)
print(f"hero.svg {len(hero) // 1024} KB, divider.svg {len(divider)} bytes -> {out}")
