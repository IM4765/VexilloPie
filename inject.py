import json
from pathlib import Path

root = Path(".")
target = root / "templates" / "my-app" / "index.html"
pack_path = root / "packs" / "flags-pack.json"

if not target.exists():
    raise FileNotFoundError(f"Missing {target}")

html = target.read_text(encoding="utf-8")

pack_entries = []
if pack_path.exists():
    raw_pack = json.loads(pack_path.read_text(encoding="utf-8"))
    items = raw_pack if isinstance(raw_pack, list) else next(
        (v for v in raw_pack.values() if isinstance(v, list)), []
    )
    for idx, item in enumerate(items, start=1000):
        colors = item.get("colors") or []
        norm_colors = []
        for c in colors:
            norm_colors.append({
                "hue": c.get("hue") or c.get("name") or c.get("label") or "Color",
                "hex": c.get("hex") or "#38BDF8",
                "pct": int(c.get("pct") or c.get("percentage") or c.get("share") or 25),
                "meaning": c.get("meaning") or f"{item.get('name', 'Flag')} color share."
            })
        if not norm_colors:
            norm_colors = [{"hue": "Primary", "hex": "#38BDF8", "pct": 100, "meaning": "Flag field."}]
        pack_entries.append({
            "id": item.get("id", idx),
            "name": item.get("name", f"Flag {idx}"),
            "region": item.get("region") or item.get("continent") or "Europe",
            "capital": item.get("capital") or item.get("era") or "Capital",
            "ciaSlug": item.get("ciaSlug") or str(item.get("name", "country")).lower().replace(" ", "-"),
            "iso2": item.get("iso2") or "un",
            "adopted": item.get("adopted") or item.get("era") or "Modern",
            "ratio": item.get("ratio") or "2:3",
            "layout": item.get("layout") or "triband_chakra",
            "colors": norm_colors,
            "symbols": item.get("symbols") or [{"name": item.get("category") or "Emblem", "meaning": "National emblem."}],
            "context": item.get("context") or f"{item.get('name', 'Flag')} entry from offline flag pack."
        })

marker = "const RAW_DATASET = ["
pos = html.find(marker)
if pos == -1:
    raise RuntimeError("Could not find 'const RAW_DATASET = [' in templates/my-app/index.html")

insert_pos = pos + len(marker)
if pack_entries:
    snippet = "\n" + ",\n".join(json.dumps(e, ensure_ascii=False) for e in pack_entries) + ","
    html = html[:insert_pos] + snippet + html[insert_pos:]

target.write_text(html, encoding="utf-8")
print(f"Injected {len(pack_entries)} entries from packs/flags-pack.json into {target}")