
"""Enumerate all component-like records, instances and page/frame candidates.
Source type is preserved; candidate records never imply approved implementation."""
import argparse,json,sqlite3
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument("--db",type=Path,default=Path(".private/catalog.sqlite"));p.add_argument("--out",type=Path,default=Path(".private/variant-candidates.jsonl"));a=p.parse_args()
a.out.parent.mkdir(parents=True,exist_ok=True)
counts={}
with sqlite3.connect(a.db.resolve().as_uri()+"?mode=ro",uri=True) as c,a.out.open("w",encoding="utf-8") as f:
 c.row_factory=sqlite3.Row
 for row in c.execute("SELECT * FROM nodes WHERE upper(kind) IN ('COMPONENT','COMPONENT_SET','SYMBOL','SYMBOL_INSTANCE','INSTANCE','FRAME','CANVAS','PAGE') ORDER BY namespace,id"):
  d=dict(row);r=json.loads(d.pop("record"));kind=d["kind"];counts[kind]=counts.get(kind,0)+1
  d.update({"approval":"unreviewed","webReviewed":False,"figmaReviewed":False,"variantProperties":r.get("variantProperties"),"componentProperties":r.get("componentProperties"),"master":r.get("mainComponent",r.get("symbolData")),"width":r.get("width",r.get("w",r.get("size"))),"height":r.get("height",r.get("h"))})
  f.write(json.dumps(d,ensure_ascii=False,default=str)+"\n")
print(json.dumps({"candidateCounts":counts,"note":"No automatic approvals."},ensure_ascii=False))
