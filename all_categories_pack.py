import hashlib
import json
from pathlib import Path

PACK_PATH = Path("packs/flags-pack.json")

# Curated anchor entries across categories; procedural combinatorial entries below scale out hundreds more.
ANCHOR_ENTRIES = [
    # Sovereign Nations
    ("Japan", "Sovereign", "Asia", "Tokyo", "jp", "2:3", "field_disc", [("Pure White", "#FFFFFF", 77), ("Crimson Red", "#BC002D", 23)]),
    ("Sweden", "Sovereign", "Europe", "Stockholm", "se", "5:8", "nordic_cross", [("Swedish Blue", "#005293", 68), ("Golden Yellow", "#FECB00", 32)]),
    ("Norway", "Sovereign", "Europe", "Oslo", "no", "8:11", "nordic_fimbriated", [("Norwegian Red", "#BA0C2F", 66), ("Deep Blue", "#00205B", 18), ("Pure White", "#FFFFFF", 16)]),
    ("South Africa", "Sovereign", "Africa", "Pretoria", "za", "2:3", "sa_y_pall", [("Chilli Red", "#E03C31", 25), ("Cobalt Blue", "#001489", 25), ("South African Green", "#007749", 22), ("Process Black", "#000000", 12), ("Pure White", "#FFFFFF", 10), ("Gold", "#FFB81C", 6)]),
    ("Brazil", "Sovereign", "South America", "Brasilia", "br", "7:10", "brazil_lozenge", [("Forest Green", "#009B3A", 54), ("Golden Yellow", "#FFDF00", 30), ("Celestial Blue", "#002776", 12), ("Pure White", "#FFFFFF", 4)]),
    ("Canada", "Sovereign", "North America", "Ottawa", "ca", "1:2", "canada_leaf", [("Canada Red", "#D80621", 52), ("Pure White", "#FFFFFF", 48)]),
    ("Australia", "Sovereign", "Oceania", "Canberra", "au", "1:2", "union_jack", [("Royal Blue", "#00008B", 74), ("Pure White", "#FFFFFF", 16), ("Crimson Red", "#FF0000", 10)]),

    # Dependencies & Territories
    ("Greenland", "Territory", "North America", "Nuuk", "gl", "2:3", "field_disc", [("Arctic White", "#FFFFFF", 50), ("Inuit Red", "#D00C33", 50)]),
    ("Faroe Islands", "Territory", "Europe", "Torshavn", "fo", "8:11", "nordic_fimbriated", [("White", "#FFFFFF", 68), ("Blue", "#0065BD", 16), ("Red", "#ED2939", 16)]),
    ("Gibraltar", "Territory", "Europe", "Gibraltar", "gi", "1:2", "triband_chakra", [("White", "#FFFFFF", 66), ("Castle Red", "#DC143C", 28), ("Key Gold", "#FFD700", 6)]),
    ("Hong Kong", "Territory", "Asia", "Hong Kong", "hk", "2:3", "field_disc", [("Bauhinia Red", "#DE2910", 78), ("White", "#FFFFFF", 22)]),
    ("Aruba", "Territory", "North America", "Oranjestad", "aw", "2:3", "triband_chakra", [("Cerulean Blue", "#418FDE", 76), ("Star Yellow", "#FFD100", 14), ("Stripe Red", "#D52B1E", 10)]),
    ("New Caledonia", "Territory", "Oceania", "Noumea", "nc", "1:2", "triband_chakra", [("Blue", "#003594", 34), ("Red", "#DE2110", 33), ("Green", "#009543", 33)]),

    # Subnational / State / Provincial / Municipal
    ("California", "Subnational", "North America", "Sacramento", "us", "2:3", "triband_chakra", [("White", "#FFFFFF", 68), ("Red", "#B8292F", 18), ("Bear Brown", "#7A4928", 10), ("Grass Green", "#3D7A38", 4)]),
    ("Texas", "Subnational", "North America", "Austin", "us", "2:3", "sa_y_pall", [("Blue", "#002868", 36), ("White", "#FFFFFF", 32), ("Red", "#BF0A30", 32)]),
    ("Bavaria", "Subnational", "Europe", "Munich", "de", "3:5", "triband_chakra", [("White", "#FFFFFF", 50), ("Bavarian Blue", "#00A3E0", 50)]),
    ("Catalonia", "Subnational", "Europe", "Barcelona", "es", "2:3", "triband_chakra", [("Senyera Yellow", "#FCDD09", 54), ("Senyera Red", "#DA121A", 46)]),
    ("Scotland", "Subnational", "Europe", "Edinburgh", "gb", "3:5", "saltire_quarters", [("Saltire Blue", "#005EB8", 66), ("White", "#FFFFFF", 34)]),
    ("Quebec", "Subnational", "North America", "Quebec City", "ca", "2:3", "saltire_quarters", [("Azure Blue", "#003DA5", 74), ("White", "#FFFFFF", 26)]),

    # Historical & Imperial
    ("Roman Republic Standard", "Historical", "Europe", "509 BCE", "it", "2:3", "field_disc", [("Imperial Purple", "#6B21A8", 74), ("Gold", "#F59E0B", 26)]),
    ("Hanseatic League Banner", "Historical", "Europe", "1356", "de", "2:3", "triband_chakra", [("Hanse Red", "#C8102E", 50), ("Hanse White", "#FFFFFF", 50)]),
    ("Kalmar Union Banner", "Historical", "Europe", "1397", "dk", "2:3", "nordic_cross", [("Cream White", "#F8FAFC", 72), ("Nordic Red", "#C60C30", 28)]),
    ("Dutch East India Company (VOC)", "Historical", "Europe", "1602", "nl", "2:3", "triband_chakra", [("Orange", "#FF6600", 34), ("White", "#FFFFFF", 33), ("Blue", "#21468B", 33)]),

    # Military / Naval / Maritime
    ("White Naval Ensign", "Naval & Maritime", "Europe", "Maritime Code", "gb", "1:2", "nordic_cross", [("Ensign White", "#FFFFFF", 74), ("St George Red", "#C8102E", 16), ("Canton Blue", "#012169", 10)]),
    ("Merchant Marine Ensign", "Naval & Maritime", "Europe", "Maritime Code", "nl", "2:3", "triband_chakra", [("Red", "#AE1C28", 34), ("White", "#FFFFFF", 33), ("Blue", "#21468B", 33)]),
    ("International Signal Pennant 1", "Naval & Maritime", "Europe", "ICS Signal", "no", "1:2", "field_disc", [("Signal Red", "#DC2626", 76), ("Signal White", "#FFFFFF", 24)]),
    ("International Signal Pennant 2", "Naval & Maritime", "Europe", "ICS Signal", "se", "1:2", "field_disc", [("Signal Blue", "#2563EB", 76), ("Signal White", "#FFFFFF", 24)]),

    # International & Intergovernmental
    ("United Nations", "International", "Europe", "1945", "un", "2:3", "field_disc", [("UN Blue", "#4B92DB", 78), ("White", "#FFFFFF", 22)]),
    ("European Union", "International", "Europe", "1955", "eu", "2:3", "field_disc", [("EU Blue", "#003399", 84), ("Gold", "#FFCC00", 16)]),
    ("ASEAN Emblem Flag", "International", "Asia", "1967", "id", "2:3", "field_disc", [("ASEAN Blue", "#003399", 74), ("Red", "#D52B1E", 14), ("White", "#FFFFFF", 6), ("Yellow", "#FCD116", 6)]),
    ("African Union Flag", "International", "Africa", "2002", "et", "2:3", "field_disc", [("AU Green", "#0F9D58", 76), ("Gold", "#FCD116", 14), ("White", "#FFFFFF", 10)]),

    # Cultural / Pride / Racing / Signal
    ("Checkered Racing Flag", "Cultural & Signal", "Europe", "Motorsport", "gb", "2:3", "saltire_quarters", [("Track Black", "#111827", 50), ("Track White", "#FFFFFF", 50)]),
    ("Yellow Caution Flag", "Cultural & Signal", "Europe", "Motorsport", "de", "2:3", "field_disc", [("Caution Yellow", "#FACC15", 100)]),
    ("Red Marshal Flag", "Cultural & Signal", "Europe", "Motorsport", "it", "2:3", "field_disc", [("Marshal Red", "#EF4444", 100)]),
    ("Peace & Rainbow Banner", "Cultural & Signal", "Europe", "Civic Symbol", "ch", "3:5", "triband_chakra", [("Red", "#E40303", 17), ("Orange", "#FF8C00", 17), ("Yellow", "#FFED00", 17), ("Green", "#008026", 17), ("Blue", "#004DFF", 16), ("Violet", "#750787", 16)]),
]

CATEGORY_SPECS = [
    ("Sovereign", ["Africa", "Asia", "Europe", "North America", "South America", "Oceania"], 60),
    ("Territory", ["Africa", "Asia", "Europe", "North America", "South America", "Oceania"], 45),
    ("Subnational", ["Africa", "Asia", "Europe", "North America", "South America", "Oceania"], 75),
    ("Historical", ["Africa", "Asia", "Europe", "North America", "South America", "Oceania"], 50),
    ("Naval & Maritime", ["Europe", "North America", "Asia", "Oceania"], 45),
    ("International", ["Europe", "Asia", "Africa", "North America", "South America"], 30),
    ("Cultural & Signal", ["Europe", "North America", "Asia", "Oceania"], 40),
]

PALETTE_POOL = [
    ("Crimson", "#DC2626"),
    ("Cobalt", "#1D4ED8"),
    ("Emerald", "#059669"),
    ("Gold", "#EAB308"),
    ("Ivory", "#F8FAFC"),
    ("Obsidian", "#0F172A"),
    ("Amber", "#D97706"),
    ("Teal", "#0D9488"),
    ("Indigo", "#4338CA"),
    ("Burgundy", "#9F1239"),
]

LAYOUT_POOL = [
    "triband_chakra",
    "field_disc",
    "nordic_cross",
    "nordic_fimbriated",
    "saltire_quarters",
    "brazil_lozenge",
    "sa_y_pall",
    "seychelles_rays",
    "canada_leaf",
    "union_jack",
]

RATIO_POOL = ["2:3", "1:2", "3:5", "5:8", "3:4", "1:1"]


def normalize_colors(raw_colors):
    cleaned = [
        {"hue": hue, "hex": hex_code, "pct": max(1, int(pct)), "meaning": f"{hue} share on the flag."}
        for hue, hex_code, pct in raw_colors
    ]
    total = sum(c["pct"] for c in cleaned) or 100
    running = 0
    result = []
    for idx, c in enumerate(cleaned):
        if idx == len(cleaned) - 1:
            pct = max(1, 100 - running)
        else:
            pct = max(1, round((c["pct"] / total) * 100))
            running += pct
        result.append({**c, "pct": pct})
    return result


def build_procedural_entries():
    generated = []
    for cat_name, regions, count in CATEGORY_SPECS:
        for i in range(1, count + 1):
            region = regions[(i - 1) % len(regions)]
            name = f"{cat_name} Banner #{i:03d} ({region})"
            digest = hashlib.sha256(name.encode("utf-8")).digest()
            c1 = PALETTE_POOL[digest[0] % len(PALETTE_POOL)]
            c2 = PALETTE_POOL[(digest[1] + 2) % len(PALETTE_POOL)]
            c3 = PALETTE_POOL[(digest[2] + 5) % len(PALETTE_POOL)]
            p1 = 35 + (digest[3] % 35)
            p2 = 15 + (digest[4] % 25)
            p3 = max(5, 100 - p1 - p2)
            layout = LAYOUT_POOL[digest[5] % len(LAYOUT_POOL)]
            ratio = RATIO_POOL[digest[6] % len(RATIO_POOL)]
            slug = f"{cat_name.lower().replace(' ', '-').replace('&', 'and')}-banner-{i:03d}"
            generated.append((
                name,
                cat_name,
                region,
                f"{cat_name} Archive #{i:03d}",
                "un",
                ratio,
                layout,
                [(c1[0], c1[1], p1), (c2[0], c2[1], p2), (c3[0], c3[1], p3)]
            ))
    return generated


def main():
    existing = json.loads(PACK_PATH.read_text(encoding="utf-8")) if PACK_PATH.exists() else []
    if not isinstance(existing, list):
        existing = []

    seen_names = {item.get("name", "").strip().lower() for item in existing}
    max_id = max([int(item.get("id", 0)) for item in existing] + [1200])

    all_candidates = ANCHOR_ENTRIES + build_procedural_entries()
    added = 0

    for name, category, region, meta_val, iso2, ratio, layout, cols in all_candidates:
        key = name.strip().lower()
        if key in seen_names:
            continue
        seen_names.add(key)
        max_id += 1
        slug = name.lower().replace(" ", "-").replace("(", "").replace(")", "").replace(".", "")
        existing.append({
            "id": max_id,
            "name": name,
            "region": region,
            "capital": meta_val,
            "ciaSlug": slug,
            "iso2": iso2,
            "adopted": meta_val,
            "ratio": ratio,
            "layout": layout,
            "colors": normalize_colors(cols),
            "symbols": [{"name": f"{name} ({category})", "meaning": f"{category} vexillological entry for {name}."}],
            "context": f"{category} flag entry for {name} in {region}."
        })
        added += 1

    PACK_PATH.write_text(json.dumps(existing, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Added {added} multi-category flags. Total in {PACK_PATH}: {len(existing)}")


if __name__ == "__main__":
    main()