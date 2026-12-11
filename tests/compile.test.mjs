
import test from "node:test";import assert from "node:assert/strict";import {compileRequest} from "../core/compile.mjs";
const layout={namespace:"fixture",nodeId:"layout"},btn={namespace:"fixture",nodeId:"button"};
const catalog=[{...btn,name:"Button",state:"default",evidence:"synthetic",slots:["caption"]}];
const request={layout,outputs:["figma","react","vue"],components:[{id:"b",name:"Button",businessSlots:{caption:"Save"}}]};
const maps=[{...layout,webReviewed:true,figmaReviewed:true,placements:["b"]},{...btn,kind:"button",webReviewed:true,figmaReviewed:true,targetName:"Slot",componentId:"button",webSlots:{caption:"label"},figmaSlots:{caption:"Text"}}];
test("three output targets share a source and content",()=>{const r=compileRequest(request,catalog,[layout,btn],maps);assert.equal(r.ready,true);assert.equal(r.outputs.web.components[0].children[0].props.label,"Save");assert.equal(r.outputs.figma.items[0].textSlots.Text,"Save")});
test("missing approval cannot emit",()=>{assert.equal(compileRequest(request,catalog,[],maps).outputs,null)});
test("missing implementation cannot emit",()=>{assert.equal(compileRequest(request,catalog,[layout,btn],[]).outputs,null)});
