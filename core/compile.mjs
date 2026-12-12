
import {matchRequest,sourceKey,nonempty,plain} from "./match.mjs";
import {supported} from "../packages/shared/model.mjs";
const own=(x,k)=>x&&Object.hasOwn(x,k)?x[k]:undefined;
const slotNames=["label","text","placeholder","value","rows","items","options"];
function validValue(k,v){
 if(["label","text","placeholder"].includes(k))return typeof v==="string";
 if(["rows","items","options"].includes(k))return Array.isArray(v);
 return ["string","number","boolean"].includes(typeof v);
}
function layoutTree(tree,byId,seen,layoutIds){
 if(!plain(tree))throw Error("invalid layout tree");
 if(nonempty(tree.component)){
  if(!byId.has(tree.component)||seen.has(tree.component))throw Error("missing or repeated placement: "+tree.component);
  seen.add(tree.component);return byId.get(tree.component);
 }
 if(!nonempty(tree.id)||layoutIds.has(tree.id)||byId.has(tree.id)||!["layout","card"].includes(tree.kind)||!Array.isArray(tree.children)||!plain(tree.props??{}))throw Error("invalid layout container");
 layoutIds.add(tree.id);
 return {id:tree.id,kind:tree.kind,props:tree.props||{},children:tree.children.map(x=>layoutTree(x,byId,seen,layoutIds))};
}
export function compileRequest(request,catalog,approvals,mappings){
 const result=matchRequest(request,catalog,approvals);
 const blocks=[...result.blockers];
 if(!Array.isArray(mappings))throw Error("mappings must be array");
 const map=new Map();
 for(const m of mappings){if(!plain(m)||!nonempty(m.namespace)||!nonempty(m.nodeId))throw Error("invalid mapping");const k=sourceKey(m);if(map.has(k))throw Error("duplicate mapping "+k);map.set(k,m);}
 const targets=request.outputs??["figma","react","vue"];
 if(!Array.isArray(targets)||!targets.length||new Set(targets).size!==targets.length||targets.some(x=>!["figma","react","vue","html"].includes(x)))throw Error("invalid outputs");
 const webNeeded=targets.some(x=>x!=="figma"),figmaNeeded=targets.includes("figma");
 const approved=new Set(approvals.map(sourceKey));
 const layout=request.layout;
 if(!plain(layout)||!nonempty(layout.namespace)||!nonempty(layout.nodeId)||!approved.has(sourceKey(layout)))blocks.push({reason:"layout-not-approved"});
 const layoutMapping=layout&&map.get(sourceKey(layout));
 const web=[],figmaItems=[],figmaTargets=new Set();
 for(const c of result.components){
  const m=map.get(sourceKey(c.source));
  if(!m){blocks.push({id:c.id,reason:"missing-reviewed-implementation"});continue;}
  if(webNeeded){
   if(!supported.includes(m.kind)||!m.webReviewed){blocks.push({id:c.id,reason:"web-variant-not-reviewed"});}
   else{
    const props={...m.fixedProps},used=new Set();
    for(const [slot,value] of Object.entries(c.businessSlots)){
     const dest=own(m.webSlots,slot);
     if(!slotNames.includes(dest)||!validValue(dest,value)||used.has(dest)){blocks.push({id:c.id,reason:"invalid-web-slot:"+slot});continue;}
     used.add(dest);props[dest]=value;
    }
    web.push({id:c.id,kind:m.kind,source:sourceKey(c.source),props});
   }
  }
  if(figmaNeeded){
   const placement=own(layoutMapping?.figmaPlacements,c.id);
   if(!m.figmaReviewed||!plain(placement)||!nonempty(placement.targetId)||(!nonempty(m.componentKey)&&!nonempty(m.componentId))){blocks.push({id:c.id,reason:"figma-variant-or-placement-not-reviewed"});continue;}
   if(figmaTargets.has(placement.targetId)){blocks.push({id:c.id,reason:"duplicate-native-target"});continue;}
   figmaTargets.add(placement.targetId);
   if(m.componentId&&!m.componentKey&&c.source.namespace!==layout.namespace){blocks.push({id:c.id,reason:"cross-file-master-requires-key"});continue;}
   const textSlots=Object.create(null),used=new Set();
   for(const [slot,value] of Object.entries(c.businessSlots)){
    const dest=own(m.figmaSlots,slot);
    if(!nonempty(dest)||typeof value!=="string"||used.has(dest)){blocks.push({id:c.id,reason:"invalid-native-text-slot:"+slot});continue;}
    used.add(dest);textSlots[dest]=value;
   }
   figmaItems.push({targetId:placement.targetId,componentKey:m.componentKey,componentId:m.componentId,textSlots});
  }
 }
 let root;
 if(webNeeded){
  if(!layoutMapping?.webReviewed||!plain(layoutMapping.webTree))blocks.push({reason:"web-layout-not-reviewed"});
  else try{
   const seen=new Set();root=layoutTree(layoutMapping.webTree,new Map(web.map(c=>[c.id,c])),seen,new Set());
   if(seen.size!==web.length)throw Error("unplaced components");
  }catch(e){blocks.push({reason:"layout-placement-mismatch",detail:e.message});}
 }
 if(figmaNeeded&&(!layoutMapping?.figmaReviewed||!plain(layoutMapping.figmaPlacements)))blocks.push({reason:"figma-layout-not-reviewed"});
 if(blocks.length)return {ready:false,blockers:blocks,outputs:null};
 return {ready:true,blockers:[],outputs:{
  ...(webNeeded?{web:{components:[root]}}:{}),
  ...(figmaNeeded?{figma:{namespace:layout.namespace,layoutId:layout.nodeId,name:request.name,items:figmaItems}}:{})
 }};
}
