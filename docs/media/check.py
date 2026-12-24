#!/usr/bin/env python3
"""Draws check.svg from a real run. To draw it again: ./check cpu | docs/media/check.py"""
import html, os, sys

T, WIDE = 22.0, 113
CLAY, TEXT, DIM, GOLD = "#e8935a", "#fbeed6", "#a08c7e", "#f6cd7c"
lines = sys.stdin.read().rstrip("\n").split("\n")
pct = lambda t: f"{100 * t / T:.2f}%"
def cut(s): return s if len(s) <= WIDE else s[:WIDE - 1].rstrip() + "…"
def paint(s):
    s = cut(s); word = s.split()[0] if s.split() else ""
    if word in ("pass", "caught") and s.startswith("  "):
        rest = s[2 + len(word):]; cutat = rest.find(" (") if " (" in rest else len(rest)
        if word == "caught": cutat = rest.find(":") + 1 or len(rest)
        parts = [("  " + word, GOLD if word == "pass" else CLAY), (rest[:cutat], TEXT), (rest[cutat:], DIM)]
    elif s == "All good.": parts = [(s, GOLD)]
    elif word.startswith("Checking"): parts = [(s, DIM)]
    else: parts = [(s, TEXT)]
    return "".join(f'<tspan fill="{c}">{html.escape(t)}</tspan>' for t, c in parts if t)

rows, css, t, y = [], [], 1.4, 74
rows.append(f'<text x="28" y="{y}"><tspan fill="{CLAY}">$ </tspan><tspan fill="{TEXT}">./check cpu</tspan></text>')
for i, line in enumerate(lines):
    y += 20
    if not line: t += .5; continue
    css.append(f"@keyframes k{i}{{0%,{pct(t)}{{opacity:0}}{pct(t + .12)},{pct(T - .7)}{{opacity:1}}{pct(T - .2)},100%{{opacity:0}}}}.k{i}{{animation-name:k{i}}}")
    rows.append(f'<text class="l k{i}" x="28" y="{y}">{paint(line)}</text>')
    t += 1.2 if line.startswith("Checking") else .55 if line.startswith("  ") else .5
H = y + 28
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {H}" role="img" aria-labelledby="t d">
<title id="t">Checking a tool</title>
<desc id="d">A terminal running ./check cpu. The tool passes 11 checks, and then each of the 9 versions that are known to be wrong is caught by one of them.</desc>
<!-- Drawn by check.py from a real run, in its finished state for viewers that don't play animations. -->
<style>
.l{{animation:{T:g}s linear infinite both}}{"".join(css)}
@media (prefers-reduced-motion:reduce){{.l{{animation:none}}}}
text{{font:14px ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"DejaVu Sans Mono",monospace;white-space:pre}}
</style>
<rect width="1000" height="{H}" rx="14" fill="#1d1310"/><path d="M0 14A14 14 0 0 1 14 0H986A14 14 0 0 1 1000 14V38H0Z" fill="#33231c"/>
<circle cx="26" cy="19" r="5" fill="{CLAY}"/><text x="42" y="24" fill="#c9b5a4" style="font-size:13px">~/stronger-timber</text>
{chr(10).join(rows)}
</svg>
"""
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "check.svg"), "w", encoding="utf-8") as f: f.write(svg)
print(f"check.svg: {len(svg) // 1024} KB, {len(lines)} lines, all shown at {t:.1f} s of {T:g}")
