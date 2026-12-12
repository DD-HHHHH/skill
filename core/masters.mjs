import fs from "node:fs";
import { createGunzip } from "node:zlib";
import { createInterface } from "node:readline";
import { createHash } from "node:crypto";
import { parseRecord } from "./library.mjs";
// Stream exact IDs only. A Drafts symbol ID cannot identify a component in
// another Figma document unless a stable key or a reviewed mapping links it.
export async function masters(tree) {
  const wanted = new Map();
  for (const n of tree) {
    const g = n.symbolData?.symbolID;
    if (n.type !== "INSTANCE" || !g) continue;
    const id = g.sessionID + ":" + g.localID;
    if (!wanted.has(id))
      wanted.set(id, {
        id,
        namespace: "drafts",
        instances: [],
        status: "missing",
      });
    wanted.get(id).instances.push(n.id);
  }
  const directory = "yinglong/Drafts/layers";
  let remaining = wanted.size;
  for (const name of fs
    .readdirSync(directory)
    .filter((f) => f.endsWith(".jsonl.gz"))) {
    if (!remaining) break;
    const source = directory + "/" + name;
    const stream = fs.createReadStream(source).pipe(createGunzip());
    const lines = createInterface({ input: stream, crlfDelay: Infinity });
    for await (const line of lines) {
      const id = /^\{"id":"([^"]+)"/.exec(line)?.[1];
      const match = wanted.get(id);
      if (!match || match.status !== "missing") continue;
      const record = parseRecord(line);
      Object.assign(match, {
        source,
        status: record.type === "SYMBOL" ? "local-symbol" : "reference-only",
        name: record.name,
        type: record.type,
        key: record.componentKey || record.key,
        hash: createHash("sha256").update(line).digest("hex"),
        properties: record.componentPropDefs,
        children: record.children,
      });
      remaining--;
    }
  }
  return [...wanted.values()];
}
