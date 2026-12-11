
export function matchRequest(request,catalog,approvals=[]){
 if(!Array.isArray(request?.components)||!request.components.length)throw Error("components required");
 const approved=new Set(approvals.map(a=>a.namespace+":"+a.nodeId));
 const entries=Array.isArray(catalog)?catalog:[];
 const norm=x=>String(x??"").trim().toLowerCase();
 const blockers=[],components=[];
 for(const item of request.components){
  const candidates=entries.filter(c=>(item.namespace?c.namespace===item.namespace:true)&&(item.nodeId?c.nodeId===item.nodeId:[c.name,...(c.aliases||[])].some(n=>norm(n)===norm(item.name)))&&(!item.state||c.state===item.state)&&(!item.variant||c.variant===item.variant));
  const eligible=candidates.filter(c=>approved.has(c.namespace+":"+c.nodeId));
  if(eligible.length!==1){blockers.push({id:item.id,reason:eligible.length?"ambiguous-approved-match":"no-approved-match",candidates:candidates.map(c=>({namespace:c.namespace,nodeId:c.nodeId}))});continue;}
  const c=eligible[0]; const slots=item.businessSlots||{};
  if(Object.keys(slots).some(k=>!(c.slots||[]).includes(k))){blockers.push({id:item.id,reason:"unapproved-slot"});continue;}
  components.push({id:item.id,source:{namespace:c.namespace,nodeId:c.nodeId,approval:"approved",evidence:c.evidence},state:c.state||"default",businessSlots:slots});
 }
 return {components,blockers};
}
