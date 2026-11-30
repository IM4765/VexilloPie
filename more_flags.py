import json
from pathlib import Path

PACK_PATH = Path("packs/flags-pack.json")

# Additional flags across U.S. states, world regions, historical banners, and global organizations.
MORE_FLAGS = [
    # More U.S. States
    ("Alabama", "Subnational", "North America", "Montgomery", "us", "2:3", "saltire_quarters", [("White", "#FFFFFF", 68), ("Crimson", "#9E1B32", 32)]),
    ("Alaska", "Subnational", "North America", "Juneau", "us", "125:177", "field_disc", [("Midnight Blue", "#0F204B", 88), ("Gold", "#FFB612", 12)]),
    ("Arizona", "Subnational", "North America", "Phoenix", "us", "2:3", "seychelles_rays", [("Blue", "#002868", 50), ("Red", "#BF0A30", 25), ("Copper", "#B87333", 15), ("Gold", "#FFCD00", 10)]),
    ("Arkansas", "Subnational", "North America", "Little Rock", "us", "2:3", "brazil_lozenge", [("Red", "#C8102E", 68), ("Blue", "#002868", 18), ("White", "#FFFFFF", 14)]),
    ("Colorado", "Subnational", "North America", "Denver", "us", "2:3", "field_disc", [("Blue", "#002868", 52), ("White", "#FFFFFF", 24), ("Red", "#BF0A30", 14), ("Gold", "#FCD116", 10)]),
    ("Connecticut", "Subnational", "North America", "Hartford", "us", "17:22", "field_disc", [("Azure Blue", "#005EB8", 76), ("White", "#FFFFFF", 12), ("Green", "#228B22", 12)]),
    ("Delaware", "Subnational", "North America", "Dover", "us", "2:3", "brazil_lozenge", [("Colonial Blue", "#466D9E", 66), ("Buff", "#E3C39D", 20), ("Blue", "#002868", 14)]),
    ("Florida", "Subnational", "North America", "Tallahassee", "us", "2:3", "saltire_quarters", [("White", "#FFFFFF", 68), ("Red", "#C8102E", 20), ("Gold", "#FCD116", 12)]),
    ("Georgia (US)", "Subnational", "North America", "Atlanta", "us", "2:3", "triband_chakra", [("Red", "#BF0A30", 36), ("White", "#FFFFFF", 34), ("Blue", "#002868", 20), ("Gold", "#FCD116", 10)]),
    ("Hawaii", "Subnational", "North America", "Honolulu", "us", "1:2", "triband_chakra", [("Red", "#CF142B", 34), ("White", "#FFFFFF", 34), ("Blue", "#00247D", 32)]),
    ("Idaho", "Subnational", "North America", "Boise", "us", "26:33", "field_disc", [("Navy Blue", "#002868", 76), ("Gold", "#FCD116", 14), ("Red", "#C8102E", 10)]),
    ("Illinois", "Subnational", "North America", "Springfield", "us", "3:5", "field_disc", [("White", "#FFFFFF", 80), ("Eagle Brown", "#5C4033", 12), ("Green", "#2E7D32", 8)]),
    ("Indiana", "Subnational", "North America", "Indianapolis", "us", "2:3", "field_disc", [("Navy Blue", "#002868", 78), ("Gold", "#FCD116", 22)]),
    ("Iowa", "Subnational", "North America", "Des Moines", "us", "2:3", "canada_leaf", [("Blue", "#0038A8", 34), ("White", "#FFFFFF", 33), ("Red", "#D91023", 33)]),
    ("Kansas", "Subnational", "North America", "Topeka", "us", "3:5", "field_disc", [("Royal Blue", "#003366", 76), ("Sunflower Gold", "#FFD100", 14), ("Sky Blue", "#0072CE", 10)]),
    ("Kentucky", "Subnational", "North America", "Frankfort", "us", "10:19", "field_disc", [("Navy Blue", "#002868", 76), ("Gold", "#FCD116", 14), ("Green", "#228B22", 10)]),
    ("Louisiana", "Subnational", "North America", "Baton Rouge", "us", "2:3", "field_disc", [("Azure Blue", "#005EB8", 78), ("White", "#FFFFFF", 14), ("Red", "#C8102E", 8)]),
    ("Maine", "Subnational", "North America", "Augusta", "us", "2:3", "field_disc", [("Navy Blue", "#002868", 78), ("Gold", "#FCD116", 14), ("Green", "#228B22", 8)]),
    ("Maryland", "Subnational", "North America", "Annapolis", "us", "2:3", "saltire_quarters", [("Gold", "#FFBF00", 30), ("Black", "#000000", 26), ("Red", "#C8102E", 24), ("White", "#FFFFFF", 20)]),
    ("Massachusetts", "Subnational", "North America", "Boston", "us", "3:5", "field_disc", [("White", "#FFFFFF", 80), ("Navy Blue", "#002868", 12), ("Silver", "#C0C0C0", 8)]),
    ("Michigan", "Subnational", "North America", "Lansing", "us", "2:3", "field_disc", [("Dark Blue", "#002868", 76), ("Sky Blue", "#4A90E2", 12), ("Gold", "#FCD116", 12)]),
    ("Minnesota", "Subnational", "North America", "Saint Paul", "us", "3:5", "field_disc", [("Dark Blue", "#002868", 52), ("Light Blue", "#6CA6CD", 36), ("White", "#FFFFFF", 12)]),
    ("Mississippi", "Subnational", "North America", "Jackson", "us", "2:3", "canada_leaf", [("Blue", "#002868", 34), ("White", "#FFFFFF", 33), ("Red", "#BF0A30", 33)]),
    ("Missouri", "Subnational", "North America", "Jefferson City", "us", "7:12", "triband_chakra", [("Red", "#C8102E", 34), ("White", "#FFFFFF", 33), ("Blue", "#002868", 33)]),
    ("Montana", "Subnational", "North America", "Helena", "us", "2:3", "field_disc", [("Navy Blue", "#002868", 76), ("Gold", "#FCD116", 14), ("Green", "#228B22", 10)]),
    ("Nebraska", "Subnational", "North America", "Lincoln", "us", "3:5", "field_disc", [("Navy Blue", "#002868", 78), ("Silver", "#C0C0C0", 12), ("Gold", "#FCD116", 10)]),
    ("Nevada", "Subnational", "North America", "Carson City", "us", "2:3", "field_disc", [("Cobalt Blue", "#0033A0", 82), ("Sage Green", "#568203", 10), ("Gold", "#FCD116", 8)]),
    ("New Hampshire", "Subnational", "North America", "Concord", "us", "2:3", "field_disc", [("Blue", "#002868", 78), ("Gold", "#FCD116", 12), ("Black", "#111111", 10)]),
    ("New Jersey", "Subnational", "North America", "Trenton", "us", "3:5", "field_disc", [("Jersey Buff", "#E5C687", 80), ("Blue", "#002868", 20)]),
    ("New Mexico", "Subnational", "North America", "Santa Fe", "us", "2:3", "field_disc", [("Zia Yellow", "#FFD700", 84), ("Zia Red", "#BF0A30", 16)]),
    ("New York", "Subnational", "North America", "Albany", "us", "1:2", "field_disc", [("Colonial Blue", "#002868", 78), ("Gold", "#FCD116", 12), ("White", "#FFFFFF", 10)]),
    ("North Carolina", "Subnational", "North America", "Raleigh", "us", "2:3", "sa_y_pall", [("Blue", "#002868", 36), ("Red", "#BF0A30", 32), ("White", "#FFFFFF", 32)]),
    ("North Dakota", "Subnational", "North America", "Bismarck", "us", "26:33", "field_disc", [("Navy Blue", "#002868", 76), ("Gold", "#FCD116", 14), ("Red", "#BF0A30", 10)]),
    ("Ohio", "Subnational", "North America", "Columbus", "us", "2:3", "seychelles_rays", [("Blue", "#002868", 42), ("Red", "#BF0A30", 38), ("White", "#FFFFFF", 20)]),
    ("Oklahoma", "Subnational", "North America", "Oklahoma City", "us", "2:3", "field_disc", [("Sky Blue", "#0066B3", 82), ("White", "#FFFFFF", 10), ("Tan", "#D2B48C", 8)]),
    ("Oregon", "Subnational", "North America", "Salem", "us", "3:5", "field_disc", [("Navy Blue", "#002868", 80), ("Gold", "#FCD116", 20)]),
    ("Pennsylvania", "Subnational", "North America", "Harrisburg", "us", "2:3", "field_disc", [("Navy Blue", "#002868", 76), ("Gold", "#FCD116", 14), ("Horse Bay", "#8B4513", 10)]),
    ("Rhode Island", "Subnational", "North America", "Providence", "us", "29:33", "field_disc", [("White", "#FFFFFF", 84), ("Gold", "#FCD116", 16)]),
    ("South Carolina", "Subnational", "North America", "Columbia", "us", "2:3", "field_disc", [("Indigo Blue", "#003366", 84), ("White", "#FFFFFF", 16)]),
    ("South Dakota", "Subnational", "North America", "Pierre", "us", "3:5", "field_disc", [("Sky Blue", "#0072CE", 82), ("Gold", "#FCD116", 18)]),
    ("Tennessee", "Subnational", "North America", "Nashville", "us", "3:5", "field_disc", [("Crimson Red", "#CC0000", 78), ("Blue", "#002868", 12), ("White", "#FFFFFF", 10)]),
    ("Utah", "Subnational", "North America", "Salt Lake City", "us", "3:5", "field_disc", [("Navy Blue", "#002868", 78), ("Gold", "#FCD116", 12), ("White", "#FFFFFF", 10)]),
    ("Vermont", "Subnational", "North America", "Montpelier", "us", "3:5", "field_disc", [("Blue", "#002868", 76), ("Green", "#228B22", 14), ("Gold", "#FCD116", 10)]),
    ("Virginia", "Subnational", "North America", "Richmond", "us", "2:3", "field_disc", [("Navy Blue", "#002868", 82), ("White", "#FFFFFF", 18)]),
    ("Washington", "Subnational", "North America", "Olympia", "us", "3:5", "field_disc", [("Forest Green", "#006B3F", 84), ("Gold", "#FCD116", 16)]),
    ("West Virginia", "Subnational", "North America", "Charleston", "us", "13:25", "field_disc", [("White", "#FFFFFF", 80), ("Blue", "#002868", 20)]),
    ("Wisconsin", "Subnational", "North America", "Madison", "us", "2:3", "field_disc", [("Royal Blue", "#0033A0", 80), ("Gold", "#FCD116", 12), ("White", "#FFFFFF", 8)]),
    ("Wyoming", "Subnational", "North America", "Cheyenne", "us", "7:10", "field_disc", [("Navy Blue", "#002868", 76), ("White", "#FFFFFF", 14), ("Red", "#BF0A30", 10)]),

    # More European & World Subnational / Regional Flags
    ("Andalusia", "Subnational", "Europe", "Seville", "es", "2:3", "triband_chakra", [("Green", "#00853F", 34), ("White", "#FFFFFF", 33), ("Green", "#00853F", 33)]),
    ("Basque Country", "Subnational", "Europe", "Vitoria-Gasteiz", "es", "2:3", "saltire_quarters", [("Red", "#D52B1E", 50), ("Green", "#009B48", 30), ("White", "#FFFFFF", 20)]),
    ("Galicia", "Subnational", "Europe", "Santiago de Compostela", "es", "2:3", "saltire_quarters", [("White", "#FFFFFF", 74), ("Sky Blue", "#0095DA", 26)]),
    ("Corsica", "Subnational", "Europe", "Ajaccio", "fr", "2:3", "field_disc", [("White", "#FFFFFF", 84), ("Black", "#111111", 16)]),
    ("Alsace", "Subnational", "Europe", "Strasbourg", "fr", "2:3", "triband_chakra", [("Red", "#D81E05", 50), ("Yellow", "#FFD100", 50)]),
    ("Flanders", "Subnational", "Europe", "Brussels", "be", "2:3", "field_disc", [("Flemish Yellow", "#FFE600", 82), ("Black", "#000000", 18)]),
    ("Wallonia", "Subnational", "Europe", "Namur", "be", "2:3", "field_disc", [("Walloon Gold", "#FCD116", 82), ("Red", "#CE1126", 18)]),
    ("Tyrol", "Subnational", "Europe", "Innsbruck", "at", "2:3", "triband_chakra", [("White", "#FFFFFF", 50), ("Red", "#D81E05", 50)]),
    ("Salzburg", "Subnational", "Europe", "Salzburg", "at", "2:3", "triband_chakra", [("Red", "#D81E05", 50), ("White", "#FFFFFF", 50)]),
    ("Veneto", "Subnational", "Europe", "Venice", "it", "2:3", "field_disc", [("Crimson", "#9E1B32", 74), ("Gold", "#FCD116", 16), ("Blue", "#005EB8", 10)]),
    ("Sardinia", "Subnational", "Europe", "Cagliari", "it", "2:3", "nordic_cross", [("White", "#FFFFFF", 66), ("Red", "#D81E05", 24), ("Dark Skin", "#5C4033", 10)]),
    ("Cornwall", "Subnational", "Europe", "Truro", "gb", "3:5", "nordic_cross", [("Black", "#000000", 78), ("White", "#FFFFFF", 22)]),
    ("Isle of Man", "Territory", "Europe", "Douglas", "im", "1:2", "field_disc", [("Manx Red", "#CF142B", 78), ("Silver/Gold", "#E5E7EB", 22)]),
    ("Jersey", "Territory", "Europe", "Saint Helier", "je", "3:5", "saltire_quarters", [("White", "#FFFFFF", 72), ("Red", "#D81E05", 20), ("Gold", "#FCD116", 8)]),
    ("Guernsey", "Territory", "Europe", "Saint Peter Port", "gg", "2:3", "nordic_cross", [("White", "#FFFFFF", 68), ("Red", "#D81E05", 22), ("Gold", "#FCD116", 10)]),
    ("Svalbard", "Territory", "Europe", "Longyearbyen", "sj", "2:3", "nordic_fimbriated", [("Blue", "#00205B", 68), ("Red", "#BA0C2F", 16), ("White", "#FFFFFF", 16)]),
    ("Zanzibar", "Subnational", "Africa", "Zanzibar City", "tz", "2:3", "triband_chakra", [("Blue", "#0072CE", 34), ("Black", "#000000", 33), ("Green", "#009E49", 33)]),
    ("Somaliland", "Territory", "Africa", "Hargeisa", "so", "1:2", "triband_chakra", [("Green", "#007A3D", 34), ("White", "#FFFFFF", 33), ("Red", "#CE1126", 33)]),
    ("Quebec (Patriote)", "Historical", "North America", "1837", "ca", "1:2", "triband_chakra", [("Green", "#009B48", 34), ("White", "#FFFFFF", 33), ("Red", "#CE1126", 33)]),
    ("Kingdom of Prussia", "Historical", "Europe", "1892", "de", "2:3", "triband_chakra", [("Black", "#000000", 25), ("White", "#FFFFFF", 50), ("Black", "#000000", 25)]),
    ("German Empire", "Historical", "Europe", "1871", "de", "2:3", "triband_chakra", [("Black", "#000000", 34), ("White", "#FFFFFF", 33), ("Red", "#D81E05", 33)]),
    ("Austro-Hungarian Civil Ensign", "Historical", "Europe", "1869", "at", "2:3", "triband_chakra", [("Red", "#D81E05", 34), ("White", "#FFFFFF", 33), ("Green", "#00853F", 33)]),
    ("Gran Colombia", "Historical", "South America", "1822", "co", "2:3", "triband_chakra", [("Yellow", "#FCD116", 50), ("Blue", "#003893", 25), ("Red", "#CE1126", 25)]),
    ("Soviet Union", "Historical", "Europe", "1923", "ru", "1:2", "field_disc", [("Red", "#CD0000", 88), ("Gold", "#FFD700", 12)]),
    ("NATO", "International", "Europe", "1953", "be", "3:4", "field_disc", [("NATO Blue", "#004990", 82), ("White", "#FFFFFF", 18)]),
    ("Red Cross", "International", "Europe", "1864", "ch", "1:1", "nordic_cross", [("White", "#FFFFFF", 76), ("Red", "#DA291C", 24)]),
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
    max_id = max([int(item.get("id", 0)) for item in existing] + [900])

    added = 0
    for name, category, region, meta_val, iso2, ratio, layout, cols in MORE_FLAGS:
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
    print(f"Added {added} more flags. Total in {PACK_PATH}: {len(existing)}")


if __name__ == "__main__":
    main()