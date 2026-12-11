
import React from "react";
import {describe} from "../shared/model.mjs";
function render(x,key=0){
 if(x===null||x===undefined||typeof x!=="object")return x;
 const {class:className,...attrs}=x.attrs||{};
 return React.createElement(x.tag,{...attrs,className,key},...(x.children||[]).map(render));
}
export function Yinglong({components,values={},onChange,onAction}){
 return React.createElement("div",{className:"yl-root"},...components.map((c,i)=>render(describe(c,{values,onChange,onAction}),i)));
}
