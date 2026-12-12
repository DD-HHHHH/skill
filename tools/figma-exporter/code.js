figma.showUI(__html__, {width:440,height:320});
const fields = ["name","type","visible","locked","x","y","width","height","rotation","relativeTransform","absoluteTransform","absoluteBoundingBox","opacity","blendMode","fills","strokes","strokeWeight","strokeAlign","strokeTopWeight","strokeBottomWeight","strokeLeftWeight","strokeRightWeight","dashPattern","effects","cornerRadius","topLeftRadius","topRightRadius","bottomLeftRadius","bottomRightRadius","layoutMode","layoutWrap","primaryAxisSizingMode","counterAxisSizingMode","primaryAxisAlignItems","counterAxisAlignItems","layoutSizingHorizontal","layoutSizingVertical","layoutAlign","layoutGrow","layoutPositioning","constraints","paddingTop","paddingRight","paddingBottom","paddingLeft","itemSpacing","counterAxisSpacing","minWidth","maxWidth","minHeight","maxHeight","clipsContent","characters","fontName","fontSize","textStyleId","lineHeight","letterSpacing","textAlignHorizontal","textAlignVertical","textAutoResize","textTruncation","maxLines","componentProperties","componentPropertyDefinitions","variantProperties","boundVariables","fillStyleId","strokeStyleId","effectStyleId","layoutGridStyleId","layoutGrids","reactions","vectorPaths","exportSettings","isMask","maskType","key","remote"];
function serial(v) {
  if(v===figma.mixed || typeof v==="symbol")return {mixed:true};
  if(v===undefined)return null;
  return JSON.parse(JSON.stringify(v));
}
async function row(node) {
  const out={id:node.id,parentId:node.parent?node.parent.id:null,children:"children" in node?node.children.map(n=>n.id):[],unavailable:[]};
  for(const k of fields){
    if(!(k in node))continue;
    try {out[k]=serial(node[k]);}catch(e){out.unavailable.push(k);}
  }
  if(node.type==="INSTANCE"){
    try {const m=await node.getMainComponentAsync();out.mainComponent=m?{id:m.id,key:m.key,remote:m.remote}:null;}
    catch(e){out.unavailable.push("mainComponent");}
  }
  if(node.type==="TEXT"){
    try {out.textSegments=serial(node.getStyledTextSegments(["fontName","fontSize","fills","letterSpacing","lineHeight","textStyleId"]));}
    catch(e){out.unavailable.push("textSegments");}
  }
  return out;
}
figma.ui.onmessage=async msg=>{
  if(msg.type!=="export")return;
  try {
    const namespace=String(msg.namespace||"").trim();
    if(!namespace||["component-library","drafts-existing"].includes(namespace))throw Error("Use a unique non-reserved source namespace");
    const pages=msg.all?figma.root.children:[figma.currentPage];
    for(const page of pages){
      await page.loadAsync();
      const nodes=[], stack=[page];
      while(stack.length){
        const n=stack.pop();nodes.push(await row(n));
        if("children" in n)for(let i=n.children.length-1;i>=0;i--)stack.push(n.children[i]);
      }
      figma.ui.postMessage({type:"page",data:{namespace,pageId:page.id,pageName:page.name,nodes}});
    }
    figma.ui.postMessage({type:"done",pages:pages.length});
  }catch(e){figma.ui.postMessage({type:"error",message:String(e)});}
};
