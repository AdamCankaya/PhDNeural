"""Rebuild the illustrated Commons assets from the approved team PNG."""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
TEAM = ROOT / "team"
SOURCE = TEAM / "basil-commons-team.png"
assert (
    sha256(SOURCE.read_bytes()).hexdigest()
    == "ba580947b6dde2bd122b0ee29047a46f0b3d4bd1624e455dc5ef06ff9340fe32"
)
art = Image.open(SOURCE).convert("RGBA")
banner = Image.new("RGB", (1536, 410), "#fff1dd")
banner.paste(art.crop((420, 0, 1116, 125)), (420, 0))
sheet = Image.new("RGB", (1120, 450), "#fff4e2")
draw = ImageDraw.Draw(sheet)
draw.rectangle((0, 222, 1120, 450), fill="#101831")
names = ["Atlas", "Ada", "Max", "Sentinel", "Sage", "Athena", "Clara"]
centers = [
    (196, 325),
    (575, 325),
    (950, 326),
    (1333, 326),
    (367, 766),
    (759, 767),
    (1155, 767),
]
for i, (name, (x, y)) in enumerate(zip(names, centers)):
    folder = ROOT / name.lower()
    folder.mkdir(exist_ok=True)
    face = art.crop((x - 186, y - 186, x + 186, y + 186))
    mask = Image.new("L", (1488, 1488))
    ImageDraw.Draw(mask).ellipse((4, 4, 1483, 1483), fill=255)
    face.putalpha(mask.resize(face.size, Image.Resampling.LANCZOS))
    for size, top in [(64, 357), (128, 226), (512, 6)]:
        pic = face.resize((size, size), Image.Resampling.LANCZOS)
        kind = "portrait" if size == 512 else "avatar"
        pic.save(folder / f"{kind}-{size}.png", optimize=True)
        if size == 512:
            badge = pic.resize((192, 192), Image.Resampling.LANCZOS)
            banner.paste(badge, (24 + i * 216, 136), badge)
            pic = pic.resize((154, 154), Image.Resampling.LANCZOS)
        sheet.paste(pic, (80 + 160 * i - pic.width // 2, top), pic)
    label = f"0{i + 1}  {name}"
    for canvas, at in [(sheet, (80 + 160 * i, 186)), (banner, (120 + 216 * i, 365))]:
        ImageDraw.Draw(canvas).text(
            at, label, anchor="mm", fill="#141c35", font=ImageFont.load_default(size=21)
        )
banner.save(TEAM / "basil-commons-banner.png", optimize=True)
sheet.save(TEAM / "contact-sheet.png", optimize=True)
