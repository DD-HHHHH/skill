"""Local full-coverage registry. Python standard library only.
Preserves records; never auto-approves a design. Output is private by default.
"""
import argparse, csv, gzip, json, sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "yinglong"

def load(p):
    return json.loads(p.read_text(encoding="utf-8-sig"))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT/".private"/"registry")
    parser.add_argument("--exports", type=Path, default=ROOT/".private"/"figma-pages")
    a = parser.parse_args()
    a.output.mkdir(parents=True, exist_ok=True)
    errors, counts = [], {}
    pages = load(SRC/"源组件库"/"pages.json")
    images = load(SRC/"源组件库"/"images.json")
    layer_dir = SRC/"源组件库"/"layers"
    def emit(f, namespace, source, node):
        if "id" not in node:
            raise ValueError("missing node id")
        f.write(json.dumps({"namespace":namespace,"source":source,"nodeId":str(node["id"]),"approval":"unreviewed","record":node},ensure_ascii=False,default=str)+"\n")
        counts[namespace] = counts.get(namespace,0)+1
    with (a.output/"nodes.jsonl").open("w",encoding="utf-8") as f:
        for p in sorted(layer_dir.glob("*.jsonl.gz")):
            try:
                with gzip.open(p,"rt",encoding="utf-8") as g:
                    for line in g:
                        emit(f,"component-library",str(p.relative_to(ROOT)),json.loads(line))
            except Exception as e:
                errors.append({"file":str(p),"error":str(e)})
        db = SRC/"data"/"layers.sqlite"
        try:
            with sqlite3.connect(db.as_uri()+"?mode=ro",uri=True) as c:
                c.row_factory=sqlite3.Row
                for row in c.execute("SELECT * FROM node"):
                    emit(f,"drafts-existing",str(db.relative_to(ROOT)),dict(row))
        except Exception as e:
            errors.append({"file":str(db),"error":str(e)})
        for p in sorted(a.exports.glob("*.json")):
            try:
                doc=load(p)
                namespace=doc["namespace"]
                if namespace in ("component-library","drafts-existing"):
                    raise ValueError("reserved namespace")
                for node in doc["nodes"]:
                    emit(f,namespace,str(p),node)
            except Exception as e:
                errors.append({"file":str(p),"error":str(e)})
    def write(name,value):
        (a.output/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    write("pages.json",[{"id":k,"title":v,"approval":"unreviewed","layerFileExists":(layer_dir/(k+".jsonl.gz")).is_file()} for k,v in pages.items()])
    write("images.json",[{"hash":k,"path":v,"exists":(SRC/"源组件库"/v).is_file()} for k,v in images.items()])
    write("source-files.json",[{"path":str(p.relative_to(ROOT)),"bytes":p.stat().st_size} for p in sorted(SRC.rglob("*")) if p.is_file()])
    for name in ("artboard-inventory.csv","artboard-classification.csv","component-lineage.csv","local-component-inventory.csv"):
        p=SRC/"assets"/name
        if p.is_file():
            with p.open(encoding="utf-8-sig",newline="") as f:
                write(name+".json",list(csv.DictReader(f)))
    missing_pages=[k for k in pages if not (layer_dir/(k+".jsonl.gz")).is_file()]
    missing_images=[k for k,v in images.items() if not (SRC/"源组件库"/v).is_file()]
    report={"nodeCounts":counts,"pageCount":len(pages),"imageCount":len(images),"missingPageRecords":missing_pages,"missingImages":missing_images,"errors":errors,"coverageNote":"Existing data and supplied exports only; no claim that every source Figma page was exported."}
    write("coverage.json",report)
    print(json.dumps(report,ensure_ascii=False,indent=2))
    return 1 if errors or missing_pages or missing_images else 0

if __name__ == "__main__":
    raise SystemExit(main())
