#!/usr/bin/env python3
"""Draws stronger-timber.svg: the ship of Theseus, painted like a Greek vase. Run it to draw the picture again.

The ship keeps sailing while its planks are replaced. One new plank is cracked, fails its check and is thrown out. The sail
starts black and ends white, the sign Theseus had promised for a safe return. The captain is a mouse, because Theseus was
also the name of Claude Shannon's maze-solving mouse. There are fifteen oars on this side: Plutarch says the ship had thirty.
Everything is drawn in its finished state, for viewers that don't play animations or were asked not to.
"""
import math, os, random

W, H, T = 1200, 400, 26.0
CLAY, CLAY2, INK, GOLD, GRAIN, OLD, WORN, CREAM = "#dc8347", "#c96f36", "#1d1310", "#f6cd7c", "#c08a3a", "#46332a", "#7d6352", "#fbeed6"
css, out = [], []
pct = lambda t: f"{100 * t / T:.2f}".rstrip("0").rstrip(".") + "%"
def keys(name, steps):
    css.append("@keyframes " + name + "{" + "".join(f"{pct(t)}{{{p}}}" for t, p in steps) + "}")
def add(s): out.append(s)
f = lambda x: f"{x:.1f}".rstrip("0").rstrip(".")

# The hull: its shape never changes. Planks are pieces of it, between two lines and two places along the ship.
XS, XE = 712, 1108
def top(u): return 244 - (40 if u < .5 else 20) * abs(2 * u - 1) ** 3
def bottom(u): return 314 - (78 if u < .5 else 34) * abs(2 * u - 1) ** 3.2
def at(u, v): return XS + (XE - XS) * u, top(u) + (bottom(u) - top(u)) * v
def line(u0, u1, v, n=8): return [at(u0 + (u1 - u0) * i / n, v) for i in range(n + 1)]
def path(points, close=True): return "M" + "L".join(f"{f(x)} {f(y)}" for x, y in points) + ("Z" if close else "")
ROWS = [(0, .34, [0, .24, .47, .72, 1]), (.34, .67, [0, .33, .58, .82, 1]), (.67, 1, [0, .2, .43, .66, .86, 1])]
planks = [(v0, v1, us[i], us[i + 1]) for v0, v1, us in ROWS for i in range(len(us) - 1)]
def plank(v0, v1, u0, u1, new, cracked=False, seed=0):
    r = random.Random(seed); g = .004
    shape = line(u0 + g, u1 - g, v0 + .03) + line(u0 + g, u1 - g, v1 - .03)[::-1]
    s = f'<path d="{path(shape)}" fill="{GOLD if new else OLD}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    for k in (.36, .68):
        a, b = u0 + (u1 - u0) * r.uniform(.05, .3), u1 - (u1 - u0) * r.uniform(.05, .3)
        s += f'<path d="{path(line(a, b, v0 + (v1 - v0) * k, 5), False)}" fill="none" stroke="{GRAIN if new else WORN}" stroke-width="1.3" stroke-linecap="round"/>'
    for u in (u0 + .02, u1 - .02):
        x, y = at(u, (v0 + v1) / 2); s += f'<circle cx="{f(x)}" cy="{f(y)}" r="1.7" fill="{INK if new else WORN}"/>'
    if cracked:
        x, y = at((u0 + u1) / 2, (v0 + v1) / 2)
        s += f'<path d="M{f(x-7)} {f(y-11)}l7 6l-6 5l9 5l-5 7" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    return s

# When each plank is replaced. The order is mixed, and the cracked one comes before the sixth.
order = [5, 1, 10, 7, 3, 6, 11, 0, 8, 2, 12, 4, 9]
start = {p: 1.6 + i + (2.9 if i >= 5 else 0) for i, p in enumerate(order)}
REJECT, BAD = 6.7, order[5]
DONE = max(start.values()) + .9
SAIL, SAY, AGE = DONE + 1.4, DONE + 2.1, 23.2

# --- The background: clay, and a meander along the top and the bottom.
add(f'<rect width="{W}" height="{H}" rx="14" fill="url(#clay)"/>')
unit = "M-6 15H0V0H21V10.5H8V5.2H14.5"
for y in (13, H - 28):
    add(f'<g fill="none" stroke="{INK}" stroke-width="2.6"><path d="M22 {y-5}H{W-22}M22 {y+20}H{W-22}" stroke-width="1.6"/>'
        + "".join(f'<path d="{unit}" transform="translate({30 + 27.2 * i:.1f} {y})"/>' for i in range(42)) + "</g>")

# --- The name, built from beams.
S = {"S": [(0,0,1,0),(0,0,0,.5),(0,.5,1,.5),(1,.5,1,1),(0,1,1,1)], "T": [(.5,0,.5,1),(-.06,0,1.06,0)], "R": [(0,0,0,1),(.3,.5,1,1),(0,.5,.92,.5),(.92,0,.92,.5),(0,0,.92,0)],
     "O": [(0,0,0,1),(1,0,1,1),(0,0,1,0),(0,1,1,1)], "N": [(0,0,1,1),(0,0,0,1),(1,0,1,1)], "G": [(0,0,0,1),(1,.55,1,1),(.5,.55,1,.55),(0,0,1,0),(0,1,1,1)],
     "E": [(0,0,0,1),(0,.5,.8,.5),(0,0,1,0),(0,1,1,1)], "I": [(.5,0,.5,1)], "M": [(0,0,.5,.62),(1,0,.5,.62),(0,0,0,1),(1,0,1,1)], "B": [(0,0,0,1),(.9,0,.9,.48),(1,.48,1,1),(0,.48,1,.48),(0,0,.9,0),(0,1,1,1)]}
def letters(word, x, y, w, h, gap, rnd):
    B = 12.5
    for c in word:
        cw = {"I": .3, "M": 1.25, "T": 1.05}.get(c, 1) * w
        for x0, y0, x1, y1 in S[c]:
            ax, ay, bx, by = x + x0 * cw, y + y0 * h, x + x1 * cw, y + y1 * h
            L, a = math.hypot(bx - ax, by - ay) + B * .92, math.degrees(math.atan2(by - ay, bx - ax)) + rnd.uniform(-.7, .7)
            for gold in ([False, True] if c == "I" else [False]): add((f'<g class="a {"nI" if gold else "oI"}"{"" if gold else ' opacity="0"'}>' if c == "I" else "<g>") + f'<g transform="translate({f((ax+bx)/2)} {f((ay+by)/2)}) rotate({f(a)})"><rect x="{f(-L/2)}" y="{f(-B/2)}" width="{f(L)}" height="{B}" rx="1.6" fill="{GOLD if gold else INK}" stroke="{INK if gold else CLAY}" stroke-width="1.3"/>'
                f'<path d="M{f(-L*.36)} {f(rnd.uniform(-2.6,-1))}H{f(L*rnd.uniform(.05,.36))}M{f(-L*rnd.uniform(0,.3))} {f(rnd.uniform(1,2.8))}H{f(L*.38)}" stroke="{GRAIN if gold else "#5d4033"}" stroke-width="1"/>'
                f'<circle cx="{f(-L/2+5.6)}" r="1.6" fill="{INK if gold else CLAY}"/><circle cx="{f(L/2-5.6)}" r="1.6" fill="{INK if gold else CLAY}"/></g></g>')
        x += cw + gap
rnd = random.Random(7)
letters("STRONGER", 66, 66, 45, 68, 24, rnd)
letters("TIMBER", 66, 164, 45, 68, 24, rnd)
t = DONE + .1
keys("oI", [(0, "opacity:1;transform:none"), (t, "opacity:1;transform:none;animation-timing-function:cubic-bezier(.5,0,.9,.5)"), (t + .7, "opacity:1;transform:translate(-6px,150px) rotate(38deg)"), (t + .75, "opacity:0;transform:none"), (AGE, "opacity:0;transform:none"), (AGE + 2.2, "opacity:1;transform:none"), (T, "opacity:1;transform:none")])
keys("nI", [(0, "opacity:0;transform:translate(0,-150px)"), (t + .5, "opacity:0;transform:translate(0,-150px);animation-timing-function:cubic-bezier(.4,0,.9,.6)"), (t + .6, "opacity:1"), (t + 1, "opacity:1;transform:translate(0,3px)"), (t + 1.1, "transform:translate(0,-4px)"), (t + 1.2, "opacity:1;transform:none"), (AGE + 2.2, "opacity:1;transform:none"), (AGE + 2.3, "opacity:0;transform:none"), (T, "opacity:0;transform:none")])
add(f'<text x="452" y="196" font-size="25" fill="{INK}" font-family="\'GFS Didot\',\'Times New Roman\',\'Noto Serif\',Georgia,serif" font-style="italic">ἰσχυρὰ ξύλα</text>')
add(f'<text x="60" y="279" font-size="19" fill="{INK}" font-weight="600">Keep the purpose. Keep the checks. Replace the code.</text>')

# --- The ship.
def ink(d, w=3, extra=""): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
add('<g clip-path="url(#dry)"><g class="bob">')
add(ink("M912 62L742 214M912 62L1096 226", 1.5))
add(ink("M912 244V54", 6) + ink("M806 82H1018", 5))
sail = "M812 84H1012C1022 122 1020 160 1004 196C944 178 880 178 820 196C804 160 802 122 812 84Z"
add(f'<path d="{sail}" fill="{CREAM}" stroke="{INK}" stroke-width="2.6"/>' + ink("M824 172C882 156 942 156 1000 172M822 180C880 164 944 164 1002 180", 1.4)
    + ink("M876 122l26 26l50 -50", 10))
add(f'<path class="a dark" d="{sail}" fill="{INK}" stroke="{INK}" stroke-width="2.6" opacity="0"/><path class="a dark" d="M824 172C882 156 942 156 1000 172M822 180C880 164 944 164 1002 180" fill="none" stroke="{CLAY}" stroke-width="1.4" opacity="0"/>')
keys("dark", [(0, "opacity:1"), (SAIL, "opacity:1"), (SAIL + .7, "opacity:0"), (AGE, "opacity:0"), (AGE + 2, "opacity:1"), (T, "opacity:1")])
# The crew, then the frame, which stays.
for i in range(12):
    u = .235 + i * .053
    if abs(XS + (XE - XS) * u - 912) < 9: continue
    x, y = at(u, 0); add(f'<g class="row" transform="translate({f(x)} {f(y - 6)})"><g class="nod" fill="{INK}"><g transform="translate(0 -1.5) scale(1.22)"><circle cx="-4.4" cy="-6.2" r="3.7"/><circle cx="3" cy="-7" r="3.7"/><path d="M-7 3C-8-5 2-8 7-1L10 1.6C7 5-3 6-7 7Z"/><circle cx="3.6" cy="-1" r="1.1" fill="{CREAM}"/></g></g></g>')
for i in range(17):
    u = .03 + i * .0585; (x0, y0), (x1, y1) = at(u, 0), at(u, 1); add(f'<path d="M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}" stroke="{INK}" stroke-width="4"/>')
add(f'<path d="M1100 262C1122 268 1142 281 1160 291C1138 297 1112 296 1086 298Z" fill="{INK}"/>')            # The ram.
add(f'<path d="M716 236C694 226 678 200 684 166C686 152 696 146 704 152C692 170 700 196 722 204Z" fill="{INK}"/>' + ink("M688 160C676 150 664 152 658 160M690 156C684 142 672 138 662 142M695 153C694 140 686 131 676 130", 3.4))
for i, p in enumerate(planks):
    t = start[i]; dx, dy, turn = random.Random(i).uniform(-34, -10), 330 - at(p[2], p[0])[1], random.Random(i + 50).uniform(-24, 24)
    add(f'<g class="a o{i}" opacity="0">{plank(*p, False, seed=i)}</g>')
    keys(f"o{i}", [(0, "opacity:1;transform:none"), (t, "opacity:1;transform:none;animation-timing-function:cubic-bezier(.5,0,.9,.5)"), (t + .55, f"opacity:1;transform:translate({f(dx)}px,{f(dy)}px) rotate({f(turn)}deg);animation-timing-function:linear"),
                   (t + 3.4, f"opacity:0;transform:translate({f(dx - 190)}px,{f(dy + 6)}px) rotate({f(turn / 3)}deg)"), (t + 3.5, "opacity:0;transform:none"), (AGE, "opacity:0;transform:none"), (AGE + 2.2, "opacity:1;transform:none"), (T, "opacity:1;transform:none")])
    add(f'<g class="a n{i}">{plank(*p, True, seed=i)}</g>')
    keys(f"n{i}", [(0, "opacity:0;transform:translate(0,-190px) rotate(-7deg)"), (t + .3, "opacity:0;transform:translate(0,-190px) rotate(-7deg);animation-timing-function:cubic-bezier(.4,0,.9,.6)"), (t + .4, "opacity:1"), (t + .82, "transform:translate(0,2px);animation-timing-function:ease-out"),
                   (t + .92, "transform:translate(0,-4px)"), (t + 1.02, "opacity:1;transform:none"), (AGE + 2.2, "opacity:1;transform:none"), (AGE + 2.3, "opacity:0;transform:none"), (T, "opacity:0;transform:none")])
add(ink(path(line(0, 1, 0, 24), False), 5.5) + ink(path(line(0, 1, 1, 24), False), 5.5))
ex, ey = at(.94, .36)
add(f'<g transform="translate({f(ex)} {f(ey)})"><path d="M-17 1C-9-11 8-11 16 0C8 10-9 11-17 1Z" fill="{CREAM}" stroke="{INK}" stroke-width="2.4"/><circle r="5.6" fill="{INK}"/><circle cx="1.8" cy="-1.8" r="1.6" fill="{CREAM}"/><path class="a wink" d="M-17 1C-9-11 8-11 16 0C8 10-9 11-17 1Z" fill="{INK}" opacity="0"/></g>')
keys("wink", [(0, "opacity:0")] + [s for t in (4.2, 12.6, SAY + 1.4) for s in ((t, "opacity:0"), (t + .06, "opacity:1"), (t + .2, "opacity:1"), (t + .26, "opacity:0"))] + [(T, "opacity:0")])
for i in range(15):
    x, y = at(.15 + i * .0495, .17)
    add(f'<g class="oar" style="transform-origin:{f(x)}px {f(y)}px"><path d="M{f(x)} {f(y)}l-17 64" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/><path d="M{f(x-14.5)} {f(y+56)}l-6 24" stroke="{INK}" stroke-width="5.4" stroke-linecap="round"/><circle cx="{f(x)}" cy="{f(y)}" r="2.6" fill="{INK}"/></g>')

# The cracked plank: it is tried, shakes, and is thrown out.
t = REJECT; bx, by = at((planks[BAD][2] + planks[BAD][3]) / 2, .5)
add(f'<g class="a bad" opacity="0">{plank(*planks[BAD], True, True, 3)}</g>')
hold = "transform:translate(0,-34px) "
keys("bad", [(0, "opacity:0;transform:translate(0,-190px)"), (t, "opacity:0;transform:translate(0,-190px);animation-timing-function:ease-in"), (t + .1, "opacity:1"), (t + .55, "opacity:1;" + hold)]
     + [(t + .8 + k * .09, "opacity:1;" + hold + f"rotate({(-1) ** k * 5}deg)") for k in range(7)] + [(t + 1.45, "opacity:1;" + hold + ";animation-timing-function:cubic-bezier(.2,.5,.5,1)"),
     (t + 1.95, f"opacity:1;transform:translate({f(1128 - bx)}px,{f(176 - by)}px) rotate(150deg);animation-timing-function:linear"), (t + 2.5, f"opacity:1;transform:translate({f(1290 - bx)}px,{f(60 - by)}px) rotate(560deg)"), (t + 2.55, "opacity:0;transform:none"), (T, "opacity:0;transform:none")])

# The captain, with a key in the back and a mallet for knocking on planks.
add(f'<g transform="translate(758 199) scale(1.22)">' + ink("M-15 4C-30 8-34-8-24-10C-17-11-16-3-22-3", 2.2)
    + f'<g class="wind"><path d="M-7-13V-22" stroke="{INK}" stroke-width="3"/><path d="M-7-22C-17-32-19-18-7-22C5-32 7-18-7-22Z" fill="none" stroke="{INK}" stroke-width="3"/></g>'
    f'<path d="M-17 9C-18-9-6-16 5-14C14-14 22-7 28 0C24 6 14 8 8 9Z" fill="{INK}"/><circle cx="5" cy="-14" r="7" fill="{INK}"/><circle cx="5" cy="-14" r="3.4" fill="{CLAY}"/><circle cx="15" cy="-5.4" r="2.2" fill="{CREAM}"/>'
    + f'<path d="M22 1l8 5M21 3l6 7" stroke="{INK}" stroke-width="1.2"/><circle cx="-9" cy="11" r="5.6" fill="{INK}"/><circle cx="8" cy="11" r="5.6" fill="{INK}"/><circle cx="-9" cy="11" r="1.8" fill="{CLAY}"/><circle cx="8" cy="11" r="1.8" fill="{CLAY}"/>'
    + f'<g class="a knock" style="transform-box:view-box;transform-origin:12px 3px"><path d="M12 3L30-13" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/><rect x="23" y="-21" width="19" height="10" rx="2" fill="{INK}" transform="rotate(45 32 -16)"/></g></g>')
hits = sorted([start[i] + .82 for i in range(13)] + [REJECT + .6, REJECT + .95])
keys("knock", [(0, "transform:none")] + [s for t in hits for s in ((t - .22, "transform:none"), (t - .1, "transform:rotate(-22deg)"), (t, "transform:rotate(38deg)"), (t + .16, "transform:none"))] + [(T, "transform:none")])
say = 'font-size="{}" fill="' + INK + '" font-weight="700" letter-spacing="1.5"'
add(f'<g class="a nope" opacity="0"><text x="712" y="160" {say.format(21)}>NOPE</text></g><g class="a same"><text x="700" y="122" {say.format(18)}>SAME</text><text x="700" y="143" {say.format(18)}>SHIP!</text></g>')
keys("nope", [(0, "opacity:0"), (REJECT + .75, "opacity:0"), (REJECT + .85, "opacity:1"), (REJECT + 2.2, "opacity:1"), (REJECT + 2.4, "opacity:0"), (T, "opacity:0")])
keys("same", [(0, "opacity:0"), (SAY, "opacity:0"), (SAY + .15, "opacity:1"), (AGE - .2, "opacity:1"), (AGE + .2, "opacity:0"), (T, "opacity:0")])
add("</g></g>")

# --- A dolphin, who helps with the cracked plank and comes back to celebrate.
fish = f'<path d="M-34 6C-26-14 2-20 24-8C32-7 40-4 42 0C36 3 28 3 23 3C8 12-14 10-26 9C-30 14-38 20-46 18C-42 14-42 10-42 7C-46 4-50-2-50-8C-42-8-37-1-34 6Z" fill="{INK}"/><path d="M-6-15C-8-24-16-28-22-28C-19-22-19-17-18-13Z" fill="{INK}"/><path d="M4 7C2 14-4 19-10 20C-9 14-8 11-7 8Z" fill="{INK}"/><circle cx="24" cy="-3" r="1.9" fill="{CREAM}"/><path d="M28 0C20 5-6 8-26 6" fill="none" stroke="{CLAY}" stroke-width="1.5"/>'
add(f'<g class="a fish" opacity="0">{fish}</g>')
def leap(t): return [(t, "opacity:0;offset-distance:0%"), (t + .02, "opacity:1;offset-distance:0%;animation-timing-function:cubic-bezier(.3,.6,.7,.4)"), (t + 1.5, "opacity:1;offset-distance:100%"), (t + 1.52, "opacity:0;offset-distance:100%"), (t + 1.6, "opacity:0;offset-distance:0%")]
keys("fish", [(0, "opacity:0;offset-distance:0%")] + leap(REJECT + 1.2) + leap(SAY + .5) + [(T, "opacity:0;offset-distance:0%")])

# --- The sea, in front of everything that falls into it.
curl = "M0 22C12 22 13 3 28 3C40 3 43 15 35 18C30 20 25 16 28 12C22 17 28 25 44 22"
def sea(y, cls, fill, op=1):
    n = W // 44 + 3
    d = "M-44 60V22" + "".join("C{} 22 {} 3 {} 3C{} 3 {} 15 {} 18C{} 20 {} 16 {} 12C{} 17 {} 25 {} 22".format(*(44 * i - 44 + k for k in (12, 13, 28, 40, 43, 35, 30, 25, 28, 22, 28, 44))) for i in range(n)) + "V60Z"
    add(f'<g transform="translate(0 {y})"><path class="{cls}" d="{d}" fill="{fill}" opacity="{op}"/></g>')
add('<g clip-path="url(#water)">'); sea(296, "w2", "#7c3b22"); sea(309, "w1", INK); add(f'<rect y="350" width="{W}" height="20" fill="{INK}"/></g>')

classes = "".join(f".{c}{{animation-name:{c}}}" for c in ["oI", "nI", "dark", "wink", "bad", "knock", "nope", "same", "fish"] + [f"{k}{i}" for i in range(13) for k in "on"])
style = f""".a{{animation:{T:g}s linear infinite both;transform-box:fill-box;transform-origin:center}}{classes}
.fish{{offset-path:path("M1010 352C1050 130 1160 130 1192 352");offset-rotate:auto;transform-box:view-box;transform-origin:0 0}}
.bob{{animation:bob 4.2s ease-in-out infinite alternate;transform-origin:912px 300px}}@keyframes bob{{from{{transform:translateY(-1.5px) rotate(-.9deg)}}to{{transform:translateY(2px) rotate(.9deg)}}}}
.oar{{animation:oar 2.1s ease-in-out infinite alternate}}@keyframes oar{{from{{transform:rotate(-15deg)}}to{{transform:rotate(17deg)}}}}
.nod{{animation:nod 2.1s ease-in-out infinite alternate}}@keyframes nod{{from{{transform:translateX(-3px)}}to{{transform:translateX(3px)}}}}
.wind{{animation:wind 1.4s linear infinite;transform-origin:-7px 0}}@keyframes wind{{0%,100%{{transform:scaleX(1)}}50%{{transform:scaleX(-1)}}}}
.w1{{animation:sea 1.9s linear infinite}}.w2{{animation:sea 3.1s linear infinite}}@keyframes sea{{to{{transform:translateX(-44px)}}}}
{"".join(css)}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
text{{font-family:system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}}"""
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Stronger Timber</title>
<desc id="d">A Greek vase painting of the ship of Theseus, rowed by mice. Its old planks fall into the sea one by one and new ones take their place. A cracked plank is refused, and a dolphin knocks it away. When every plank is new, the black sail turns white, and the captain, a clockwork mouse, says: same ship!</desc>
<!-- Drawn by banner.py, in its finished state for viewers that don't play animations. -->
<style>{style}</style>
<defs><linearGradient id="clay" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CLAY}"/><stop offset="1" stop-color="{CLAY2}"/></linearGradient><clipPath id="water"><rect x="22" y="280" width="{W - 44}" height="87"/></clipPath><clipPath id="dry"><rect width="{W}" height="362"/></clipPath></defs>
{chr(10).join(out)}
</svg>
"""
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stronger-timber.svg"), "w", encoding="utf-8") as file: file.write(svg)
print(f"stronger-timber.svg: {len(svg) // 1024} KB, planks done at {DONE:.1f} s of {T:g}")
