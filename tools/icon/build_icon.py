"""Builds the branded Free Download For Ever application and extension icons.

The square source artwork is rendered at each required size. Resource filenames stay mdm-*
inside the fork because the upstream Rust code embeds those paths; the artwork itself is original.
Run from the repository root: python -I tools/icon/build_icon.py
"""

from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "art" / "Free Download For Ever.png"
APP = ROOT / "crates" / "app" / "assets" / "icons" / "app"
EXT = ROOT / "extension" / "icons"
SIZES = [16, 20, 24, 32, 48, 64, 128, 256]


def main() -> None:
    src = Image.open(SRC).convert("RGBA")
    if src.width != src.height:
        raise ValueError(f"brand artwork must be square, got {src.size}")
    # Preserve the rounded-square silhouette and transparent corners of the brand artwork.
    icons = {size: src.resize((size, size), Image.Resampling.LANCZOS) for size in SIZES}
    APP.mkdir(parents=True, exist_ok=True)
    EXT.mkdir(parents=True, exist_ok=True)
    for size, icon in icons.items():
        icon.save(APP / f"mdm-{size}.png")
    big = icons[256]
    big.save(
        APP / "mdm.ico",
        sizes=[(s, s) for s in SIZES],
        append_images=[icons[s] for s in SIZES if s != 256],
    )
    for size in (16, 32, 48, 128):
        icons[size].save(EXT / f"icon-{size}.png")
    print("wrote", ", ".join(str(s) for s in SIZES), "+ branded app icon + extension icons")


if __name__ == "__main__":
    main()
