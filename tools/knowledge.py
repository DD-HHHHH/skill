"""Offline views over the canonical Yinglong gzip partitions. No Figma credentials."""
import contextlib, functools
import argparse, collections, gzip, hashlib, json, pathlib, re, sqlite3, sys, tempfile, os, zipfile
from pathlib import Path
from knowledge_directory import category as facet

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {"drafts": "yinglong/Drafts", "components": "yinglong/源组件库"}
DEFAULT = ROOT/".private/knowledge.sqlite"
def read(p):
    return json.loads((ROOT/p).read_text("utf-8-sig"))
def js(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
def gid(g):
    return f"{g['sessionID']}:{g['localID']}" if isinstance(g,dict) and 'sessionID' in g and 'localID' in g else None
def parse(line):
    return json.loads(line, parse_constant=lambda _:None)
def digest(data):
    return hashlib.sha256(data).hexdigest()
def paths():
    for ns,folder in SOURCES.items():
        for page in [*read(folder+"/pages.json"),"root"]:
            yield ns,page.replace("-",":"),folder+"/layers/"+page+".jsonl.gz"
def stream(file):
    with gzip.open(ROOT/file,"rb") as src:
        for raw in src:
            yield parse(raw),digest(raw.rstrip(b"\r\n"))
def role(r):
    if r.get("isStateGroup"): return "COMPONENT_SET"
    return {"SYMBOL":"COMPONENT"}.get(r["type"],r["type"])
def master(r):
    return gid((r.get("symbolData") or {}).get("symbolID"))
def styles(r):
    return {k:gid(v.get("guid",v)) for k,v in r.items() if k.startswith("styleId") and isinstance(v,dict)}
def images(r):
    return sorted({i["image"]["hash"] for key in ("fillPaints","strokePaints") for i in r.get(key,[]) if i.get("image",{}).get("hash")})
def destinations(r):
    return [gid(a["transitionNodeID"]) for event in r.get("prototypeInteractions",[]) for a in event.get("actions",[]) if a.get("transitionNodeID")]
def group_state(name):
    return [s.strip() for s in name.split(",") if re.search(r"state|状态|禁用|disabled|选中|loading|悬停|焦点|激活|成功|错误|空状态",s,re.I)]
def overlay(c):
    # Version metadata is separate from the immutable source records.
    change=read("knowledge/updates.json")
    c.execute("CREATE TABLE revision(ns,id,title,parent,kind,version,PRIMARY KEY(ns,id))")
    rows=[(r[0],r[3],r[1],r[2]) for r in change["rows"]]
    rows.extend((i,t,None,None) for i,t in change["rename"].items())
    for i,title,parent,kind in rows:
        c.execute("INSERT INTO revision VALUES(?,?,?,?,?,?)",("drafts",i,title,parent,kind,change["date"]))
        if not c.execute("SELECT 1 FROM resource WHERE ns='drafts' AND id=?",(i,)).fetchone():
            page="108870:124080" if parent=="108870:124080" else "108730:195846"
            c.execute("INSERT INTO resource VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",("drafts",i,title,kind,parent,page,None,"knowledge/updates.json",None,0,0,0))
    for i in change["absent"]:
        c.execute("""WITH RECURSIVE gone(id) AS (
            SELECT ? UNION SELECT r.id FROM resource r JOIN gone g ON r.parent=g.id WHERE r.ns='drafts')
            INSERT OR IGNORE INTO revision SELECT 'drafts',id,NULL,NULL,NULL,'absent' FROM gone""",(i,))

def build(db):
    db.parent.mkdir(exist_ok=True,parents=True)
    schema=read("standards/figma-link-input.json")
    targets={x["node_id"]:x for x in schema["targets"]}
    report=collections.defaultdict(list)
    with tempfile.TemporaryDirectory(dir=db.parent) as tmp:
        tmpdb=Path(tmp)/"kb.sqlite"
        with contextlib.closing(sqlite3.connect(tmpdb)) as c:
            c.executescript("""
            PRAGMA journal_mode=OFF;
            CREATE TABLE resource(ns,id,title,kind,parent,page,master,source,sha,hidden,variant,hasInteraction,PRIMARY KEY(ns,id)) WITHOUT ROWID;
            CREATE TABLE canvas(ns,page,original,category,target,PRIMARY KEY(ns,page));
            CREATE TABLE edge(ns,id,relation,target);
            """)
            for ns,page,file in paths():
                root=None
                canvas=""
                n=0;found=[];counts=collections.Counter();ids=set();parents={};edges=[];links=set()
                for r,h in stream(file):
                    if r["id"]==page or page=="root" and r.get("type")=="DOCUMENT":
                        root=r;canvas=r.get("name","")
                    i=r["id"];parent=gid(r.get("parentIndex",{}).get("guid"));kind=role(r)
                    assert i==gid(r["guid"]), (file,i)
                    if ns=="components" and i in targets:found.append(targets[i])
                    name=r.get("name","")
                    c.execute("INSERT INTO resource VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",(ns,i,name,kind,parent,page,master(r),file,h,int(r.get("visible")==False or r.get("isSoftDeleted",False) or r.get("phase")=="REMOVED"),int(bool(r.get("variantPropSpecs"))),int(bool(r.get("prototypeInteractions")))))
                    ids.add(i);parents[i]=parent
                    for child in r.get("children",[]):links.add((i,child))
                    for rel,refs in [("style",styles(r).values()),("image",images(r)),("transition",destinations(r))]:
                        edges.extend((ns,i,rel,x) for x in refs if x)
                    counts[kind]+=1;n+=1
                if page!="root":
                    assert root["id"]==page and root["type"]=="CANVAS",(file,root["id"])
                    assert links=={(p,i) for i,p in parents.items() if i!=page},(file,"invalid child list")
                    assert all(x in ids and y in ids for x,y in links),file
                c.executemany("INSERT INTO edge VALUES(?,?,?,?)",edges)
                target=next(iter(found),{})
                c.execute("INSERT INTO canvas VALUES (?,?,?,?,?)",(ns,page,canvas,facet(ns,page,canvas,target.get("category")),target.get("node_id")))
                report[ns].append(dict(page=page,title=canvas,file=file,rows=n,types=counts,category=target.get("category"),target=target.get("node_id"),sha256=digest((ROOT/file).read_bytes())))
            c.executescript("""
            CREATE INDEX r_title ON resource(title COLLATE NOCASE);
            CREATE INDEX r_parent ON resource(ns,parent);
            CREATE INDEX r_master ON resource(ns,master);
            CREATE INDEX r_page ON resource(ns,page,kind);
            CREATE INDEX e_target ON edge(ns,relation,target);
            CREATE INDEX e_id ON edge(ns,id);
            """)
            overlay(c)
            c.commit()
            assert c.execute("pragma integrity_check").fetchone()[0]=="ok"
        os.replace(tmpdb,db)
    return report
@functools.lru_cache(maxsize=1)
def aliases():
    return read("knowledge/aliases.json")

@functools.lru_cache(maxsize=1)
def asset_paths():
    path=ROOT/"knowledge/assets.json.gz"
    if not path.exists():return {}
    with gzip.open(path) as f:
        return {name:paths[0] for paths in json.load(f).values() for name in paths}

def asset(ns,h):
    name=IMAGES[ns].get(h,h)
    return asset_paths().get(name,name)

def enrich(row):
    r=dict(row)
    if r.get("currentTitle") is not None:r["titleAtSnapshot"]=r["title"];r["title"]=r["currentTitle"]
    match=re.search(r"[A-Za-z][a-zA-Z0-9_-]*(?: [A-Za-z]+)*",r["original"] or "")
    r.update(englishFamily=match.group() if match and r["ns"]=="components" else None,states=group_state(r["title"]),approval="unreviewed",implementation="unverified")
    r["keywords"]=list(dict.fromkeys([r["title"],r["original"],r["category"]]+[k for k,v in aliases().items() if v.lower() in r["original"].lower()]))
    r["englishTitle"]=r["title"] if r["title"].isascii() else None
    return r
SELECT="""SELECT r.*,p.original,p.category,p.target,v.title currentTitle,v.version FROM resource r JOIN canvas p ON r.ns=p.ns AND r.page=p.page LEFT JOIN revision v ON r.ns=v.ns AND r.id=v.id"""
def search(c,ns=None,node=None,title=None,keyword=None,category=None,parent=None,page=None,kind=None,used_by=None,limit=40,history=False):
    conditions=[];args=[]
    for k,v in (("r.ns",ns),("r.id",node),("p.category",category),("r.parent",parent),("r.page",page),("r.kind",kind),("r.master",used_by)):
        if v is not None:conditions.append(k+"=?");args.append(v)
    if not history and not node:conditions.append("coalesce(v.version,'')!='absent'")
    if title is not None:conditions.append("(r.title=? OR v.title=? OR trim(r.title)=trim(?) OR trim(v.title)=trim(?))");args.extend([title]*4)
    if keyword:
        terms=list(dict.fromkeys([keyword,aliases().get(keyword,keyword)]))
        clause="instr(lower(r.title||' '||coalesce(v.title,'')||' '||p.original||' '||p.category),lower(?))>0"
        conditions.append("("+ " OR ".join([clause]*len(terms))+")");args.extend(terms)
    sql=SELECT+(" WHERE "+" AND ".join(conditions) if conditions else "")+" ORDER BY hidden, r.kind NOT IN ('CANVAS','COMPONENT_SET','COMPONENT'), r.ns,r.id LIMIT ?"
    return [enrich(r) for r in c.execute(sql,[*args,limit])]
def detail(c,ns,i,full=False):
    found=search(c,ns=ns,node=i)
    if not found:raise KeyError((ns,i))
    row=found[0];file=row["source"]
    if file=="knowledge/updates.json":
        data=read(file)
        nodes={r[0]:dict(zip(data["fields"],r)) for r in data["rows"]}
        subset={i}
        if full:
            for key,n in nodes.items():
                if n["parent"] in subset:subset.add(key)
        return dict(row,coverage=data["basis"],nodes=[v for k,v in nodes.items() if k in subset])
    graph={}
    for node,h in stream(file):
        graph[node["id"]]=node
        if node["id"]==i and h!=row["sha"]:raise ValueError("stale index, rebuild")
    data=inspect(c,row,graph,full)
    if ns=="drafts" and row["version"]:
        change=read("knowledge/updates.json")
        data["revision"]=next((dict(zip(change["fields"],v)) for v in change["rows"] if v[0]==i),None)
    return data
def inspect(c,row,graph,full):
    ns=row["ns"];i=row["id"];r=graph[i]
    parent=graph.get(row["parent"],{})
    defs={gid(x["id"]):x.get("name") for x in parent.get("componentPropDefs",[]) if x.get("id")}
    values=[{"property":defs.get(gid(v.get("propDefId"))),"definition":gid(v.get("propDefId")),"value":v.get("value")} for v in r.get("variantPropSpecs",[])]
    data=dict(row,properties=r.get("componentPropDefs",[]),variantValues=values,
        variants=[ch for ch in r["children"] if graph.get(ch,{}).get("type")=="SYMBOL"] if r.get("isStateGroup") else [],
        childIDs=r["children"],referenceScreenshot=None,fields={})
    if ns=="components" and (ROOT/"knowledge"/(i.replace(":","-")+".png")).exists(): data["referenceScreenshot"]="knowledge/"+i.replace(":","-")+".png"
    for group,keys in GROUPS.items():
        data["fields"][group]={k:r[k] for k in keys if k in r}
    data["styles"]=styles(r);data["assets"]=[asset(ns,h) for h in images(r)]
    data["transitions"]=destinations(r)
    data["interaction"]=r.get("prototypeInteractions",[])
    data["layout"]=r.get("size")
    data["variantParent"]=row["parent"] if parent.get("isStateGroup") else None
    if full:
        stack=[i];seen=set();nodes=[];instances=[];refs=set();assets=set();actions=[]
        while stack:
            nid=stack.pop()
            if nid in seen:raise ValueError("cycle or repeated child "+nid)
            seen.add(nid);n=graph[nid];nodes.append(n)
            stack.extend(reversed(n["children"]))
            if n["type"]=="INSTANCE":instances.append([nid,master(n)])
            refs.update(x for x in styles(n).values() if x);assets.update(images(n))
            if n.get("prototypeInteractions"):actions.append([nid,n["prototypeInteractions"]])
        data.update(nodes=nodes,instances=instances,interactions=actions,relatedStyles=sorted(refs),subtreeAssets=[asset(ns,h) for h in sorted(assets)])
        data["usedIn"]=search(c,ns=ns,used_by=i,limit=-1)
        data["styleDefinitions"]=[dict(x) for x in c.execute("SELECT id,title,page,source FROM resource WHERE ns=? AND id IN (SELECT value FROM json_each(?))",(ns,js(sorted(refs))))]
        data["masterReferences"]=[dict(x) for x in c.execute("SELECT id,title,page,source,kind FROM resource WHERE ns=? AND id IN (SELECT value FROM json_each(?))",(ns,js(sorted({m for _,m in instances if m}))))]
    return data
GROUPS=read("standards/field-groups.json")
IMAGES={s:{h:folder+"/"+v for h,v in read(folder+"/images.json").items()} for s,folder in SOURCES.items()}
def export(c,out):
    """One independent document per real definition or business frame, all views rebuildable."""
    with zipfile.ZipFile(out,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=5) as z:
        for ns,page,file in paths():
            entries=c.execute(SELECT+" WHERE r.ns=? AND r.page=? AND (r.kind IN ('COMPONENT','COMPONENT_SET','CANVAS') OR (r.ns='drafts' AND r.kind='FRAME' AND r.parent=r.page)) AND r.source!='knowledge/updates.json'",(ns,page))
            graph={n["id"]:n for n,h in stream(file)}
            for entry in entries:
                row=enrich(entry);d=inspect(c,row,graph,False);i=row["id"]
                stem=ns+"/"+page.replace(":","-")+"/"+i.replace(":","-")
                z.writestr(stem+".json",js(d))
                lines=["# "+row["title"],"",f"{ns} · {i} · {row['kind']}",f"画布 {row['original']} · 父节点 {row['parent']}",f"原始记录 {file} · SHA-256 {row['sha']}","审批和前端实现待核验。完整子树、资源与反向引用可用以下命令读取。",f"\n    python tools/knowledge.py show {ns} {i} --tree","",f"直接子节点 {len(d['childIDs'])} · 变体数 {len(d['variants'])}",f"变体值 {js(d['variantValues'])}",f"尺寸 {js(d['fields']['geometry'].get('size'))} · 样式 {js(d['styles'])}"]
                z.writestr(stem+".md","\n".join(lines))
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db",type=Path,default=DEFAULT)
    sub=p.add_subparsers(dest="action",required=True)
    b=sub.add_parser("build");b.add_argument("--report",type=Path)
    q=sub.add_parser("find")
    for opt in ["ns","node","title","keyword","category","parent","page","kind","used_by"]:q.add_argument("--"+opt)
    q.add_argument("--history",action="store_true")
    q.add_argument("--limit",type=int,default=40)
    s=sub.add_parser("show");s.add_argument("ns",choices=SOURCES);s.add_argument("id");s.add_argument("--tree",action="store_true")
    sub.add_parser("export").add_argument("output",type=Path)
    a=p.parse_args()
    if a.action=="build":
        report=build(a.db)
        if a.report:a.report.write_text(js(report),encoding="utf8")
        print(js({k:sum(x["rows"] for x in v) for k,v in report.items()}));return
    c=sqlite3.connect(a.db.resolve().as_uri()+"?mode=ro",uri=True);c.row_factory=sqlite3.Row
    if a.action=="export":export(c,a.output);return
    if a.action=="show":print(js(detail(c,a.ns,a.id,a.tree)));return
    print(js(search(c,**{k:v for k,v in vars(a).items() if k not in ("action","db")})))
if __name__=="__main__":main()

