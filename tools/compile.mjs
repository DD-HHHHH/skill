
import {readFileSync,writeFileSync} from "node:fs";
import {compileRequest} from "../core/compile.mjs";
const [request,catalog,approvals,mappings,output]=process.argv.slice(2);
if(!output)throw Error("Usage: node tools/compile.mjs request.json catalog.json approvals.json mappings.json output.json");
const read=p=>JSON.parse(readFileSync(p,"utf8"));
const result=compileRequest(read(request),read(catalog),read(approvals),read(mappings));
writeFileSync(output,JSON.stringify(result,null,2));
console.log(JSON.stringify({ready:result.ready,blockers:result.blockers},null,2));
process.exitCode=result.ready?0:1;
