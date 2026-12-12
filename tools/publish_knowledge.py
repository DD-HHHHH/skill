"""Derive the portable metadata from repository layers; never edits the raw files."""
from knowledge import *
import tarfile,io

def asset_catalog():
    by={}
    for ns,rows in IMAGES.items():
        for key,name in rows.items():
            p=ROOT/name
            if not p.is_file():
                raise FileNotFoundError(name)
            value=digest(p.read_bytes())
            by.setdefault(value,[]).append(name)
    for p in sorted((ROOT/"yinglong").rglob("*.svg")):
        by.setdefault(digest(p.read_bytes()),[]).append(p.relative_to(ROOT).as_posix())
    return {h:sorted(v) for h,v in sorted(by.items())}

def token_fields(n):
    fields=("fillPaints","strokePaints","fontSize","fontWeight","fontName","lineHeight","letterSpacing","effects","layoutGrids","grids","variableResolvedType","variableDataValues","variableModes","variableSetID","styleType","textCase","paragraphSpacing")
    return {k:n[k] for k in fields if k in n}

def compressed(p,data):
    with open(p,"wb") as f,gzip.GzipFile(filename="",fileobj=f,mode="wb",mtime=0,compresslevel=9) as z:
        z.write(data.encode())

def add(tar,path,content):
    buf=content.encode();info=tarfile.TarInfo(path);info.size=len(buf)
    tar.addfile(info,io.BytesIO(buf))

def publish(meta,out):
    out.mkdir(parents=True,exist_ok=True)
    src=read("standards/figma-link-input.json")
    targets={t["node_id"]:t for t in src["targets"]}
    found=set();counts=collections.Counter();definitions=[];scopes={};summary=[]
    meta["source"]={"figma_file_key":src["source_file_key"],"drafts":"mP2hkvXOFHGYuitq8uJn7E"}
    for ns in SOURCES:
        for page in meta[ns]:
            if page["target"]:
                target=targets[page["target"]];page["targetTitle"]=target["title"];found.add(page["target"])
            if digest((ROOT/page["file"]).read_bytes())!=page["sha256"]:raise ValueError("stale build "+page["file"])
            counts[ns]+=page["rows"]
            illustrations=[]
            group=collections.Counter()
            for n,h in stream(page["file"]):
                i=n["id"];kind=role(n)
                if i==page.get("target") and n.get("name","").strip()!=page["targetTitle"].strip():raise ValueError((page["file"],n.get("name")))
                if n.get("styleType") or kind in {"VARIABLE","VARIABLE_SET"}:
                    definitions.append([ns,i,n.get("name"),n.get("styleType",kind),bool(n.get("isSoftDeleted")),token_fields(n)])
                for key in ("stackSpacing","stackHorizontalPadding","stackVerticalPadding","cornerRadius","strokeWeight","gridRowGap","gridColumnGap","fontSize","fontWeight","fontName","lineHeight","stackMode","effects","layoutGrids"):
                    if key not in n or n.get("isSoftDeleted") or n.get("visible")==False:continue
                    value=n[key]
                    if value in ([],{},None):continue
                    if key in ("effects","layoutGrids") and len(js(value))>500:continue
                    scopes.setdefault((ns,page["page"],key,js(value)),i)
                if n.get("prototypeInteractions"):group["interactions"]+=1
                if n.get("variantPropSpecs"):group["variants"]+=1
                if kind=="INSTANCE" and master(n):group["references"]+=1
                if kind=="COMPONENT_SET":illustrations.append([i,n.get("name"),len(n.get("children",[]))])
            page["evidence"]=group
            if illustrations:summary.append([ns,page["page"],illustrations])
    if found!=set(targets):raise ValueError("target coverage incomplete")
    meta["counts"]=dict(counts)
    from knowledge_directory import directory
    directory(meta,out)
    (out/"sets.json").write_text(js(summary)+"\n",encoding="utf8")
    compressed(out/"definitions.json.gz",js({"columns":["source","id","title","type","softDeleted","fields"],"values":definitions}))
    compressed(out/"observations.json.gz",js({"columns":["source","page","property","value","example"],"values":[[ns,page,key,json.loads(value),i] for (ns,page,key,value),i in scopes.items()]}))
    print(counts,"definitions",len(definitions),"scoped observations",len(scopes))

def pack(out):
    """Independent Markdown entry points, using existing JSONL records for the JSON data."""
    with open(out/"entries.tar.gz","wb") as f,gzip.GzipFile(filename="",fileobj=f,mode="wb",mtime=0,compresslevel=9) as zipout,tarfile.open(fileobj=zipout,mode="w|") as tar:
        for ns,page,file in paths():
            for n,h in stream(file):
                kind=role(n)
                if kind not in {"CANVAS","COMPONENT_SET","COMPONENT"} and not (ns=="drafts" and kind=="FRAME" and gid(n.get("parentIndex",{}).get("guid"))==page):continue
                i=n["id"];parent=gid(n.get("parentIndex",{}).get("guid"))
                size=n.get("size",{})
                title=n.get("name","")
                md=f"# {title}\n\n{kind} · {ns} / {i} · parent {parent} · {size.get('x','?')} × {size.get('y','?')}\n\nSource: {file}  \nApproval: unreviewed  \nImplementation: unverified\n\n    python tools/knowledge.py show {ns} {i} --tree\n"
                add(tar,ns+"/"+page.replace(":","-")+"/"+i.replace(":","-")+".md",md)
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("report",type=Path)
    p.add_argument("--out",type=Path,default=ROOT/"knowledge")
    p.add_argument("--assets",action="store_true")
    p.add_argument("--docs",action="store_true")
    a=p.parse_args()
    publish(read(a.report),a.out)
    if a.assets:compressed(a.out/"assets.json.gz",js(asset_catalog()))
    if a.docs:pack(a.out)
