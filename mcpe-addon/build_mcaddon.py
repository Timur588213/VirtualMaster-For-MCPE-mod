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

def write_png(path, w, h, pixel_fn):
    rows = []
    for y in range(h):
        row = bytearray([0])
        for x in range(w):
            row.extend(pixel_fn(x, y))
        rows.append(bytes(row))
    raw = b"".join(rows)
    data = b"\x89PNG\r\n\x1a\n"
    data += png_chunk(b"IHDR", struct.pack(">2I5B", w, h, 8, 6, 0, 0, 0))
    data += png_chunk(b"IDAT", zlib.compress(raw, 9))
    data += png_chunk(b"IEND", b"")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)

def make_icon(path, accent):
    def pixel(x, y):
        inside = 4 <= x <= 59 and 4 <= y <= 59
        r, g, b, a = (30, 39, 55, 255) if inside else (20, 25, 36, 255)
        if inside and (x in (4, 59) or y in (4, 59)):
            r, g, b = accent
        if path.stem in ("phone", "tablet"):
            if 20 <= x <= 43 and 9 <= y <= 54: r, g, b = accent
            if 23 <= x <= 40 and 14 <= y <= 48: r, g, b = (25, 33, 48)
        elif path.stem == "keyboard":
            if 10 <= x <= 53 and 25 <= y <= 45: r, g, b = accent
        elif path.stem == "mouse":
            if 21 <= x <= 42 and 12 <= y <= 53: r, g, b = accent
        else:
            if 12 <= x <= 51 and 12 <= y <= 40: r, g, b = accent
            if 16 <= x <= 47 and 16 <= y <= 36: r, g, b = (22, 30, 45)
        return (r, g, b, a)
    write_png(path, 64, 64, pixel)

bp = ROOT / "VirtualMaster_Link_BP"
rp = ROOT / "VirtualMaster_Link_RP"
icons = {
    "virtualmaster_link": (100, 220, 180),
    "computer": (90, 170, 255),
    "monitor": (120, 190, 255),
    "monitor_wide": (100, 205, 255),
    "monitor_retro": (180, 160, 255),
    "smart_tv": (95, 190, 255),
    "projector": (255, 205, 95),
    "projector_beam": (135, 205, 255),
    "wall_screen": (155, 190, 230),
    "tablet": (180, 145, 255),
    "phone": (90, 220, 190),
    "keyboard": (255, 190, 90),
    "mouse": (255, 130, 130),
}
for name, accent in icons.items():
    make_icon(rp / "textures" / "items" / f"{name}.png", accent)
make_icon(bp / "pack_icon.png", (100, 220, 180))
make_icon(rp / "pack_icon.png", (120, 190, 255))

# Shared pixel-art material atlas for the placed 3D devices.
def device_pixel(x, y):
    if y < 16:
        if x < 16: return (12, 20, 32, 255)       # glossy display
        if x < 32: return (65, 78, 95, 255)       # dark metal
        if x < 48: return (145, 160, 177, 255)    # silver trim
        return (32, 42, 56, 255)
    if y < 32:
        if x < 16: return (38, 52, 70, 255)
        if x < 32: return (95, 112, 132, 255)
        if x < 48: return (185, 198, 211, 255)
        return (20, 28, 40, 255)
    if y < 48:
        if x < 16: return (22, 31, 45, 255)
        if x < 32: return (70, 83, 101, 255)
        if x < 48: return (120, 135, 153, 255)
        return (45, 58, 75, 255)
    if x < 16: return (5, 12, 24, 255)
    if x < 32: return (38, 48, 62, 255)
    if x < 48: return (100, 115, 132, 255)
    return (14, 22, 34, 255)

write_png(rp / "textures" / "blocks" / "device_material.png", 64, 64, device_pixel)

# Soft translucent blue texture used by the projector light cone.
def beam_pixel(x, y):
    dx = abs(x - 31.5) / 31.5
    dy = abs(y - 31.5) / 31.5
    alpha = max(0, int(105 * (1 - max(dx, dy)) ** 1.5))
    return (135, 205, 255, alpha)

write_png(rp / "textures" / "blocks" / "projector_beam.png", 64, 64, beam_pixel)
(rp / "textures" / "terrain_texture.json").write_text(json.dumps({
    "resource_pack_name": "VirtualMaster Link Resources",
    "texture_name": "atlas.terrain",
    "padding": 8,
    "num_mip_levels": 4,
    "texture_data": {
        "vmlink:device_material": {"textures": "textures/blocks/device_material"},
    "vmlink:projector_beam": {"textures": "textures/blocks/projector_beam"}
    }
}, indent=2) + "\n", encoding="utf-8")

# 3D geometry is built from separate cuboids. Coordinates are within the Bedrock
# custom-block bounds; models are deliberately low-poly and readable in-world.
models = {
    "computer": [
        ([-6, 0, -6], [12, 13, 12], [16, 16]),
        ([-4, 13, -4], [8, 2, 8], [32, 16]),
    ],
    "monitor": [
        ([-7, 5, -1], [14, 9, 2], [0, 0]),
        ([-1, 1, -1], [2, 4, 2], [16, 16]),
        ([-5, 0, -3], [10, 1, 6], [32, 16]),
        ([-6, 6, -1.2], [12, 7, 0.3], [48, 0]),
    ],
    "monitor_wide": [
        ([-8, 6, -1], [16, 8, 2], [0, 0]),
        ([-1, 1, -1], [2, 5, 2], [16, 16]),
        ([-5, 0, -3], [10, 1, 6], [32, 16]),
        ([-7, 7, -1.2], [14, 6, 0.3], [48, 0]),
    ],
    "smart_tv": [
        ([-8, 4, -1], [16, 10, 2], [0, 0]),
        ([-1, 1, -1], [2, 3, 2], [16, 16]),
        ([-6, 0, -3], [12, 1, 6], [32, 16]),
        ([-7, 5, -1.2], [14, 8, 0.3], [48, 0]),
    ],
    "projector": [
        ([-6, 1, -5], [12, 5, 10], [16, 32]),
        ([-3, 2, -7], [6, 3, 2], [48, 0]),
        ([-2, 2, -7.3], [4, 2, 0.3], [0, 0]),
        ([-2, 6, -2], [4, 1, 4], [32, 16]),
    ],
    "projector_beam": [
        ([-6, 3, -8], [12, 6, 4], [0, 0]),
        ([-4, 4, -4], [8, 4, 4], [0, 0]),
        ([-2, 5, 0], [4, 2, 4], [0, 0]),
    ],
    "wall_screen": [
        ([-8, 1, -1], [16, 14, 1], [48, 0]),
        ([-7, 2, -1.2], [14, 12, 0.2], [0, 0]),
    ],
    "monitor_retro": [
        ([-7, 4, -3], [14, 10, 6], [16, 32]),
        ([-1, 1, -2], [2, 3, 4], [16, 16]),
        ([-5, 0, -3], [10, 1, 6], [32, 16]),
        ([-6, 5, -3.2], [12, 8, 0.3], [48, 0]),
    ],
    "tablet": [
        ([-6, 0, -7], [12, 1, 14], [0, 0]),
        ([-5, 1, -6], [10, 0.25, 12], [48, 0]),
    ],
    "phone": [
        ([-4, 0, -7], [8, 1, 14], [16, 32]),
        ([-3, 1, -6], [6, 0.2, 12], [48, 0]),
    ],
    "keyboard": [
        ([-7, 0, -4], [14, 1, 8], [16, 16]),
        ([-6, 1, -3], [12, 0.25, 6], [32, 32]),
    ],
    "mouse": [
        ([-3, 0, -5], [6, 2, 10], [32, 32]),
        ([-1, 2, -4], [2, 0.2, 4], [48, 16]),
    ],
    "virtualmaster_link": [
        ([-6, 0, -5], [12, 5, 10], [32, 32]),
        ([-4, 5, -3], [8, 1, 6], [48, 16]),
    ],
}

def make_geometry(name, cubes):
    return {
        "format_version": "1.12.0",
        "minecraft:geometry": [{
            "description": {
                "identifier": f"geometry.vmlink.{name}",
                "texture_width": 64,
                "texture_height": 64,
                "visible_bounds_width": 2,
                "visible_bounds_height": 2,
                "visible_bounds_offset": [0, 0.5, 0]
            },
            "bones": [{
                "name": "root",
                "pivot": [0, 0, 0],
                "cubes": [
                    {"origin": origin, "size": size, "uv": uv}
                    for origin, size, uv in cubes
                ]
            }]
        }]
    }

geometry_dir = rp / "models" / "blocks"
geometry_dir.mkdir(parents=True, exist_ok=True)
for name, cubes in models.items():
    (geometry_dir / f"{name}.geo.json").write_text(
        json.dumps(make_geometry(name, cubes), indent=2) + "\n", encoding="utf-8"
    )

# Replace the old hand-only items with placeable custom blocks using the same IDs.
items_dir = bp / "items"
if items_dir.exists():
    for old in items_dir.glob("*.json"):
        old.unlink()
blocks_dir = bp / "blocks"
blocks_dir.mkdir(parents=True, exist_ok=True)

for name in icons:
    block_texture = "vmlink:projector_beam" if name == "projector_beam" else "vmlink:device_material"
    block_render = "blend" if name == "projector_beam" else "opaque"
    block = {
        "format_version": "1.21.80",
        "minecraft:block": {
            "description": {
                "identifier": f"vmlink:{name}",
                "menu_category": {"category": "items"}
            },
            "components": {
                "minecraft:geometry": f"geometry.vmlink.{name if name in models else 'computer'}",
                "minecraft:material_instances": {
                    "*": {"texture": block_texture, "render_method": block_render}
                },
                "minecraft:item_visual": {
                    "geometry": f"geometry.vmlink.{name if name in models else 'computer'}",
                    "material_instances": {
                        "*": {"texture": "vmlink:device_material", "render_method": "opaque"}
                    }
                },
                "minecraft:collision_box": {
                    "origin": [-7, 0, -7],
                    "size": [14, 14, 14]
                },
                "minecraft:selection_box": {
                    "origin": [-8, 0, -8],
                    "size": [16, 16, 16]
                },
                "minecraft:destructible_by_mining": {"seconds_to_destroy": 0.8},
                **({"minecraft:light_emission": 12} if name == "projector" else {}),
                **({"minecraft:light_emission": 8} if name == "projector_beam" else {})
            }
        }
    }
    (blocks_dir / f"{name}.json").write_text(json.dumps(block, indent=2) + "\n", encoding="utf-8")

# Keep the item atlas for pack compatibility and existing hotbar icon references.
(rp / "textures" / "item_texture.json").write_text(json.dumps({
    "resource_pack_name": "VirtualMaster Link Resources",
    "texture_name": "atlas.items",
    "texture_data": {f"vmlink:{name}": {"textures": f"textures/items/{name}"} for name in icons}
}, indent=2) + "\n", encoding="utf-8")

# Bump pack versions on every release so Minecraft recognises updates.
for manifest_path in (bp / "manifest.json", rp / "manifest.json"):
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["header"]["version"] = [0, 3, 0]
    for module in manifest.get("modules", []):
        module["version"] = [0, 3, 0]
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\\n", encoding="utf-8")

out = DIST / "VirtualMaster-Link-Prototype.mcaddon"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for folder in (bp, rp):
        for file in sorted(folder.rglob("*")):
            if file.is_file():
                z.write(file, file.relative_to(ROOT))
print(f"Created {out} ({out.stat().st_size} bytes)")
