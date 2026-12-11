
"""Compare same-sized PNG screenshots; optional rectangular masks for business content."""
import argparse,json
from PIL import Image,ImageChops
p=argparse.ArgumentParser();p.add_argument("reference");p.add_argument("candidate");p.add_argument("--threshold",type=int,default=0);p.add_argument("--max-ratio",type=float,default=.005);p.add_argument("--mask-json");p.add_argument("--diff",default="diff.png");a=p.parse_args()
if not 0<=a.threshold<=255 or not 0<=a.max_ratio<=1:raise SystemExit("Invalid thresholds")
x=Image.open(a.reference).convert("RGBA");y=Image.open(a.candidate).convert("RGBA")
if x.size!=y.size:raise SystemExit("Viewport size mismatch")
mask=Image.new("L",x.size,255)
if a.mask_json:
 from PIL import ImageDraw
 d=ImageDraw.Draw(mask)
 with open(a.mask_json) as f:
  for box in json.load(f):d.rectangle(box,fill=0)
diff=ImageChops.difference(x,y);pixels=list(diff.getdata());m=list(mask.getdata())
total=sum(bool(v) for v in m)
if not total:raise SystemExit("No unmasked pixels")
changed=sum(bool(v) and max(px)>a.threshold for px,v in zip(pixels,m))
out=Image.new("RGB",x.size);out.putdata([(255,0,0) if v and max(px)>a.threshold else (0,0,0) for px,v in zip(pixels,m)]);out.save(a.diff)
report={"changed":changed,"compared":total,"ratio":changed/total,"threshold":a.threshold,"pass":changed/total<=a.max_ratio};print(json.dumps(report));raise SystemExit(int(not report["pass"]))
