
"""Verify reviewed source identities against local SQLite records. No automatic approvals."""
import argparse,hashlib,json,sqlite3
from pathlib import Path
def digest(record):
    return hashlib.sha256(record.encode("utf-8")).hexdigest()
def source(row):
    return {"namespace":row["namespace"],"nodeId":row["id"],"recordSha256":digest(row["record"]),"source":row["source"],"name":row["name"],"kind":row["kind"]}
def connect(db):
    c=sqlite3.connect(db.resolve().as_uri()+"?mode=ro",uri=True)
    c.row_factory=sqlite3.Row
    return c
def find(c,namespace,node_id):
    return c.execute("SELECT * FROM nodes WHERE namespace=? AND id=?",(namespace,node_id)).fetchone()
def verify(c,approvals,mappings):
    errors=[];approved={}
    for a in approvals:
        k=(a.get("namespace"),a.get("nodeId"))
        if k in approved:
            errors.append({"source":k,"reason":"duplicate-approval"});continue
        row=find(c,*k)
        if row is None:
            errors.append({"source":k,"reason":"source-not-found"});continue
        if c.execute("SELECT 1 FROM conflicts WHERE namespace=? AND id=? LIMIT 1",k).fetchone():
            errors.append({"source":k,"reason":"source-record-conflict"});continue
        if a.get("recordSha256")!=digest(row["record"]):
            errors.append({"source":k,"reason":"record-changed-or-hash-missing"});continue
        if not isinstance(a.get("reviewedBy"),str) or not a["reviewedBy"].strip() or not isinstance(a.get("reviewEvidence"),str) or not a["reviewEvidence"].strip():
            errors.append({"source":k,"reason":"review-evidence-missing"});continue
        approved[k]=a
    for m in mappings:
        k=(m.get("namespace"),m.get("nodeId"))
        a=approved.get(k)
        if a is None or m.get("recordSha256")!=a.get("recordSha256"):
            errors.append({"source":k,"reason":"mapping-not-bound-to-reviewed-record"});continue
        if m.get("webReviewed") is True and not m.get("webEvidence"):
            errors.append({"source":k,"reason":"web-review-evidence-missing"})
        if m.get("figmaReviewed") is True and not m.get("figmaEvidence"):
            errors.append({"source":k,"reason":"native-review-evidence-missing"})
    return {"pass":not errors,"verifiedApprovals":len(approved),"errors":errors,"note":"Checks recorded source identity and presence of review evidence, not the validity of human approval or visual results."}
def main():
    p=argparse.ArgumentParser();p.add_argument("--db",type=Path,default=Path(".private/catalog.sqlite"))
    subs=p.add_subparsers(dest="cmd",required=True)
    show=subs.add_parser("show");show.add_argument("namespace");show.add_argument("node_id")
    check=subs.add_parser("verify");check.add_argument("approvals",type=Path);check.add_argument("mappings",type=Path)
    a=p.parse_args()
    with connect(a.db) as c:
        if a.cmd=="show":
            row=find(c,a.namespace,a.node_id)
            if not row:raise SystemExit("Source not found")
            print(json.dumps(source(row),ensure_ascii=False,indent=2));return 0
        result=verify(c,json.loads(a.approvals.read_text(encoding="utf-8")),json.loads(a.mappings.read_text(encoding="utf-8")))
        print(json.dumps(result,ensure_ascii=False,indent=2));return int(not result["pass"])
if __name__=="__main__":raise SystemExit(main())
