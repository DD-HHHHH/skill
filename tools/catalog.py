
"""Index all existing registry records in SQLite without treating them as approved."""
import argparse,json,sqlite3
from pathlib import Path
def main():
 p=argparse.ArgumentParser();p.add_argument("--registry",type=Path,default=Path(".private/registry/nodes.jsonl"));p.add_argument("--out",type=Path,default=Path(".private/catalog.sqlite"));a=p.parse_args()
 a.out.parent.mkdir(parents=True,exist_ok=True)
 with sqlite3.connect(a.out) as c:
  c.executescript("DROP TABLE IF EXISTS nodes; CREATE TABLE nodes(namespace TEXT,id TEXT,name TEXT,kind TEXT,source TEXT,record TEXT,PRIMARY KEY(namespace,id)); CREATE INDEX node_name ON nodes(name); CREATE INDEX node_kind ON nodes(kind); DROP TABLE IF EXISTS conflicts; CREATE TABLE conflicts(namespace TEXT,id TEXT,source TEXT,record TEXT);")
  count=0
  with a.registry.open(encoding="utf-8") as f:
   for line in f:
    e=json.loads(line);r=e["record"];name=str(r.get("name",""));kind=str(r.get("type",r.get("kind","")));payload=json.dumps(r,ensure_ascii=False)
    values=(e["namespace"],e["nodeId"],name,kind,e["source"],payload)
    try:c.execute("INSERT INTO nodes VALUES(?,?,?,?,?,?)",values)
    except sqlite3.IntegrityError:c.execute("INSERT INTO conflicts VALUES(?,?,?,?)",(values[0],values[1],values[4],values[5]))
    count+=1
  print(json.dumps({"input":count,"unique":c.execute("SELECT count(*) FROM nodes").fetchone()[0],"duplicates":c.execute("SELECT count(*) FROM conflicts").fetchone()[0],"kinds":dict(c.execute("SELECT kind,count(*) FROM nodes GROUP BY kind"))},ensure_ascii=False))
if __name__=="__main__":main()
