
import test from "node:test";import assert from "node:assert/strict";import {compileRequest} from "../core/compile.mjs";
const layout={namespace:"fixture",nodeId:"layout"},btn={namespace:"fixture",nodeId:"button"};
const catalog=[{...btn,name:"Button",state:"default",evidence:"synthetic",slots:["caption"]}];
const request={layout,outputs:["figma","react","vue"],components:[{id:"b",name:"Button",businessSlots:{caption:"Save"}}]};
const maps=[{...layout,webReviewed:true,figmaReviewed:true,webTree:{id:"page",kind:"layout",children:[{id:"row",kind:"layout",props:{layout:"row"},children:[{component:"b"}]}]},figmaPlacements:{b:{targetId:"instance"}}},{...btn,kind:"button",webReviewed:true,figmaReviewed:true,componentId:"button",webSlots:{caption:"label"},figmaSlots:{caption:"Text"}}];
const compile=(r=request,m=maps)=>compileRequest(r,catalog,[layout,btn],m);
test("three output targets share content and reviewed nested layout",()=>{const r=compile();assert.equal(r.ready,true);assert.equal(r.outputs.web.components[0].children[0].children[0].props.label,"Save");assert.equal(r.outputs.figma.items[0].textSlots.Text,"Save");assert.equal(r.outputs.figma.items[0].targetId,"instance")});
test("missing approval cannot emit",()=>{assert.equal(compileRequest(request,catalog,[],maps).outputs,null)});
test("missing implementation cannot emit",()=>{assert.equal(compile(request,[]).outputs,null)});
test("missing native placement cannot emit",()=>{assert.equal(compile(request,[{...maps[0],figmaPlacements:{}},maps[1]]).outputs,null)});
test("missing explicit layout cannot emit",()=>{assert.equal(compile(request,[{...maps[0],webTree:null},maps[1]]).outputs,null)});
test("repeated component placement fails",()=>{const m={...maps[0],webTree:{id:"page",kind:"layout",children:[{component:"b"},{component:"b"}]}};assert.equal(compile(request,[m,maps[1]]).outputs,null)});
test("duplicate request IDs fail",()=>{assert.equal(compile({...request,components:[...request.components,...request.components]}).outputs,null)});
test("malformed slots fail",()=>{assert.equal(compile({...request,components:[{...request.components[0],businessSlots:{caption:["not a label"]}}]}).outputs,null)});
test("Figma-only does not need web tree",()=>{assert.equal(compile({...request,outputs:["figma"]},[{...maps[0],webTree:null},maps[1]]).ready,true)});
