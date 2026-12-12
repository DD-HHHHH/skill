import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";
// Prefer repository partitions. Keep V2 artifacts and explicit overrides available.
export function ensureLibrary() {
  if (!process.env.YL_LINKED_PAGES && fs.existsSync("knowledge/catalog.json"))
    return { linked: "knowledge/catalog.json", format: "repository-layers" };
  const linked = process.env.YL_LINKED_PAGES || ".private/linked-pages";
  const fig = "yinglong/源组件库/应龙组件.fig";
  if (fs.existsSync(path.join(linked, "index.json"))) return { linked };
  if (process.env.YL_LINKED_PAGES || !fs.existsSync(fig))
    return { blocker: "linked-pages and local source unavailable" };
  const root = ".private/prototype-source",
    out = root + "/linked-pages";
  process.env.YL_LINKED_PAGES = out;
  if (fs.existsSync(out + "/index.json")) return { linked: out };
  const decode = root + "/decode",
    db = root + "/standards/standards.sqlite";
  const commands = [
    ["decode_kiwi", fig, decode + "/components"],
    ["extract_standards", decode, root + "/standards", "components"],
    ["build_linked_page_manifest", db, root + "/manifest"],
    [
      "export_linked_pages",
      decode + "/components",
      db,
      fig,
      out,
      "--manifest",
      root + "/manifest/manifest.json",
    ],
  ];
  for (const [tool, ...args] of commands) {
    const x = spawnSync(
      process.env.YL_PYTHON || "python3",
      ["tools/" + tool + ".py", ...args],
      { encoding: "utf8", env: { ...process.env, PYTHONUTF8: "1" } },
    );
    if (x.status !== 0)
      return {
        blocker: tool + ": " + (x.error?.message || x.stderr.slice(-500)),
      };
  }
  return { linked: out };
}
