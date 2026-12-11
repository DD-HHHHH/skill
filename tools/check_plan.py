"""Fail-closed structural checks. Source approval and rendering are separate gates."""
import json, sys
from pathlib import Path

def main():
    if len(sys.argv)!=2:
        raise SystemExit("Usage: python3 tools/check_plan.py plan.json")
    plan=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    errors=[]
    def source(s,where):
        if not isinstance(s,dict):
            errors.append(where+": missing source"); return
        for k in ("namespace","nodeId","evidence"):
            if not isinstance(s.get(k),str) or not s[k].strip():
                errors.append(where+": missing "+k)
        if s.get("approval")!="approved":
            errors.append(where+": not approved")
    if not isinstance(plan,dict):
        raise SystemExit("plan must be an object")
    outputs=plan.get("outputs")
    if not isinstance(outputs,list) or not outputs or any(x not in ("figma","react","vue") for x in outputs):
        errors.append("invalid outputs")
    source(plan.get("layout"),"layout")
    components=plan.get("components")
    if not isinstance(components,list) or not components:
        errors.append("missing components")
    else:
        ids=set()
        for i,c in enumerate(components):
            if not isinstance(c,dict):
                errors.append("invalid component");continue
            cid=c.get("id")
            if not isinstance(cid,str) or not cid or cid in ids:
                errors.append("invalid/duplicate component ID")
            else: ids.add(cid)
            source(c.get("source"),"component "+str(i))
            if not isinstance(c.get("state"),str) or not c["state"].strip():errors.append("missing state")
            if not isinstance(c.get("businessSlots"),dict):errors.append("missing business slots")
    if plan.get("blockers")!=[]:
        errors.append("blockers must be resolved")
    print(json.dumps({"structuralPass":not errors,"errors":errors,"note":"Does not independently verify claimed source approval or visual fidelity."},ensure_ascii=False,indent=2))
    return int(bool(errors))
if __name__=="__main__":
    raise SystemExit(main())
