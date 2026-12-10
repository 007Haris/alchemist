"""Make static instances of the bundled variable fonts (Chrome embeds variable fonts as Type3, which print poorly).
Writes FAMILY-Regular/Medium/SemiBold/Bold(+Italic).ttf next to the variable file, then moves the variable file to variable/."""
import re, sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

FONTS = Path(__file__).resolve().parent.parent / "assets" / "fonts"
NAMES = {400: "Regular", 500: "Medium", 600: "SemiBold", 700: "Bold"}
for vf in sorted(FONTS.glob("*/*[[]*.ttf")):
    f = TTFont(vf)
    axes = {a.axisTag: (a.minValue, a.maxValue) for a in f["fvar"].axes}
    base, italic = re.match(r"([^-\[]+)(-Italic)?", vf.name).groups()
    for w, name in NAMES.items():
        lo, hi = axes.get("wght", (400, 400))
        if not lo <= w <= hi:
            continue
        loc = {"wght": w}
        if "opsz" in axes: loc["opsz"] = min(max(12, axes["opsz"][0]), axes["opsz"][1])
        if "wdth" in axes: loc["wdth"] = 100
        for tag in ("SOFT", "WONK"):
            if tag in axes: loc[tag] = 0
        out = vf.parent / f"{base}-{name}{'Italic' if italic else ''}.ttf"
        inst = instantiateVariableFont(TTFont(vf), loc, updateFontNames=False)
        inst.save(out)
    (vf.parent / "variable").mkdir(exist_ok=True)
    vf.rename(vf.parent / "variable" / vf.name)
    print("static:", vf.parent.name)
