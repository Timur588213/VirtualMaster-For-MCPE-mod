import json
import shutil
import struct
import zlib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT.parent / 'dist'
DIST.mkdir(exist_ok=True)


def png_chunk(kind, data):
    body = kind + data
    return struct.pack('>I', len(data)) + body + struct.pack('>I', zlib.crc32(body) & 0xffffffff)


def make_icon(path):
    # Tiny original 64x64 RGBA icon; no external image libraries required.
    w = h = 64
    rows = []
    for y in range(h):
        row = bytearray([0])
        for x in range(w):
            inside = 5 <= x <= 58 and 5 <= y <= 58
            edge = inside and (x in (5, 58) or y in (5, 58))
            r, g, b, a = (38, 48, 68, 255) if inside else (25, 30, 42, 255)
            if edge:
                r, g, b = 115, 190, 255
            # Simple monitor outline and stand.
            if (13 <= x <= 50 and y in (14, 15, 39, 40)) or (x in (13, 14, 49, 50) and 14 <= y <= 40):
                r, g, b = 225, 238, 255
            if 30 <= x <= 33 and 40 <= y <= 48:
                r, g, b = 225, 238, 255
            if 23 <= x <= 40 and 48 <= y <= 50:
                r, g, b = 225, 238, 255
            # Green link motif.
            if (x-29)**2 + (y-31)**2 in range(20, 34):
                r, g, b = 100, 220, 180
            row.extend((r, g, b, a))
        rows.append(bytes(row))
    raw = b''.join(rows)
    data = b'\x89PNG\r\n\x1a\n'
    data += png_chunk(b'IHDR', struct.pack('>2I5B', w, h, 8, 6, 0, 0, 0))
    data += png_chunk(b'IDAT', zlib.compress(raw, 9))
    data += png_chunk(b'IEND', b'')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


bp = ROOT / 'VirtualMaster_Link_BP'
rp = ROOT / 'VirtualMaster_Link_RP'
make_icon(rp / 'textures' / 'items' / 'virtualmaster_link.png')
make_icon(bp / 'pack_icon.png')
make_icon(rp / 'pack_icon.png')
(rp / 'textures' / 'item_texture.json').write_text(json.dumps({
    'resource_pack_name': 'VirtualMaster Link Resources',
    'texture_name': 'atlas.items',
    'texture_data': {'virtualmaster_link': {'textures': 'textures/items/virtualmaster_link'}}
}, indent=2) + '\n', encoding='utf-8')

out = DIST / 'VirtualMaster-Link-Prototype.mcaddon'
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for folder in (bp, rp):
        for file in sorted(folder.rglob('*')):
            if file.is_file():
                z.write(file, file.relative_to(ROOT))
print(f'Created {out} ({out.stat().st_size} bytes)')
