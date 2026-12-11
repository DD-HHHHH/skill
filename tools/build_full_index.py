"""Build a searchable SQLite index from the full decoder's original records."""
import gzip,json,sqlite3,sys,collections,pathlib,hashlib
root=pathlib.Path(sys.argv[1])
def guid(g):
    return str(g["sessionID"])+":"+str(g["localID"]) if isinstance(g,dict) and "sessionID" in g and "localID" in g else None
db=root/"full-index.sqlite"
if db.exists():db.unlink()
c=sqlite3.connect(db)
c.executescript("PRAGMA journal_mode=OFF; PRAGMA synchronous=OFF; CREATE TABLE node(source TEXT,id TEXT,parent TEXT,page TEXT,kind TEXT,name TEXT,master TEXT,visible INTEGER,ordinal INTEGER,record_sha256 TEXT,PRIMARY KEY(source,id)); CREATE TABLE page(source TEXT,id TEXT,name TEXT,count INTEGER,PRIMARY KEY(source,id));")
report={}
for source in ("drafts","components"):
    f=root/source/"nodes.jsonl.gz";rows=[];parents={};kinds={};pages={};counts=collections.Counter()
    with gzip.open(f,"rt",encoding="utf-8") as stream:
        for i,line in enumerate(stream):
            e=json.loads(line);r=e["record"];nid=e["id"];parent=guid((r.get("parentIndex") or {}).get("guid"));kind=r.get("type","UNKNOWN");name=r.get("name","")
            if not isinstance(kind,str):kind=json.dumps(kind,ensure_ascii=False)
            if not isinstance(name,str):name=json.dumps(name,ensure_ascii=False)
            master=guid((r.get("symbolData") or {}).get("symbolID"))
            parents[nid]=parent;kinds[nid]=kind
            if kind=="CANVAS":pages[nid]=name
            rows.append((source,nid,parent,None,kind,name,master,int(bool(r.get("visible",True))),i,hashlib.sha256(line.rstrip("\n").encode()).hexdigest()))
    cache={}
    def page_for(n):
        trail=[];seen=set()
        while n and n not in cache and n not in pages:
            if n in seen:raise ValueError("parent cycle")
            seen.add(n);trail.append(n);n=parents.get(n)
        p=n if n in pages else cache.get(n)
        for t in trail:cache[t]=p
        return p
    resolved=[]
    for row in rows:
        p=page_for(row[1]);counts[p]+=1;resolved.append(row[:3]+(p,)+row[4:])
    c.executemany("INSERT INTO node VALUES(?,?,?,?,?,?,?,?,?,?)",resolved)
    c.executemany("INSERT INTO page VALUES(?,?,?,?)",[(source,p,n,counts[p]) for p,n in pages.items()])
    report[source]={"nodes":len(rows),"pages":len(pages),"pageAssigned":sum(counts[p] for p in pages),"outsidePage":counts[None],"byKind":dict(collections.Counter(kinds.values()))}
    print(source,report[source],flush=True)
    c.commit()
c.executescript("CREATE INDEX by_name ON node(source,name); CREATE INDEX by_parent ON node(source,parent); CREATE INDEX by_page ON node(source,page); CREATE INDEX by_kind ON node(source,kind); CREATE INDEX by_master ON node(source,master);")
assert c.execute("PRAGMA integrity_check").fetchone()[0]=="ok"
c.close()
(root/"index-summary.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
print("DONE",db.stat().st_size,flush=True)
