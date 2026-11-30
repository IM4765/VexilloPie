from pathlib import Path
from PIL import Image

src = Path("assets/ic_launcher.jpg")
res_dir = Path("android-wrapper/app/src/main/res")

if not src.exists():
    raise FileNotFoundError(f"Missing {src}")

sizes = {
    "mipmap-mdpi": 48,
    "mipmap-hdpi": 72,
    "mipmap-xhdpi": 96,
    "mipmap-xxhdpi": 144,
    "mipmap-xxxhdpi": 192,
}

base = Image.open(src).convert("RGBA")
w, h = base.size
side = min(w, h)
left = (w - side) // 2
top = (h - side) // 2
square = base.crop((left, top, left + side, top + side))

for ext in ("*.webp", "*.jpg"):
    for old in res_dir.rglob(ext):
        old.unlink()

for folder, px in sizes.items():
    out_folder = res_dir / folder
    out_folder.mkdir(parents=True, exist_ok=True)
    resized = square.resize((px, px), Image.Resampling.LANCZOS)
    resized.save(out_folder / "ic_launcher.png", format="PNG")
    resized.save(out_folder / "ic_launcher_round.png", format="PNG")
    print(f"Wrote {px}x{px} icons to {out_folder}")