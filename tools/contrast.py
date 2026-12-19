import sys
def lum(h):
    h = h.lstrip('#'); r, g, b = (int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)
def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True); return (la + 0.05) / (lb + 0.05)
PAIRS = [  # (name, text, background, "normal"|"large")  Lonar palette, Dec 2026
    ("Body on ivory",            "#141B26", "#F6F2EA", "normal"),
    ("Muted on ivory",           "#4B5361", "#F6F2EA", "normal"),
    ("Muted on stone",           "#4B5361", "#ECE6DA", "normal"),
    ("Copper text on ivory",     "#965629", "#F6F2EA", "normal"),
    ("Copper text on stone",     "#965629", "#ECE6DA", "normal"),
    ("Copper text on white",     "#965629", "#FFFFFF", "normal"),
    ("Navy heading on ivory",    "#0C2541", "#F6F2EA", "normal"),
    ("Copper light on navy deep","#E2A574", "#08182D", "normal"),
    ("Muted on navy deep",       "#AEB9C8", "#08182D", "normal"),
    ("White on navy deep",       "#F7F4EE", "#08182D", "normal"),
    ("Ink on copper button",     "#050F1D", "#C27A45", "normal"),
    ("White on navy button",     "#FFFFFF", "#0C2541", "normal"),
]
bad = 0
for name, fg, bg, size in PAIRS:
    r = ratio(fg, bg); need = 4.5 if size == "normal" else 3.0; ok = r >= need; bad += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {r:5.2f}:1  (need {need})  {name}  {fg} on {bg}")
sys.exit(1 if bad else 0)
