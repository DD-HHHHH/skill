
figma.showUI(__html__,{width:520,height:440});
let busy=false;
async function get(id){if(typeof id!=="string"||!id)throw Error("Missing node ID");const n=await figma.getNodeByIdAsync(id);if(!n)throw Error("Missing source node "+id);return n;}
function pathFrom(root,node){
 const path=[];let cur=node;
 while(cur!==root){const p=cur.parent;if(!p||!("children" in p))throw Error("Target is outside source layout");const i=p.children.findIndex(c=>c.id===cur.id);if(i<0)throw Error("Cannot resolve target path");path.unshift(i);cur=p;}
 return path;
}
function follow(root,path){let cur=root;for(const i of path){if(!("children" in cur)||!cur.children[i])throw Error("Clone structure changed");cur=cur.children[i];}return cur;}
async function replaceText(root,slots){
 for(const [name,value] of Object.entries(slots||{})){
  if(typeof value!=="string")throw Error("Only text slots are supported");
  const hits=root.findAll(n=>n.type==="TEXT"&&n.name===name);
  if(hits.length!==1)throw Error("Ambiguous or missing named text slot "+name);
  const t=hits[0];
  if(t.fontName===figma.mixed)throw Error("Mixed-font text requires manual edit");
  await figma.loadFontAsync(t.fontName);t.characters=value;
 }
}
figma.ui.onmessage=async m=>{
 if(m.type!=="generate"||busy)return;
 busy=true;let frame;
 try{
  const p=JSON.parse(m.plan);
  if(!p||!Array.isArray(p.items)||!p.items.length)throw Error("items required");
  if(typeof m.namespace!=="string"||p.namespace!==m.namespace||!m.namespace.trim())throw Error("Confirm source namespace");
  const layout=await get(p.layoutId);
  if(layout.type!=="FRAME")throw Error("Layout must be an original FRAME");
  const prepared=[],seen=new Set();
  for(const item of p.items){
   const target=await get(item.targetId);
   if(target.type!=="INSTANCE"||seen.has(target.id))throw Error("Invalid or duplicate target instance");
   seen.add(target.id);
   const path=pathFrom(layout,target);
   const master=item.componentKey?await figma.importComponentByKeyAsync(item.componentKey):await get(item.componentId);
   if(master.type!=="COMPONENT")throw Error("Source is not a component");
   prepared.push({path,master,item});
  }
  for(const a of prepared)for(const b of prepared)if(a!==b&&a.path.length<b.path.length&&a.path.every((v,i)=>v===b.path[i]))throw Error("Overlapping ancestor/descendant swaps are not supported");
  frame=layout.clone();figma.currentPage.appendChild(frame);frame.name=String(p.name||"Adapted layout");frame.x=figma.viewport.center.x;frame.y=figma.viewport.center.y;
  for(const {path,master,item} of prepared){
   const instance=follow(frame,path);
   if(instance.type!=="INSTANCE")throw Error("Clone target is not an instance");
   const old=await instance.getMainComponentAsync();
   if(old?.id!==master.id)instance.swapComponent(master);
   await replaceText(instance,item.textSlots);
  }
  figma.currentPage.selection=[frame];figma.viewport.scrollAndZoomIntoView([frame]);figma.ui.postMessage({type:"result",message:"Created editable clone. Visual and interaction review required."});
 }catch(e){if(frame&&!frame.removed)frame.remove();figma.ui.postMessage({type:"result",message:String(e)});}
 finally{busy=false;}
};
