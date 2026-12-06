#!/usr/bin/env python3
"""Generate qt6ct/qt5ct palettes and KDE colour schemes from EasySur tokens."""
import colorsys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

LIGHT = dict(
    window="#f5f5f5", window_text="#242424", base="#ffffff", text="#363636",
    button="#ffffff", button_text="#242424", highlight="#0860f2",
    highlighted_text="#ffffff", link="#3484e2", link_visited="#4f4f4f",
    placeholder="#8a8a8a", tooltip_base="#ffffff", tooltip_text="#242424",
    light="#ffffff", midlight="#f0f0f0", dark="#b7b7b7", mid="#d0d0d0",
    shadow="#b7b7b7", alt_base="#fafafa",
)
ACCENTS = {
    "default": "#0860F2",
    "blue": "#2E7CF7",
    "purple": "#9A57A3",
    "pink": "#E55E9C",
    "red": "#ED5F5D",
    "orange": "#E9873A",
    "yellow": "#F3BA4B",
    "green": "#79B757",
    "grey": "#8C8C8C",
}

NORD_LIGHT = dict(
    window="#f3f4f6", window_text="#1e222a", base="#fbfcfd", text="#2b303b",
    button="#fbfcfd", button_text="#1e222a", highlight="#5271ad",
    highlighted_text="#ffffff", link="#4c7bd9", link_visited="#5b6b86",
    placeholder="#7c8698", tooltip_base="#fbfcfd", tooltip_text="#1e222a",
    light="#fbfcfd", midlight="#f0f2f5", dark="#b3bccb", mid="#cfd5df",
    shadow="#b3bccb", alt_base="#f8f9fb",
)
NORD_DARK = dict(
    window="#2b303b", window_text="#d9dce3", base="#252932", text="#d3d7df",
    button="#343a47", button_text="#d9dce3", highlight="#5271ad",
    highlighted_text="#ffffff", link="#6f9be0", link_visited="#a2abbc",
    placeholder="#8994a9", tooltip_base="#252932", tooltip_text="#d9dce3",
    light="#3d4453", midlight="#383f4d", dark="#1d2025", mid="#262a34",
    shadow="#1d2025", alt_base="#2a2e39",
)
NORD_ACCENTS = {
    "default": "#5271ad",
    "blue": "#4c7bd9",
    "purple": "#b57daa",
    "pink": "#cd7092",
    "red": "#c35b65",
    "orange": "#d0846c",
    "yellow": "#e4b558",
    "green": "#82ac5d",
    "grey": "#8999a9",
}

DARK = dict(
    window="#333333", window_text="#dedede", base="#242424", text="#dadada",
    button="#3a3a3a", button_text="#dedede", highlight="#0860f2",
    highlighted_text="#ffffff", link="#3484e2", link_visited="#b5b5b5",
    placeholder="#8a8a8a", tooltip_base="#2a2a2a", tooltip_text="#dedede",
    light="#4a4a4a", midlight="#454545", dark="#1f1f1f", mid="#2e2e2e",
    shadow="#191919", alt_base="#2d2d2d",
)


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, ratio):
    """ratio 0 -> a, 1 -> b"""
    ar, ag, ab = rgb(a)
    br, bg, bb = rgb(b)
    return "#%02x%02x%02x" % (
        round(ar + (br - ar) * ratio),
        round(ag + (bg - ag) * ratio),
        round(ab + (bb - ab) * ratio),
    )


def argb(h, alpha=0xff):
    return "#%02x%s" % (alpha, h.lstrip("#"))


def roles(p, inactive=False, disabled=False):
    win = p["window"]
    if disabled:
        fg = mix(p["window_text"], win, 0.52)
        text = mix(p["text"], win, 0.52)
        btn_text = mix(p["button_text"], p["button"], 0.52)
        highlight = mix(p["highlight"], win, 0.55)
        hi_text = mix(p["highlighted_text"], highlight, 0.35)
        link = mix(p["link"], win, 0.55)
        visited = mix(p["link_visited"], win, 0.55)
        placeholder = mix(p["placeholder"], win, 0.35)
    elif inactive:
        fg = mix(p["window_text"], win, 0.18)
        text = mix(p["text"], win, 0.12)
        btn_text = mix(p["button_text"], p["button"], 0.15)
        highlight, hi_text = p["highlight"], p["highlighted_text"]
        link, visited, placeholder = p["link"], p["link_visited"], p["placeholder"]
    else:
        fg, text, btn_text = p["window_text"], p["text"], p["button_text"]
        highlight, hi_text = p["highlight"], p["highlighted_text"]
        link, visited, placeholder = p["link"], p["link_visited"], p["placeholder"]

    # Qt palette order: WindowText, Button, Light, Midlight, Dark, Mid, Text,
    # BrightText, ButtonText, Base, Window, Shadow, Highlight, HighlightedText,
    # Link, LinkVisited, AlternateBase, NoRole, ToolTipBase, ToolTipText,
    # PlaceholderText, Accent
    return [
        argb(fg), argb(p["button"]), argb(p["light"]), argb(p["midlight"]),
        argb(p["dark"]), argb(p["mid"]), argb(text), argb("#ffffff"),
        argb(btn_text), argb(p["base"]), argb(win), argb(p["shadow"]),
        argb(highlight), argb(hi_text), argb(link), argb(visited),
        argb(p["alt_base"]), argb("#000000"), argb(p["tooltip_base"]),
        argb(p["tooltip_text"]), argb(placeholder), argb(p["highlight"]),
    ]


def write_qtct(path, p, count):
    groups = []
    for key, kw in (("active_colors", {}),
                    ("disabled_colors", {"disabled": True}),
                    ("inactive_colors", {"inactive": True})):
        groups.append(f"{key}=" + ", ".join(roles(p, **kw)[:count]))
    path.write_text("[ColorScheme]\n" + "\n".join(groups) + "\n")
    print("wrote", path)


def adjust_lightness(h, delta):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hh, ll, ss = colorsys.rgb_to_hls(r, g, b)
    ll = max(0.0, min(1.0, ll + delta))
    r, g, b = colorsys.hls_to_rgb(hh, ll, ss)
    return "#%02x%02x%02x" % (round(r * 255), round(g * 255), round(b * 255))


def colour_scheme(p, dark, name=None):
    def c(value):
        return ",".join(str(x) for x in rgb(value))

    win = p["window"]
    fg = p["window_text"]
    base = p["base"]
    text = p["text"]
    hi = p["highlight"]
    hit = p["highlighted_text"]
    inactive_fg = mix(p["window_text"], win, 0.45)
    inactive_text = mix(p["text"], win, 0.35)
    button_alt = mix(p["button"], win, 0.12)
    header_alt = mix(p["window"], base, 0.35)
    header_inactive = mix(p["window"], base, 0.25)
    selection_alt = mix(p["highlight"], base, 0.18)
    selection_inactive = mix(hit, hi, 0.45)
    selection_visited = mix(hit, hi, 0.25)
    tooltip_inactive = mix(p["tooltip_text"], p["tooltip_base"], 0.45)
    if name is None:
        name = "EasySurDark" if dark else "EasySur"
    hover = adjust_lightness(hi, 0.08)

    return f"""[ColorEffects:Disabled]
Color=56,56,56
ColorAmount=0
ColorEffect=0
ContrastAmount=0.65
ContrastEffect=1
IntensityAmount=0.1
IntensityEffect=2

[ColorEffects:Inactive]
ChangeSelectionColor=true
Color=112,111,110
ColorAmount=0.025
ColorEffect=2
ContrastAmount=0.1
ContrastEffect=2
Enable=false
IntensityAmount=0
IntensityEffect=0

[Colors:Button]
BackgroundAlternate={c(button_alt)}
BackgroundNormal={c(p['button'])}
DecorationFocus={c(hi)}
DecorationHover={c(hover)}
ForegroundActive={c(p['link'])}
ForegroundInactive={c(inactive_fg)}
ForegroundLink={c(p['link'])}
ForegroundNegative=218,68,83
ForegroundNeutral=233,135,58
ForegroundNormal={c(fg)}
ForegroundPositive=121,183,87
ForegroundVisited={c(p['link_visited'])}

[Colors:Complementary]
BackgroundAlternate={c(mix(win, base, .2))}
BackgroundNormal={c(win)}
DecorationFocus={c(hi)}
DecorationHover={c(hover)}
ForegroundActive={c(p['link'])}
ForegroundInactive={c(inactive_fg)}
ForegroundLink={c(p['link'])}
ForegroundNegative=237,95,93
ForegroundNeutral=233,135,58
ForegroundNormal={c(hit)}
ForegroundPositive=121,183,87
ForegroundVisited={c(p['link_visited'])}

[Colors:Header]
BackgroundAlternate={c(header_alt)}
BackgroundNormal={c(win)}
DecorationFocus={c(hi)}
DecorationHover={c(hover)}
ForegroundActive={c(p['link'])}
ForegroundInactive={c(inactive_fg)}
ForegroundLink={c(p['link'])}
ForegroundNegative=218,68,83
ForegroundNeutral=233,135,58
ForegroundNormal={c(fg)}
ForegroundPositive=121,183,87
ForegroundVisited={c(p['link_visited'])}

[Colors:Header][Inactive]
BackgroundAlternate={c(header_alt)}
BackgroundNormal={c(header_inactive)}
DecorationFocus={c(hi)},150
DecorationHover={c(hover)}
ForegroundActive={c(p['link'])},150
ForegroundInactive={c(inactive_fg)},150
ForegroundLink={c(p['link'])}
ForegroundNegative=218,68,83
ForegroundNeutral=233,135,58
ForegroundNormal={c(fg)},150
ForegroundPositive=121,183,87
ForegroundVisited={c(p['link_visited'])}

[Colors:Selection]
BackgroundAlternate={c(selection_alt)}
BackgroundNormal={c(hi)}
DecorationFocus={c(hit)}
DecorationHover={c(hover)}
ForegroundActive={c(hit)}
ForegroundInactive={c(selection_inactive)}
ForegroundLink=253,188,75
ForegroundNegative=218,68,83
ForegroundNeutral=233,135,58
ForegroundNormal={c(hit)}
ForegroundPositive=121,183,87
ForegroundVisited={c(selection_visited)}

[Colors:Tooltip]
BackgroundAlternate={c(p['tooltip_base'])}
BackgroundNormal={c(p['tooltip_base'])}
DecorationFocus={c(hi)}
DecorationHover={c(hover)}
ForegroundActive={c(p['link'])}
ForegroundInactive={c(tooltip_inactive)}
ForegroundLink={c(p['link'])}
ForegroundNegative=218,68,83
ForegroundNeutral=233,135,58
ForegroundNormal={c(p['tooltip_text'])}
ForegroundPositive=121,183,87
ForegroundVisited={c(p['link_visited'])}

[Colors:View]
BackgroundAlternate={c(p['alt_base'])}
BackgroundNormal={c(base)}
DecorationFocus={c(hi)}
DecorationHover={c(hover)}
ForegroundActive={c(p['link'])}
ForegroundInactive={c(inactive_fg)}
ForegroundLink={c(p['link'])}
ForegroundNegative=218,68,83
ForegroundNeutral=233,135,58
ForegroundNormal={c(text)}
ForegroundPositive=121,183,87
ForegroundVisited={c(p['link_visited'])}

[Colors:Window]
BackgroundAlternate={c(header_alt)}
BackgroundNormal={c(win)}
DecorationFocus={c(hi)}
DecorationHover={c(hover)}
ForegroundActive={c(p['link'])}
ForegroundInactive={c(inactive_fg)}
ForegroundLink={c(p['link'])}
ForegroundNegative=218,68,83
ForegroundNeutral=233,135,58
ForegroundNormal={c(fg)}
ForegroundPositive=121,183,87
ForegroundVisited={c(p['link_visited'])}

[General]
ColorScheme={name}
Name={name}
shadeSortColumn=true

[KDE]
contrast=4

[WM]
activeBackground={c(mix(p['header_bg_top'], p['header_bg_bottom'], .5))}
activeBlend={c(p['header_fg'])}
activeForeground={c(p['header_fg'])}
inactiveBackground={c(p['header_bg_backdrop_top'])}
inactiveBlend={c(p['header_fg'])}
inactiveForeground={c(mix(p['header_fg'], p['header_bg_top'], .4))}
"""


SCHEMES = {
    "standard": {"light": LIGHT, "dark": DARK, "accents": ACCENTS,
                 "file": "", "kde": ""},
    "nord": {"light": NORD_LIGHT, "dark": NORD_DARK, "accents": NORD_ACCENTS,
             "file": "nord", "kde": "Nord"},
}


def main():
    for scheme_key, scheme in SCHEMES.items():
        for accent, accent_color in scheme["accents"].items():
            file_parts = []
            if scheme["file"]:
                file_parts.append(scheme["file"])
            if accent != "default":
                file_parts.append(accent)
            stem = "easysur" + ("-" + "-".join(file_parts) if file_parts else "")

            kde_suffix = ""
            if scheme["kde"]:
                kde_suffix += f"-{scheme['kde']}"
            if accent != "default":
                kde_suffix += f"-{accent}"

            for variant, base in (("light", scheme["light"]), ("dark", scheme["dark"])):
                p = dict(base, highlight=accent_color)
                palette = f"{stem}-{variant}.conf"
                write_qtct(ROOT / "src" / "qt6ct" / palette, p, 22)
                write_qtct(ROOT / "src" / "qt5ct" / palette, p, 21)

            if scheme_key == "nord":
                header_light = dict(header_bg_top="#e9ecf1", header_bg_bottom="#d3d9e3",
                                    header_bg_backdrop_top="#f0f3f6", header_fg="#2b303b")
                header_dark = dict(header_bg_top="#3a4150", header_bg_bottom="#262a34",
                                   header_bg_backdrop_top="#343a47", header_fg="#d9dce3")
            else:
                header_light = dict(header_bg_top="#f4f4f4", header_bg_bottom="#d9d9d9",
                                    header_bg_backdrop_top="#fafafa", header_fg="#3d3d3d")
                header_dark = dict(header_bg_top="#414141", header_bg_bottom="#2e2e2e",
                                   header_bg_backdrop_top="#3a3a3a", header_fg="#fdfdfd")

            l = dict(scheme["light"], highlight=accent_color, **header_light)
            d = dict(scheme["dark"], highlight=accent_color, **header_dark)
            light_name = f"EasySur{kde_suffix}"
            dark_name = f"EasySurDark{kde_suffix}"
            (ROOT / "src" / "color-schemes" / f"{light_name}.colors").write_text(
                colour_scheme(l, False, light_name))
            (ROOT / "src" / "color-schemes" / f"{dark_name}.colors").write_text(
                colour_scheme(d, True, dark_name))
    print("done")


if __name__ == "__main__":
    main()
