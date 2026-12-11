
import {matchRequest} from "./match.mjs";
import {supported} from "../packages/shared/model.mjs";
const key=x=>x.namespace+":"+x.nodeId;
// Each mapping is explicitly curated from one approved source variant.
// Never equate a reference page/category ID with an actual component master.
export function compileRequest(request,catalog,approvals,mappings){
 const result=matchRequest(request,catalog,approvals);
 const blocks=[...result.blockers];
 const map=new Map();
 for(const m of mappings){const k=key(m);if(map.has(k))throw Error("duplicate mapping "+k);map.set(k,m);}
 const targets=request.outputs||["figma","react","vue"];
 if(!targets.length||targets.some(x=>!["figma","react","vue"].includes(x)))throw Error("invalid outputs");
 const approved=new Set(approvals.map(key));
 const layout=request.layout;
 if(!layout||!approved.has(key(layout)))blocks.push({reason:"layout-not-approved"});
 const web=[],figmaItems=[];
 for(const c of result.components){
  const m=map.get(key(c.source));
  if(!m){blocks.push({id:c.id,reason:"missing-reviewed-implementation"});continue;}
  if(targets.some(x=>x!=="figma")){
   if(!supported.includes(m.kind)||!m.webReviewed){blocks.push({id:c.id,reason:"web-variant-not-reviewed"});}
   else{
    const props={...m.fixedProps};
    for(const [slot,value] of Object.entries(c.businessSlots)){
     const dest=m.webSlots?.[slot];
     if(!dest||!["label","text","placeholder","value","rows","items","options"].includes(dest)){blocks.push({id:c.id,reason:"missing-web-slot:"+slot});continue;}
     props[dest]=value;
    }
    web.push({id:c.id,kind:m.kind,source:key(c.source),props});
   }
  }
  if(targets.includes("figma")){
   if(!m.figmaReviewed||!m.targetName||(!m.componentKey&&!m.componentId)){blocks.push({id:c.id,reason:"figma-variant-not-reviewed"});continue;}
   const textSlots={};
   for(const [slot,value] of Object.entries(c.businessSlots)){
    const dest=m.figmaSlots?.[slot];
    if(!dest||typeof value!=="string"){blocks.push({id:c.id,reason:"missing-native-text-slot:"+slot});continue;}
    textSlots[dest]=value;
   }
   figmaItems.push({targetName:m.targetName,componentKey:m.componentKey,componentId:m.componentId,textSlots});
  }
 }
 // Require reviewed page composition, not an invented generic stack.
 const layoutMapping=layout&&map.get(key(layout));
 if(targets.some(x=>x!=="figma")&&(!layoutMapping?.webReviewed||!Array.isArray(layoutMapping.placements)))blocks.push({reason:"web-layout-not-reviewed"});
 if(targets.includes("figma")&&!layoutMapping?.figmaReviewed)blocks.push({reason:"figma-layout-not-reviewed"});
 const webById=new Map(web.map(c=>[c.id,c]));
 let placed=[];
 if(targets.some(x=>x!=="figma")&&layoutMapping?.placements){
  placed=layoutMapping.placements.map(id=>webById.get(id));
  if(placed.some(x=>!x)||new Set(layoutMapping.placements).size!==web.length||layoutMapping.placements.length!==web.length)blocks.push({reason:"layout-placement-mismatch"});
 }
 if(blocks.length)return {ready:false,blockers:blocks,outputs:null};
 return {ready:true,blockers:[],outputs:{
  ...(targets.some(x=>x!=="figma")?{web:{components:[{id:"page",kind:"layout",props:layoutMapping.fixedProps||{},children:placed}]}}:{}),
  ...(targets.includes("figma")?{figma:{namespace:layout.namespace,layoutId:layout.nodeId,name:request.name,items:figmaItems}}:{})
 }};
}
