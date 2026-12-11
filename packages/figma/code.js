
figma.showUI(__html__,{width:520,height:440});
async function get(id){const n=await figma.getNodeByIdAsync(id);if(!n)throw Error("Missing source node "+id);return n;}
async function replaceText(root,slots){
 for(const [name,value] of Object.entries(slots||{})){
  if(typeof value!=="string")throw Error("Only text slots are supported");
  const all=[root,...("findAll" in root?root.findAll(n=>n.type==="TEXT"):[])];
  const hits=all.filter(n=>n.type==="TEXT"&&n.name===name);
  if(hits.length!==1)throw Error("Ambiguous or missing named text slot "+name);
  const t=hits[0];
  if(t.fontName===figma.mixed)throw Error("Mixed-font text requires manual edit");
  await figma.loadFontAsync(t.fontName); t.characters=value;
 }
}
figma.ui.onmessage=async m=>{
 if(m.type!=="generate")return;
 let frame;
 try{
  const p=JSON.parse(m.plan);
  if(!p||!Array.isArray(p.items)||!p.items.length)throw Error("items required");
  if(p.namespace!==m.namespace||!m.namespace.trim())throw Error("Confirm source namespace");
  const layout=await get(p.layoutId);
  if(layout.type!=="FRAME")throw Error("Layout must be an original FRAME");
  // Clone native source layout; no original mutation. All changes confined to clone.
  frame=layout.clone();figma.currentPage.appendChild(frame);frame.name=String(p.name||"Adapted layout");frame.x=figma.viewport.center.x;frame.y=figma.viewport.center.y;
  // Existing descendants addressed by their unique layer name; explicit slots only.
  for(const item of p.items){
   const hits=frame.findAll(n=>n.name===item.targetName&&n.type==="INSTANCE");
   if(hits.length!==1)throw Error("Target instance not unique: "+item.targetName);
   const instance=hits[0];
   const master=item.componentKey?await figma.importComponentByKeyAsync(item.componentKey):await get(item.componentId);
   if(master.type!=="COMPONENT")throw Error("Source is not a component");
   instance.swapComponent(master);await replaceText(instance,item.textSlots);
  }
  figma.currentPage.selection=[frame];figma.viewport.scrollAndZoomIntoView([frame]);figma.ui.postMessage({type:"result",message:"Created editable clone. Visual and interaction review required."});
 }catch(e){if(frame&&!frame.removed)frame.remove();figma.ui.postMessage({type:"result",message:String(e)});}
};
