"""应龙 UI 离线图层查询。只依赖 Python 3 标准库。"""
import argparse
import json
from pathlib import Path
import sqlite3

db=Path(__file__).resolve().parents[1]/'data'/'layers.sqlite'
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('query', help='节点 ID 或文字，如 106001:264053 或 操作快捷键')
p.add_argument('--board',help='限于指定画板')
p.add_argument('--children',action='store_true',help='显示直属图层及其位置')
p.add_argument('--gap',metavar='SECOND_ID',help='与同父级节点的水平和垂直边缘距离')
p.add_argument('--limit',type=int,default=15)
a=p.parse_args()
c=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True)
c.row_factory=sqlite3.Row
key=a.query.replace('-',':') if a.query.replace('-','').isdigit() else a.query
def get(id):
 return c.execute('select * from node where id=?',(id,)).fetchone()
def style(id):
 rec=c.execute('select props from style where id=?',(id,)).fetchone()
 return json.loads(rec[0]) if rec else None
def show(row):
 d=dict(row); d['style']=style(d['style'])
 d['texts']=[{'text':r['content'],'style':style(r['style'])} for r in c.execute('select * from run where node=? order by seq',(d['id'],))]
 return d
def summary(row):return {k:row[k] for k in ('id','name','kind','x','y','w','h','chain_visible')}
def gap(a,b):
 if a['parent']!=b['parent']:raise SystemExit('请使用同一父层下的两个节点。')
 for n in [a,b]:
  if not n['style'] or abs(style(n['style']).get('rotation',0))>0.001:
   raise SystemExit('两层须有实测样式且相对父级无旋转。')
 return {'说明':'按输入顺序；水平=B左−A右，垂直=B上−A下。负值包含投影重叠或逆序。','水平':round(b['x']-a['x']-a['w'],3),'垂直':round(b['y']-a['y']-a['h'],3)}
row=get(key)
if row:
 out=show(row)
 if a.children:out['children']=[summary(r) for r in c.execute('select * from node where parent=? order by ordinal',(key,))]
 if a.gap:
  other=get(a.gap)
  if not other:raise SystemExit('找不到第二个节点。')
  out['distance']=gap(row,other)
else:
 cond='and board=?' if a.board else ''
 args=[key,key]+([a.board] if a.board else [])+[max(1,a.limit)]
 q='select * from node where (instr(name,?)>0 or exists(select 1 from run where run.node=node.id and instr(content,?)>0)) '+cond+' order by chain_visible desc,board,ordinal limit ?'
 out=[dict(summary(r),board=r['board']) for r in c.execute(q,args)]
print(json.dumps(out,ensure_ascii=False,indent=2))
