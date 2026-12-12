
"""Release gate: do not conflate corpus ingestion with source fidelity."""
import argparse,json
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument("report",type=Path);a=p.parse_args()
r=json.loads(a.report.read_text(encoding="utf-8"))
required=["draftsAllPagesVerified","componentLibraryAllPagesVerified","nativeFigmaRuntimeVerified","authorizedDistribution","allRequiredFontsAvailable","originalVisualRegressionPassed","originalInteractionTestsPassed","crossProjectReusePassed"]
blockers=[k for k in required if r.get(k) is not True]
for name in ("variants","pageTemplates"):
    section=r.get(name)
    if not isinstance(section,dict):
        blockers.append(name+"-missing");continue
    total,verified=section.get("required"),section.get("verified")
    if type(total) is not int or type(verified) is not int or total<=0 or verified!=total:
        blockers.append(name+"-incomplete")
    if not isinstance(section.get("evidence"),str) or not section["evidence"].strip():
        blockers.append(name+"-evidence-missing")
print(json.dumps({"releaseReady":not blockers,"blockers":blockers,"note":"Checks declared evidence requirements; does not independently certify underlying visual measurements."},ensure_ascii=False,indent=2))
raise SystemExit(int(bool(blockers)))
