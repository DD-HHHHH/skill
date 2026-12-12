
import React,{useState} from "react";import{createRoot}from"react-dom/client";import{createApp,h,ref}from"vue";
import {Yinglong as R} from "../packages/react/index.mjs";import{Yinglong as V}from"../packages/vue/index.mjs";import "../packages/shared/style.css";
const components=[{id:"form",kind:"layout",props:{label:"Synthetic asset manager"},children:[{id:"name",kind:"input",props:{label:"Asset name",placeholder:"Name"}},{id:"active",kind:"checkbox",props:{label:"Active"}},{id:"status",kind:"select",props:{label:"Status",options:["Pending","Ready"]}},{id:"submit",kind:"button",props:{label:"Save"}},{id:"table",kind:"table",props:{columns:[{key:"name",label:"Name"},{key:"status",label:"Status"}],rows:[{name:"Example A",status:"Ready"}]}}]}];
function Demo(){const[v,set]=useState({status:"Ready"});return React.createElement(R,{components,values:v,onChange:(k,x)=>set(s=>({...s,[k]:x})),onAction:k=>console.log(k)})}
createRoot(document.getElementById("react")).render(React.createElement(Demo));
createApp({setup(){const values=ref({status:"Ready"});return()=>h(V,{components,values:values.value,onChange:(k,x)=>values.value={...values.value,[k]:x},onAction:k=>console.log(k)})}}).mount("#vue");
