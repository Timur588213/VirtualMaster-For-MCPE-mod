import json
import struct
import zlib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT.parent / "dist"
DIST.mkdir(exist_ok=True)

def png_chunk(kind, data):
    body = kind + data
    return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xffffffff)

def make_icon(path, accent):
    w = h = 64
    rows = []
    for y in range(h):
        row = bytearray([0])
        for x in range(w):
            inside = 4 <= x <= 59 and 4 <= y <= 59
            r, g, b, a = (30, 39, 55, 255) if inside else (20, 25, 36, 255)
            if inside and (x in (4, 59) or y in (4, 59)):
                r, g, b = accent
            # Device screen
            if (12 <= x <= 51 and y in (12, 13, 39, 40)) or (x in (12, 13, 50, 51) and 12 <= y <= 40):
                r, g, b = (225, 238, 255)
            if 30 <= x <= 33 and 40 <= y <= 48:
                r, g, b = (225, 238, 255)
            if 23 <= x <= 40 and 48 <= y <= 50:
                r, g, b = (225, 238, 255)
            # Distinct simple silhouettes for handhelds and peripherals
            name = path.stem
            if name in ("phone", "tablet"):
                if 20 <= x <= 43 and 9 <= y <= 54:
                    r, g, b = accent
                if 23 <= x <= 40 and 14 <= y <= 48:
                    r, g, b = (25, 33, 48)
                if 29 <= x <= 34 and 50 <= y <= 52:
                    r, g, b = (235, 240, 255)
            elif name == "keyboard":
                if 10 <= x <= 53 and 25 <= y <= 45:
                    r, g, b = accent
                if 14 <= x <= 49 and 30 <= y <= 32:
                    r, g, b = (235, 240, 255)
                if 14 <= x <= 49 and 36 <= y <= 38:
                    r, g, b = (235, 240, 255)
            elif name == "mouse":
                if 21 <= x <= 42 and 12 <= y <= 53:
                    r, g, b = accent
                if 30 <= x <= 33 and 13 <= y <= 25:
                    r, g, b = (235, 240, 255)
            elif name == "computer":
                if 10 <= x <= 53 and 10 <= y <= 43:
                    r, g, b = accent
                if 14 <= x <= 49 and 14 <= y <= 38:
                    r, g, b = (22, 30, 45)
                if 25 <= x <= 38 and 45 <= y <= 53:
                    r, g, b = (225, 238, 255)
            row.extend((r, g, b, a))
        rows.append(bytes(row))
    raw = b"".join(rows)
    data = b"\\x89PNG\\r\\n\\x1a\\n"
    data += png_chunk(b"IHDR", struct.pack(">2I5B", w, h, 8, 6, 0, 0, 0))
    data += png_chunk(b"IDAT", zlib.compress(raw, 9))
    data += png_chunk(b"IEND", b"")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)

bp = ROOT / "VirtualMaster_Link_BP"
rp = ROOT / "VirtualMaster_Link_RP"
icons = {
    "virtualmaster_link": (100, 220, 180),
    "computer": (90, 170, 255),
    "monitor": (120, 190, 255),
    "tablet": (180, 145, 255),
    "phone": (90, 220, 190),
    "keyboard": (255, 190, 90),
    "mouse": (255, 130, 130),
}
for name, accent in icons.items():
    make_icon(rp / "textures" / "items" / f"{name}.png", accent)
make_icon(bp / "pack_icon.png", (100, 220, 180))
make_icon(rp / "pack_icon.png", (120, 190, 255))
(rp / "textures" / "item_texture.json").write_text(json.dumps({
    "resource_pack_name": "VirtualMaster Link Resources",
    "texture_name": "atlas.items",
    "texture_data": {name: {"textures": f"textures/items/{name}"} for name in icons}
}, indent=2) + "\\n", encoding="utf-8")

out = DIST / "VirtualMaster-Link-Prototype.mcaddon"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for folder in (bp, rp):
        for file in sorted(folder.rglob("*")):
            if file.is_file():
                z.write(file, file.relative_to(ROOT))
print(f"Created {out} ({out.stat().st_size} bytes)")
