#!/usr/bin/env python3
"""Regenerate every PQBlocks image size from images/svg/logo.svg.

    python3 images/generate.py                       # rebuild everything under images/
    python3 images/generate.py --apply               # ...and copy the served files into docs/
    python3 images/generate.py --apply --profile ../.github --mcp ../pqblocks-mcp

Needs rsvg-convert (librsvg). Edit only images/svg/*.svg; everything else is generated.
"""
import argparse, pathlib, re, shutil, struct, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent
SVG = ROOT / "svg"
DARK, LIGHT = "#0f172a", "#ffffff"


def render(src, out, w, h=None, bg=None):
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["rsvg-convert", "-w", str(w), "-h", str(h or w)] + (["-b", bg] if bg else []) + [str(src), "-o", str(out)]
    subprocess.run(cmd, check=True)


def mark_shapes():
    """The four rects of the mark, from logo.svg."""
    text = (SVG / "logo.svg").read_text()
    shapes = re.search(r"</defs>(.*)</svg>", text, re.S).group(1)
    assert shapes.count("<rect") == 4, "logo.svg must hold exactly four rects"
    return shapes


def sync_banners():
    """Redraw the mark inside the banners from logo.svg (gradient id g -> lg)."""
    group = re.compile(r'(<g transform="translate\(96,104\) scale\(2\)">).*?(</g>)', re.S)
    shapes = mark_shapes().replace("url(#g)", "url(#lg)").replace("\n  <", "\n    <")
    for name in ("banner-dark.svg", "banner-light.svg"):
        p = SVG / name
        t = p.read_text()
        assert group.search(t), name
        p.write_text(group.sub(lambda m: m.group(1) + shapes + "  " + m.group(2), t))


def sync_card():
    """Redraw the mark inside the share card from logo.svg."""
    p = SVG / "og-image.svg"
    defs_and_shapes = re.search(r"(<defs>.*)</svg>", (SVG / "logo.svg").read_text(), re.S).group(1)
    t = p.read_text()
    p.write_text(re.sub(r'(<g transform="translate\(110,215\) scale\(4\.2\)">).*?(</g>)',
                        lambda m: m.group(1) + defs_and_shapes + m.group(2), t, flags=re.S))


def padded(src, out, size, scale, bg=DARK):
    """Mark centred on a solid square with margin: avatars (circle crop) and maskable app icons."""
    tmp = out.with_suffix(".tmp.svg")
    inner = re.sub(r"<svg[^>]*>|</svg>", "", src.read_text())
    off = size * (1 - scale) / 2
    tmp.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">'
                   f'<rect width="{size}" height="{size}" fill="{bg}"/>'
                   f'<g transform="translate({off},{off}) scale({size * scale / 48})">{inner}</g></svg>')
    render(tmp, out, size)
    tmp.unlink()


def write_ico(sizes, out):
    imgs = [(n, (ROOT / "icons" / f"favicon-{n}.png").read_bytes()) for n in sizes]
    head = struct.pack("<HHH", 0, 1, len(imgs))
    off, entries, data = 6 + 16 * len(imgs), b"", b""
    for n, blob in imgs:
        entries += struct.pack("<BBBBHHII", n, n, 0, 0, 1, 32, len(blob), off + len(data))
        data += blob
    out.write_bytes(head + entries + data)


def build():
    sync_banners()
    sync_card()
    logo = SVG / "logo.svg"
    for n in (16, 32, 48, 64, 96, 128, 180, 192, 256, 384, 400, 512, 1024):
        render(logo, ROOT / "png" / f"logo-{n}.png", n)                       # transparent
    for n in (256, 512, 1024):
        render(logo, ROOT / "png" / f"logo-dark-{n}.png", n, bg=DARK)
        render(logo, ROOT / "png" / f"logo-light-{n}.png", n, bg=LIGHT)
    for n in (16, 32, 48):
        render(logo, ROOT / "icons" / f"favicon-{n}.png", n)
    write_ico((16, 32, 48), ROOT / "icons" / "favicon.ico")
    render(logo, ROOT / "icons" / "apple-touch-icon-180.png", 180, bg=DARK)
    for n in (192, 512):
        render(logo, ROOT / "icons" / f"icon-{n}.png", n, bg=DARK)
    padded(logo, ROOT / "icons" / "maskable-512.png", 512, 0.7)
    padded(logo, ROOT / "icons" / "avatar-500.png", 500, 0.7)
    padded(logo, ROOT / "icons" / "avatar-1024.png", 1024, 0.7)
    render(logo, ROOT / "icons" / "plugin-icon-512.png", 512, bg=DARK)
    card = SVG / "og-image.svg"
    render(card, ROOT / "social" / "og-image-1200x630.png", 1200, 630)
    wide = card.read_text().replace('width="1200" height="630" viewBox="0 0 1200 630"', 'width="1280" height="640" viewBox="-40 -5 1280 640"')
    wide = wide.replace('<rect width="1200" height="630" fill="url(#bg)"/>', '<rect x="-40" y="-5" width="1280" height="640" fill="url(#bg)"/>')
    tmp = ROOT / "social" / "tmp.svg"
    tmp.parent.mkdir(exist_ok=True)
    tmp.write_text(wide)
    render(tmp, ROOT / "social" / "github-social-preview-1280x640.png", 1280, 640)
    tmp.unlink()
    for theme in ("dark", "light"):
        for w, h in ((1280, 320), (2560, 640)):
            render(SVG / f"banner-{theme}.svg", ROOT / "banners" / f"banner-{theme}-{w}x{h}.png", w, h)
        shutil.copy(SVG / f"banner-{theme}.svg", ROOT / "banners" / f"banner-{theme}.svg")


def apply(docs, profile, mcp):
    a = docs / "assets"
    for n in ("logo.svg", "banner-dark.svg", "banner-light.svg", "og-image.svg"):
        shutil.copy(SVG / n, a / n)
    shutil.copy(SVG / "logo.svg", a / "favicon.svg")
    shutil.copy(ROOT / "social" / "og-image-1200x630.png", a / "og-image.png")
    shutil.copy(ROOT / "icons" / "favicon.ico", docs / "favicon.ico")
    shutil.copy(ROOT / "icons" / "apple-touch-icon-180.png", docs / "apple-touch-icon.png")
    for src, name in (("png/logo-256.png", "logo-256.png"), ("png/logo-512.png", "logo-512.png"), ("png/logo-1024.png", "logo-1024.png"),
                      ("png/logo-dark-512.png", "logo-dark-512.png"), ("icons/favicon-16.png", "favicon-16.png"),
                      ("icons/favicon-32.png", "favicon-32.png"), ("icons/favicon-48.png", "favicon-48.png"),
                      ("icons/icon-192.png", "icon-192.png"), ("icons/icon-512.png", "icon-512.png")):
        shutil.copy(ROOT / src, a / "logo" / name)
    shutil.copy(ROOT / "png" / "logo-dark-1024.png", a / "logo" / "logo-dark-1024.png")
    if profile:
        for theme in ("dark", "light"):
            shutil.copy(SVG / f"banner-{theme}.svg", pathlib.Path(profile) / "profile" / "assets" / f"banner-{theme}.svg")
    if mcp:
        shutil.copy(ROOT / "png" / "logo-400.png", pathlib.Path(mcp) / "assets" / "pqblocks-logo-400.png")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apply", action="store_true", help="copy the served files into docs/")
    ap.add_argument("--profile", help="path to a clone of PQBlocks/.github (updates its banners)")
    ap.add_argument("--mcp", help="path to a clone of PQBlocks/pqblocks-mcp (updates assets/pqblocks-logo-400.png)")
    args = ap.parse_args()
    if not shutil.which("rsvg-convert"):
        sys.exit("rsvg-convert not found (install librsvg)")
    build()
    if args.apply or args.profile or args.mcp:
        apply(ROOT.parent / "docs", args.profile, args.mcp)
    print("done")
