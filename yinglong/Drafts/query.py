"""Read one design layer, its descendants, or its original page by node ID."""
import argparse
import gzip
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('id', help='Figma node ID, for example 22709:32393')
parser.add_argument('--tree', action='store_true', help='include descendant layers')
args = parser.parse_args()
wanted = args.id.replace('-', ':')
files = sorted((ROOT / 'layers').glob('*.jsonl.gz'),
               key=lambda p: p.name != wanted.replace(':', '-') + '.jsonl.gz')
for file in files:
    with gzip.open(file, 'rt', encoding='utf-8') as stream:
        for line in stream:
            if line.startswith('{"id":' + json.dumps(wanted) + ','):
                root = json.loads(line)
                print(json.dumps(root, ensure_ascii=False))
                if args.tree:
                    with gzip.open(file, 'rt', encoding='utf-8') as source:
                        rows = {row['id']: row for row in map(json.loads, source)}
                    pending = list(reversed(root['children']))
                    while pending:
                        row = rows[pending.pop()]
                        print(json.dumps(row, ensure_ascii=False))
                        pending.extend(reversed(row['children']))
                raise SystemExit(0)
raise SystemExit('找不到节点 ' + wanted)
