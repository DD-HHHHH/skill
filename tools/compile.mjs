
import {readFileSync,writeFileSync} from "node:fs";
import {spawnSync} from "node:child_process";
import {fileURLToPath} from "node:url";
import {compileRequest} from "../core/compile.mjs";
import {compileHTML} from "../core/html-renderer.mjs";
const [request,catalog,approvals,mappings,output,db]=process.argv.slice(2);
if(!output)throw Error("Usage: node tools/compile.mjs request.json catalog.json approvals.json mappings.json output.json [catalog.sqlite]");
const read=p=>JSON.parse(readFileSync(p,"utf8"));
const evidence=fileURLToPath(new URL("./evidence.py",import.meta.url));
const verified=spawnSync(process.env.PYTHON||"python3",[evidence,"--db",db||".private/catalog.sqlite","verify",approvals,mappings],{encoding:"utf8"});
if(verified.status!==0){
 const result={ready:false,blockers:[{reason:"source-evidence-verification-failed",detail:verified.stdout||verified.stderr||String(verified.error)}],outputs:null};
 writeFileSync(output,JSON.stringify(result,null,2));console.error(JSON.stringify(result));process.exit(1);
}
const input=read(request);
const result=(input.outputs?.includes("html")?compileHTML:compileRequest)(input,read(catalog),read(approvals),read(mappings));
writeFileSync(output,JSON.stringify(result,null,2));
console.log(JSON.stringify({ready:result.ready,blockers:result.blockers},null,2));
process.exitCode=result.ready?0:1;
