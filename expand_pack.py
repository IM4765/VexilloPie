import json
from pathlib import Path

PACK_PATH = Path("packs/flags-pack.json")

# Extra flag sets: (name, category, region, capital_or_era, iso2, ratio, layout, [(hue, hex, pct), ...])
EXTRA_FLAGS = [
    # Territories & Dependencies
    ("Greenland", "Territory", "North America", "Nuuk", "gl", "2:3", "field_disc", [("White", "#FFFFFF", 50), ("Red", "#D00C33", 50)]),
    ("Faroe Islands", "Territory", "Europe", "Tórshavn", "fo", "8:11", "nordic_fimbriated", [("White", "#FFFFFF", 68), ("Blue", "#0065BD", 16), ("Red", "#ED2939", 16)]),
    ("Puerto Rico", "Territory", "North America", "San Juan", "pr", "2:3", "sa_y_pall", [("Red", "#ED0000", 42), ("White", "#FFFFFF", 32), ("Blue", "#0050F0", 26)]),
    ("Guam", "Territory", "Oceania", "Hagåtña", "gu", "22:41", "field_disc", [("Navy Blue", "#002F6C", 72), ("Red", "#C8102E", 14), ("Sky Blue", "#0077C8", 14)]),
    ("Bermuda", "Territory", "North America", "Hamilton", "bm", "1:2", "union_jack", [("Red", "#CF142B", 74), ("White", "#FFFFFF", 14), ("Blue", "#012169", 12)]),
    ("Cayman Islands", "Territory", "North America", "George Town", "ky", "1:2", "union_jack", [("Royal Blue", "#00247D", 76), ("White", "#FFFFFF", 14), ("Red", "#C8102E", 10)]),
    ("Gibraltar", "Territory", "Europe", "Gibraltar", "gi", "1:2", "triband_chakra", [("White", "#FFFFFF", 66), ("Red", "#DC143C", 28), ("Gold", "#FFD700", 6)]),
    ("Hong Kong", "Territory", "Asia", "Hong Kong", "hk", "2:3", "field_disc", [("Red", "#DE2910", 78), ("White", "#FFFFFF", 22)]),
    ("Macau", "Territory", "Asia", "Macau", "mo", "2:3", "field_disc", [("Green", "#067662", 78), ("White", "#FFFFFF", 22)]),
    ("Aruba", "Territory", "North America", "Oranjestad", "aw", "2:3", "triband_chakra", [("Cerulean Blue", "#418FDE", 76), ("Yellow", "#FFD100", 14), ("Red", "#D52B1E", 10)]),
    ("Curacao", "Territory", "North America", "Willemstad", "cw", "2:3", "triband_chakra", [("Sapphire Blue", "#002B7F", 76), ("Yellow", "#F9E814", 14), ("White", "#FFFFFF", 10)]),
    ("Sint Maarten", "Territory", "North America", "Philipsburg", "sx", "2:3", "sa_y_pall", [("Red", "#C8102E", 38), ("Blue", "#21468B", 38), ("White", "#FFFFFF", 24)]),
    ("American Samoa", "Territory", "Oceania", "Pago Pago", "as", "1:2", "seychelles_rays", [("Navy Blue", "#00205B", 54), ("Red", "#BA0C2F", 24), ("White", "#FFFFFF", 22)]),
    ("Northern Mariana Islands", "Territory", "Oceania", "Saipan", "mp", "1:2", "field_disc", [("Sky Blue", "#4D88C7", 80), ("Grey Stone", "#8C9298", 12), ("White", "#FFFFFF", 8)]),
    ("New Caledonia", "Territory", "Oceania", "Nouméa", "nc", "1:2", "triband_chakra", [("Blue", "#003594", 34), ("Red", "#DE2110", 33), ("Green", "#009543", 33)]),
    ("French Polynesia", "Territory", "Oceania", "Papeete", "pf", "2:3", "triband_chakra", [("Red", "#E0112D", 50), ("White", "#FFFFFF", 36), ("Gold", "#FCD116", 14)]),
    ("Cook Islands", "Territory", "Oceania", "Avarua", "ck", "1:2", "union_jack", [("Royal Blue", "#00247D", 74), ("White", "#FFFFFF", 26)]),
    ("Niue", "Territory", "Oceania", "Alofi", "nu", "1:2", "union_jack", [("Golden Yellow", "#FCD116", 74), ("Blue", "#00247D", 16), ("Red", "#CE1126", 10)]),
    ("Falkland Islands", "Territory", "South America", "Stanley", "fk", "1:2", "union_jack", [("Navy Blue", "#00247D", 76), ("White", "#FFFFFF", 14), ("Red", "#C8102E", 10)]),
    ("Aland Islands", "Territory", "Europe", "Mariehamn", "ax", "17:26", "nordic_fimbriated", [("Blue", "#0053A5", 68), ("Yellow", "#FFCE00", 16), ("Red", "#D21034", 16)]),

    # Subnational / State / Province / City Flags
    ("California", "Subnational", "North America", "Sacramento", "us", "2:3", "triband_chakra", [("White", "#FFFFFF", 68), ("Red", "#B8292F", 18), ("Brown Bear", "#7A4928", 10), ("Green", "#3D7A38", 4)]),
    ("Texas", "Subnational", "North America", "Austin", "us", "2:3", "sa_y_pall", [("Blue", "#002868", 36), ("White", "#FFFFFF", 32), ("Red", "#BF0A30", 32)]),
    ("Bavaria", "Subnational", "Europe", "Munich", "de", "3:5", "triband_chakra", [("White", "#FFFFFF", 50), ("Bavarian Blue", "#00A3E0", 50)]),
    ("Catalonia", "Subnational", "Europe", "Barcelona", "es", "2:3", "triband_chakra", [("Yellow", "#FCDD09", 54), ("Red", "#DA121A", 46)]),
    ("Scotland", "Subnational", "Europe", "Edinburgh", "gb", "3:5", "saltire_quarters", [("Saltire Blue", "#005EB8", 66), ("White", "#FFFFFF", 34)]),
    ("Wales", "Subnational", "Europe", "Cardiff", "gb", "3:5", "triband_chakra", [("White", "#FFFFFF", 50), ("Green", "#00AB39", 36), ("Red Dragon", "#D21034", 14)]),
    ("Quebec", "Subnational", "North America", "Quebec City", "ca", "2:3", "saltire_quarters", [("Azure Blue", "#003DA5", 74), ("White", "#FFFFFF", 26)]),
    ("Ontario", "Subnational", "North America", "Toronto", "ca", "1:2", "union_jack", [("Red", "#CE1126", 70), ("White", "#FFFFFF", 18), ("Blue", "#00247D", 12)]),
    ("Tokyo", "Subnational", "Asia", "Tokyo", "jp", "2:3", "field_disc", [("Tokyo Purple", "#6A2C91", 76), ("White", "#FFFFFF", 24)]),
    ("Kyoto", "Subnational", "Asia", "Kyoto", "jp", "2:3", "field_disc", [("Royal Purple", "#5B2C6F", 76), ("Gold", "#D4AF37", 24)]),
    ("Hokkaido", "Subnational", "Asia", "Sapporo", "jp", "2:3", "field_disc", [("Indigo Blue", "#1B365D", 72), ("Red", "#D92B2B", 16), ("White", "#FFFFFF", 12)]),
    ("Western Australia", "Subnational", "Oceania", "Perth", "au", "1:2", "union_jack", [("Royal Blue", "#00008B", 74), ("Yellow", "#FFCD00", 14), ("White", "#FFFFFF", 12)]),
    ("Sao Paulo State", "Subnational", "South America", "São Paulo", "br", "2:3", "triband_chakra", [("Black", "#000000", 44), ("White", "#FFFFFF", 36), ("Red", "#CC092F", 20)]),
    ("Buenos Aires Province", "Subnational", "South America", "La Plata", "ar", "2:3", "triband_chakra", [("Sky Blue", "#74ACDF", 44), ("Red", "#C8102E", 44), ("White", "#FFFFFF", 12)]),
    ("Brittany", "Subnational", "Europe", "Rennes", "fr", "2:3", "triband_chakra", [("White", "#FFFFFF", 56), ("Black", "#000000", 36), ("Ermine", "#000000", 8)]),
    ("Sicily", "Subnational", "Europe", "Palermo", "it", "2:3", "saltire_quarters", [("Red", "#C8102E", 44), ("Yellow", "#FCD116", 44), ("Trinacria", "#E6B89C", 12)]),

    # Historical, Maritime & International Flags
    ("United Nations", "International", "Europe", "1947", "un", "2:3", "field_disc", [("UN Blue", "#4B92DB", 78), ("White", "#FFFFFF", 22)]),
    ("European Union", "International", "Europe", "1955", "eu", "2:3", "field_disc", [("EU Blue", "#003399", 84), ("Gold", "#FFCC00", 16)]),
    ("Olympic Flag", "International", "Europe", "1913", "ch", "2:3", "field_disc", [("White", "#FFFFFF", 76), ("Blue", "#0085C7", 5), ("Yellow", "#F4C300", 5), ("Black", "#000000", 5), ("Green", "#009F3D", 5), ("Red", "#DF0024", 4)]),
    ("Jolly Roger (Classic)", "Maritime", "North America", "1700s", "bs", "2:3", "field_disc", [("Black", "#000000", 82), ("Bone White", "#F8FAFC", 18)]),
    ("Naval Ensign Red", "Maritime", "Europe", "1707", "gb", "1:2", "union_jack", [("Ensign Red", "#C8102E", 74), ("Blue", "#012169", 14), ("White", "#FFFFFF", 12)]),
    ("Signal Flag Alpha", "Maritime", "Europe", "International Code", "no", "1:1", "canada_leaf", [("White", "#FFFFFF", 50), ("Blue", "#005EB8", 50)]),
    ("Signal Flag Bravo", "Maritime", "Europe", "International Code", "gb", "1:1", "field_disc", [("Red", "#C8102E", 100)]),
    ("Signal Flag Charlie", "Maritime", "Europe", "International Code", "fr", "1:1", "triband_chakra", [("Blue", "#005EB8", 60), ("White", "#FFFFFF", 40)]),
    ("Signal Flag Delta", "Maritime", "Europe", "International Code", "se", "1:1", "triband_chakra", [("Yellow", "#FFCD00", 60), ("Blue", "#005EB8", 40)]),
    ("Signal Flag Echo", "Maritime", "Europe", "International Code", "nl", "1:1", "triband_chakra", [("Blue", "#005EB8", 50), ("Red", "#C8102E", 50)]),
    ("Signal Flag Foxtrot", "Maritime", "Europe", "International Code", "ch", "1:1", "brazil_lozenge", [("Red", "#C8102E", 64), ("White", "#FFFFFF", 36)]),
    ("Signal Flag Golf", "Maritime", "Europe", "International Code", "de", "1:1", "canada_leaf", [("Yellow", "#FFCD00", 50), ("Blue", "#005EB8", 50)]),
    ("Signal Flag Hotel", "Maritime", "Europe", "International Code", "mc", "1:1", "canada_leaf", [("White", "#FFFFFF", 50), ("Red", "#C8102E", 50)]),
    ("Signal Flag India", "Maritime", "Europe", "International Code", "jp", "1:1", "field_disc", [("Yellow", "#FFCD00", 76), ("Black", "#000000", 24)]),
]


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


def main():
    existing = json.loads(PACK_PATH.read_text(encoding="utf-8")) if PACK_PATH.exists() else []
    if not isinstance(existing, list):
        existing = []

    seen_names = {item.get("name", "").strip().lower() for item in existing}
    max_id = max([int(item.get("id", 0)) for item in existing] + [500])

    added = 0
    for name, category, region, meta_val, iso2, ratio, layout, cols in EXTRA_FLAGS:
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
            "symbols": [{"name": f"{name} ({category})", "meaning": f"{category} flag design for {name}."}],
            "context": f"{category} flag entry for {name} in {region}."
        })
        added += 1

    PACK_PATH.write_text(json.dumps(existing, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Added {added} extra flags. Total in {PACK_PATH}: {len(existing)}")


if __name__ == "__main__":
    main()