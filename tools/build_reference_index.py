
"""Index all documented families and source pages without treating them as verified implementations."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
src=root/"yinglong"
index=src/"组件终极形态"/"README.md"
pages=json.loads((src/"源组件库"/"pages.json").read_text(encoding="utf-8-sig"))
rows=[]
targets=json.loads((root/"standards"/"figma-link-input.json").read_text(encoding="utf-8"))["targets"]
for target in targets:
 title,node=target["title"],target["node_id"]
 path=node.replace(":","-")+".md"
 rows.append({"title":title,"category":target["category"],"nodeId":node,"evidence":(index.parent/path).relative_to(root).as_posix(),"documentExists":(index.parent/path).is_file(),"kind":"reference-family","implementation":"unreviewed"})
out=root/".private"/"reference-index.json";out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps({"families":rows,"sourcePages":[{"nodeId":k.replace("-",":"),"name":v,"status":"unreviewed"} for k,v in pages.items()]},ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps({"families":len(rows),"sourcePages":len(pages),"missingDocuments":[x["nodeId"] for x in rows if not x["documentExists"]]}))
