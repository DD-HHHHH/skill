"""Extract source-scoped standards. Observations are not auto-approved tokens.
Keep original raw records. All outputs default to local/private.
Usage: python tools/extract_standards.py DECODE_ROOT OUTPUT [drafts components]
"""
import collections,gzip,hashlib,json,pathlib,sqlite3,sys
ROOT=pathlib.Path(__file__).resolve().parents[1]
GROUPS=json.loads((ROOT/"standards"/"field-groups.json").read_text(encoding="utf-8"))
COLUMNS=["source","id","parent","kind","name","ordinal","record_sha256",*GROUPS,"other_fields"]
INSERT="INSERT INTO standards VALUES("+",".join("?" for _ in COLUMNS)+")"
def js(x):return json.dumps(x,ensure_ascii=False,separators=(",",":"),allow_nan=True)
def gid(g):return f'{g["sessionID"]}:{g["localID"]}' if isinstance(g,dict) and "sessionID" in g and "localID" in g else None
def pick(r,fields):return {k:r[k] for k in fields if k in r}
def color_hex(c):
 if isinstance(c,dict) and all(k in c and isinstance(c[k],(float,int)) and 0<=c[k]<=1 for k in ("r","g","b")):return "#"+''.join(f'{round(c[k]*255):02X}' for k in ("r","g","b"))
def extract(src,out,c):
 source=src.name;counts=collections.Counter();fields=collections.Counter();kinds=collections.Counter();styles=collections.Counter()
 fonts=collections.Counter();colors=collections.Counter();sizes=collections.Counter();spacing=collections.Counter()
 definitions=[];batch=[];total=0;covered=set(k for g in GROUPS.values() for k in g)
 with gzip.open(src/"nodes.jsonl.gz","rt",encoding="utf-8") as f:
  for ordinal,line in enumerate(f):
   e=json.loads(line);r=e["record"];nid=e["id"];kind=r.get("type","UNKNOWN")
   if not isinstance(kind,str):kind=js(kind)
   kinds[kind]+=1;fields.update(r.keys());total+=1
   parent=gid((r.get("parentIndex") or {}).get("guid"))
   g={name:pick(r,keys) for name,keys in GROUPS.items()}
   td=r.get("textData")
   if isinstance(td,dict):g["typography"]["textDataStyles"]={k:v for k,v in td.items() if k!="characters"}
   for name,v in g.items():
    if v:counts[name]+=1
   if r.get("styleType"):styles[str(r["styleType"])]+=1
   if kind in ("VARIABLE","VARIABLE_SET") or r.get("styleType"):
    d={"nodeId":nid,"kind":kind,"name":r.get("name"),"deleted":r.get("isSoftDeleted",False),"publishable":r.get("isPublishable"),"styleType":r.get("styleType"),"description":r.get("styleDescription",r.get("description"))}
    for name in ("paint","layout","typography","bindings","component"):
     if g[name]:d[name]=g[name]
    definitions.append(d)
   font=r.get("fontName")
   if isinstance(font,dict) and "fontSize" in r:fonts[js([font.get("family"),font.get("style"),r.get("fontSize"),r.get("lineHeight"),r.get("letterSpacing")])]+=1
   for pf in ("fillPaints","strokePaints"):
    for p in r.get(pf,[]) or []:
     if isinstance(p,dict) and p.get("type")=="SOLID" and p.get("visible",True):
      hx=color_hex(p.get("color"))
      if hx:colors[js([pf,hx,p.get("color",{}).get("a"),p.get("opacity")])]+=1
   sz=r.get("size")
   if kind=="SYMBOL" and isinstance(sz,dict):sizes[js([sz.get("x"),sz.get("y")])]+=1
   for k in ("stackSpacing","stackHorizontalPadding","stackVerticalPadding","stackPaddingRight","stackPaddingBottom","cornerRadius","strokeWeight","gridRowGap","gridColumnGap"):
    if k in r:spacing[js([k,r[k]])]+=1
   batch.append((source,nid,parent,kind,r.get("name") if isinstance(r.get("name"),str) else None,ordinal,hashlib.sha256(line.rstrip("\n").encode()).hexdigest(),*[js(g[name]) if g[name] else None for name in GROUPS],js(sorted(set(r)-covered))))
   if len(batch)>=1500:c.executemany(INSERT,batch);batch.clear()
 if batch:c.executemany(INSERT,batch)
 c.commit()
 def freq(counter):return [{"value":json.loads(k),"occurrences":v} for k,v in counter.most_common()]
 summary={"source":source,"nodes":total,"nodeKinds":dict(kinds),"categoryCoverage":dict(counts),"definedStyleTypes":dict(styles),"definitionRecords":len(definitions),"sourceFields":dict(fields),"unclassifiedRawFields":sorted(set(fields)-covered),"note":"Observed values are not approved tokens. All original properties remain available in decoded source."}
 dest=out/source;dest.mkdir(exist_ok=True)
 for name,obj in (("definitions.json",definitions),("observations.json",{"fonts":freq(fonts),"solidPaints":freq(colors),"symbolDimensions":freq(sizes),"spacingAndRadius":freq(spacing)}),("summary.json",summary)):
  (dest/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=True),encoding="utf-8")
 return summary
def main():
 root=pathlib.Path(sys.argv[1]);out=pathlib.Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
 sources=sys.argv[3:] or ["drafts","components"];db=out/"standards.sqlite"
 if db.exists():db.unlink()
 with sqlite3.connect(db) as c:
  c.execute("PRAGMA journal_mode=OFF");c.execute("PRAGMA synchronous=OFF")
  c.execute("CREATE TABLE standards("+",".join(f'"{k}" '+("INTEGER" if k=="ordinal" else "TEXT") for k in COLUMNS)+", PRIMARY KEY(source,id))")
  report={}
  for source in sources:
   report[source]=extract(root/source,out,c);print(source,report[source]["nodes"],report[source]["definitionRecords"],flush=True)
  for k in ("kind","name","parent"):c.execute(f"CREATE INDEX idx_{k} ON standards(source,{k})")
  assert c.execute("PRAGMA integrity_check").fetchone()[0]=="ok"
 (out/"summary.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
 (out/"field-groups.json").write_text(json.dumps(GROUPS,ensure_ascii=False,indent=2),encoding="utf-8")
if __name__=="__main__":main()
