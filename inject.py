import json
from pathlib import Path

root = Path('.')
target = root / 'templates' / 'my-app' / 'index.html'
pack_path = root / 'packs' / 'flags-pack.json'

if not target.exists():
    raise FileNotFoundError(f'Missing {target}')

html = target.read_text(encoding='utf-8')
pack_entries = []
if pack_path.exists():
    raw_pack = json.loads(pack_path.read_text(encoding='utf-8'))
    items = raw_pack if isinstance(raw_pack, list) else next(
        (v for v in raw_pack.values() if isinstance(v, list)), []
    )
    for idx, item in enumerate(items, start=1000):
        name = str(item.get('name') or f'Flag {idx}').strip()
        if ' Banner #' in name:
            continue
        colors = item.get('colors') or []
        norm_colors = []
        for c in colors:
            norm_colors.append({
                'hue': c.get('hue') or c.get('name') or c.get('label') or 'Color',
                'hex': c.get('hex') or '#38BDF8',
                'pct': int(c.get('pct') or c.get('percentage') or c.get('share') or 25)
            })
        if not norm_colors:
            norm_colors = [{'hue': 'Primary', 'hex': '#38BDF8', 'pct': 100}]
        pack_entries.append({
            'id': item.get('id', idx),
            'name': name,
            'region': item.get('region') or item.get('continent') or 'Europe',
            'capital': item.get('capital') or item.get('era') or '-',
            'ratio': item.get('ratio') or '2:3',
            'colors': norm_colors,
            'symbols': item.get('symbols') or [{'name': item.get('category') or 'Emblem', 'meaning': 'Flag motif.'}]
        })

start_marker = 'const RAW_DATASET = ['
end_marker = '    ];'
start_pos = html.find(start_marker)
end_pos = html.find(end_marker, start_pos)
if start_pos == -1 or end_pos == -1:
    raise RuntimeError('Could not locate RAW_DATASET array in templates/my-app/index.html')

insert_start = start_pos + len(start_marker)
existing_body = html[insert_start:end_pos]
existing_names = {
    line.split('"name":')[1].split('"')[1].strip().lower()
    for line in existing_body.splitlines()
    if '"name":' in line
}

new_lines = []
for e in pack_entries:
    if e['name'].lower() in existing_names:
        continue
    existing_names.add(e['name'].lower())
    new_lines.append('      ' + json.dumps(e, ensure_ascii=False) + ',')

if new_lines:
    sep = '\n' if not existing_body.strip().endswith(',') else '\n'
    updated = html[:end_pos] + sep + '\n'.join(new_lines) + '\n' + html[end_pos:]
else:
    updated = html

target.write_text(updated, encoding='utf-8')
print(f'Merged {len(new_lines)} unique entries from packs/flags-pack.json into {target}')
