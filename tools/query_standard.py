"""Read exact design properties by source-scoped ID, optionally a category."""
import argparse,json,sqlite3,pathlib
p=argparse.ArgumentParser();p.add_argument("source");p.add_argument("node_id");p.add_argument("--db",type=pathlib.Path,default=pathlib.Path(".private/standards/standards.sqlite"));p.add_argument("--group");a=p.parse_args()
with sqlite3.connect(a.db.resolve().as_uri()+"?mode=ro",uri=True) as c:
 c.row_factory=sqlite3.Row
 row=c.execute("SELECT * FROM standards WHERE source=? AND id=?",(a.source,a.node_id)).fetchone()
 if row is None:raise SystemExit("Source-scoped node not found")
 d=dict(row)
 for k in ("identity","geometry","layout","paint","typography","bindings","component","interaction","vector","other_fields"):
  if d[k] is not None:d[k]=json.loads(d[k])
 if a.group:
  if a.group not in d:raise SystemExit("Unknown group")
  d={k:d[k] for k in ("source","id","record_sha256",a.group)}
 print(json.dumps(d,ensure_ascii=False,indent=2,allow_nan=True))
