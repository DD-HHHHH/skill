
import argparse,json,sqlite3
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument("query");p.add_argument("--db",type=Path,default=Path(".private/catalog.sqlite"));p.add_argument("--namespace");p.add_argument("--kind");p.add_argument("--limit",type=int,default=50);a=p.parse_args()
sql="SELECT namespace,id,name,kind,source FROM nodes WHERE (id=? OR instr(lower(name),lower(?))>0)";args=[a.query,a.query]
for column,value in (("namespace",a.namespace),("kind",a.kind)):
 if value:sql+=" AND "+column+"=?";args.append(value)
with sqlite3.connect(a.db.resolve().as_uri()+"?mode=ro",uri=True) as c:
 c.row_factory=sqlite3.Row
 rows=c.execute(sql+" ORDER BY namespace,id LIMIT ?",args+[max(1,a.limit)])
 print(json.dumps([dict(r) for r in rows],ensure_ascii=False,indent=2))
