
"""Losslessly archive local .fig files and embedded resources without publishing."""
import argparse, hashlib, json, shutil, zipfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument("files",nargs="+",type=Path);p.add_argument("--out",type=Path,default=Path(".private/source-archive"));a=p.parse_args()
a.out.mkdir(parents=True,exist_ok=True);manifest=[]
def digest(path):
 h=hashlib.sha256()
 with path.open("rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""):h.update(b)
 return h.hexdigest()
for f in a.files:
 h=digest(f);base=a.out/h;base.mkdir(exist_ok=True)
 with zipfile.ZipFile(f) as z:
  bad=z.testzip()
  if bad:raise ValueError("Bad CRC: "+bad)
  target=base/"source.fig"
  if not target.exists():shutil.copyfile(f,target)
  if digest(target)!=h:raise ValueError("Archive hash mismatch")
  items=[]
  for entry in z.infolist():
   if entry.is_dir():continue
   data=z.read(entry);key=hashlib.sha256(data).hexdigest()
   obj=a.out/"objects"/key;obj.parent.mkdir(exist_ok=True)
   if not obj.exists():obj.write_bytes(data)
   if digest(obj)!=key:raise ValueError("Object hash mismatch")
   items.append({"path":entry.filename,"sha256":key,"size":entry.file_size,"crc32":entry.CRC})
  manifest.append({"file":f.name,"sha256":h,"members":items,"nodeDecode":"not performed"})
(a.out/"manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps({"sources":len(manifest),"members":sum(len(x["members"]) for x in manifest),"uniqueObjects":len({m["sha256"] for x in manifest for m in x["members"]})}))
