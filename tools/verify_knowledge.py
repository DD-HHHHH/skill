"""Cross-check repository evidence and derive a compact business frame index."""
from knowledge import *
import tarfile
import xml.etree.ElementTree as ET

KB=ROOT/"knowledge"

def packed(name):
    with gzip.open(KB/(name+".json.gz")) as f:
        return json.load(f)

def check(c):
    meta=read("knowledge/catalog.json")
    results={}
    samples=[]
    names=collections.defaultdict(list)
    signatures=collections.defaultdict(list)
    expected=set()
    delta=read("knowledge/updates.json")
    overlay_titles={**delta["rename"],**{row[0]:row[3] for row in delta["rows"]}}
    def sql(q):
        return [list(x) for x in c.execute(q)]
    actual=sql("SELECT ns,count(*),sum(title=''),sum(variant),sum(hasInteraction) FROM resource WHERE source!='knowledge/updates.json' GROUP BY ns")
    assert dict((x[0],x[1]) for x in actual)==meta["counts"]
    for ns in SOURCES:
        for part in meta[ns]:
            file=part["file"]; page=part["page"]
            assert digest((ROOT/file).read_bytes())==part["sha256"],file
            index={i:(t,h) for i,t,h in c.execute("SELECT id,title,sha FROM resource WHERE ns=? AND page=? AND sha IS NOT NULL",(ns,page))}
            assert len(index)==part["rows"]
            graph={}
            for n,h in stream(file):
                i=n["id"]
                assert index.pop(i)==(n.get("name",""),h),(file,i)
                parent=gid(n.get("parentIndex",{}).get("guid"))
                kind=role(n)
                if ns=="drafts" and page!="0:2":
                    graph[i]=n
                if kind in ("COMPONENT","COMPONENT_SET","CANVAS") or (ns=="drafts" and kind=="FRAME" and parent==page):
                    expected.add(ns+"/"+page.replace(":","-")+"/"+i.replace(":","-")+".md")
                    names[kind,n.get("name","")].append([ns,i,page,parent,bool(n.get("variantPropSpecs"))])
            assert not index
            for i,n in graph.items():
                if role(n)!="FRAME" or gid(n.get("parentIndex",{}).get("guid"))!=page:continue
                counts=collections.Counter();links=collections.Counter();refs=set();events=[];assets=set()
                def visit(key):
                    r=graph[key]
                    counts[role(r)]+=1
                    if role(r)=="INSTANCE" and master(r):links[master(r)]+=1
                    refs.update(v for v in styles(r).values() if v)
                    if r.get("prototypeInteractions"):events.append([key,destinations(r)])
                    assets.update(images(r))
                    # Exact equivalence except identity, edit metadata and absolute placement of the board.
                    normalized={k:v for k,v in r.items() if k not in ("id","guid","parentIndex","children","editInfo")}
                    if key==i:normalized.pop("transform",None)
                    return digest(js([normalized,[visit(ch) for ch in r["children"]]]).encode())
                sig=visit(i)
                signatures[sig].append(i)
                samples.append(dict(page=page,id=i,title=n.get("name",""),current=overlay_titles.get(i,n.get("name","")),archived=i in delta["absent"],
                    size=n.get("size"),nodes=sum(counts.values()),instances=counts["INSTANCE"],masters=links,styles=sorted(refs),actions=events,images=sorted(assets)))
    results["partitions"]={s:len(meta[s]) for s in SOURCES}
    results["sourceRows_emptyTitles_variants_interactions"]=actual
    results["instancesByMasterType"]=sql("""SELECT r.ns,p.kind,count(*) FROM resource r LEFT JOIN resource p ON p.ns=r.ns AND p.id=r.master
        WHERE r.kind='INSTANCE' AND r.sha IS NOT NULL GROUP BY r.ns,p.kind""")
    results["variantParents"]=sql("""SELECT r.ns,p.kind,count(*) FROM resource r LEFT JOIN resource p ON p.ns=r.ns AND p.id=r.parent
        WHERE r.variant=1 GROUP BY r.ns,p.kind""")
    results["references_total_missing"]=sql("""SELECT r.ns,r.relation,count(*),sum(p.id IS NULL) FROM edge r LEFT JOIN resource p ON p.ns=r.ns AND p.id=r.target
        WHERE r.relation!='image' GROUP BY r.ns,r.relation""")
    results["documents"]=len(expected)
    with tarfile.open(KB/"entries.tar.gz","r|gz") as tar:
        for item in tar:expected.remove(item.name)
    assert not expected
    for s,h in c.execute("select distinct ns,target from edge where relation='image'"):
        assert h in IMAGES[s],(s,h)
    assets=packed("assets")
    files=set()
    for h,paths in assets.items():
        for path in paths:
            p=ROOT/path
            assert path not in files and digest(p.read_bytes())==h,path
            if p.suffix==".svg":ET.parse(p)
            files.add(path)
    assert {v for rows in IMAGES.values() for v in rows.values()}|{p.relative_to(ROOT).as_posix() for p in (ROOT/"yinglong").rglob("*.svg")}==files
    results["assets"]={"paths":len(files),"unique":len(assets)}
    for table in ("observations","definitions"):
        rows=packed(table)["values"]
        for row in rows:
            key=row[1] if table=="definitions" else row[-1]
            assert c.execute("select 1 from resource where ns=? and id=?",(row[0],key)).fetchone()
        results[table]=len(rows)
    groups=collections.Counter()
    for (kind,title),items in names.items():
        if len(items)<2:continue
        if len({(i[0],i[2]) for i in items})>1:reason="different-context"
        elif all(i[-1] for i in items):reason="variant-candidates"
        else:reason="inspect-subtrees"
        groups[kind+" / "+reason]+=1
    results["sameTitleGroups"]=groups
    results["businessFrames"]=len(samples)
    results["equivalentFrameGroups"]=[ids for ids in signatures.values() if len(ids)>1]
    results["deltaRows"]=len(delta["rows"])
    results["newIDs"]=sql("select count(*) from resource where sha is null")[0][0]
    return results,samples

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--publish",action="store_true")
    p.add_argument("--db",type=Path,default=DEFAULT)
    args=p.parse_args()
    with contextlib.closing(sqlite3.connect(args.db.resolve().as_uri()+"?mode=ro",uri=True)) as c:
        report,samples=check(c)
    if args.publish:
        from publish_knowledge import compressed
        compressed(KB/"samples.json.gz",js(samples))
        (KB/"coverage.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
    else:
        assert read("knowledge/coverage.json")==report and packed("samples")==samples
    print(js(report))
