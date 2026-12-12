import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { gzipSync } from "node:zlib";
import { search, walk, retrieve, plan, kind } from "../core/prototype.mjs";
import { compileHTML } from "../core/html-renderer.mjs";
import { library, parseRecord } from "../core/library.mjs";
import { bind, render } from "../core/html.mjs";
import { compileRequest } from "../core/compile.mjs";
import { compare } from "../tools/visual.mjs";
import { PNG } from "pngjs";
test("existing titles, node identity, aliases, category", () => {
  assert.equal(search().length, 64);
  assert.equal(search("搜索框")[0].node_id, search("72086:226133")[0].node_id);
  assert.equal(
    search("输入框", "06-form-input").some((x) => x.title.startsWith("Input ")),
    true,
  );
  assert.equal(search("Button", "05-navigation").length, 0);
  assert.equal(
    kind({ tag: "input", attr: {}, label: "搜索任务编码" }),
    "Search",
  );
});
test("missing, repeated and cyclic descendants block", () => {
  const node = { id: "x", children: ["x"] };
  assert.throws(() => walk(node, new Map()));
  assert.throws(() => walk(node, new Map([["x", node]])));
});
test("title-selected library preserves parent and rejects mismatched raw tree", (t) => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "yl-v3-"));
  t.after(() => fs.rmSync(dir, { recursive: true, force: true }));
  const title = search("72086:226133")[0];
  const index = {
    source: { figma_file_key: title.source_file_key },
    pages: [
      {
        target_node_id: title.node_id,
        title: title.title,
        page_node_id: title.node_id,
        nodes_file: "data.gz",
        node_count: 2,
      },
    ],
  };
  fs.writeFileSync(path.join(dir, "index.json"), JSON.stringify(index));
  const guid = { sessionID: 72086, localID: 226133 };
  const rows = [
    { id: title.node_id, record: { guid, type: "CANVAS" } },
    {
      id: "9:1",
      record: {
        guid: { sessionID: 9, localID: 1 },
        type: "SYMBOL",
        parentIndex: { guid },
      },
    },
  ];
  const write = () =>
    fs.writeFileSync(
      path.join(dir, "data.gz"),
      gzipSync(rows.map((x) => JSON.stringify(x)).join("\n")),
    );
  write();
  const lib = library(title, dir);
  assert.equal(lib.symbols[0].parent, title.node_id);
  assert.equal(lib.symbols[0].recordSha256.length, 64);
  assert.throws(() => library({ ...title, node_id: "1:1" }, dir));
});
test("compare all six real same-title boards; title alone cannot authorize", () => {
  const a = { title: "数据挖掘 · Arena", nodes: [] };
  const result = retrieve(a, { width: 1921, height: 1080 });
  assert.equal(result.boards.filter((b) => b.title === "数据挖掘").length, 6);
  assert.equal(result.best, null);
  assert.equal(plan(a, result).mappings.length, 0);
  assert.equal(result.trees.get("108762:301718").length, 179);
});
test("html web target requires reviewed layout and variant", () => {
  const layout = { namespace: "fixture", nodeId: "layout" };
  const source = { namespace: "fixture", nodeId: "control" };
  const req = {
    layout,
    components: [{ id: "btn", ...source }],
    outputs: ["html"],
  };
  const catalog = [{ ...source, evidence: "fixture" }];
  const mappings = [
    {
      ...layout,
      webReviewed: true,
      webTree: { id: "root", kind: "layout", children: [{ component: "btn" }] },
    },
    { ...source, webReviewed: true, kind: "button" },
  ];
  assert.equal(compileRequest(req, catalog, [], mappings).ready, false);
  assert.equal(
    compileRequest(req, catalog, [source, layout], mappings).ready,
    true,
  );
  const artifact = compileHTML(req, catalog, [source, layout], mappings);
  assert.match(artifact.outputs.html, /<button class="yl-button"/);
  assert.equal(compileHTML(req, catalog, [], mappings).outputs, null);
  assert.throws(() => bind({ page: null }, {}, { request: req }));
});
test("renderer retains original handlers and escapes closing script in metadata", () => {
  const out = render('<body><button onclick="x()">Go</button></body>', [
    { label: "</script><script>bad()" },
  ]);
  assert.ok(out.includes('onclick="x()"'));
  assert.equal(out.match(/<script/g).length, 1);
  assert.ok(out.includes("--arena-primary"));
});
test("pixel comparison catches one altered pixel and lost region", () => {
  const a = {
    png: new PNG({ width: 2, height: 2, fill: true }),
    nodes: [{ id: 0, tag: "button" }],
  };
  const b = { png: new PNG({ width: 2, height: 2, fill: true }), nodes: [] };
  b.png.data[0] = 255;
  const result = compare(a, b, [0], () => os.devNull);
  assert.equal(result.changed, 1);
  assert.equal(result.items[0].missing, true);
});
test("nonfinite numbers stay unknown and strings retain their original content", () => {
  assert.deepEqual(parseRecord('{"name":"NaN","a":NaN,"b":-Infinity}'), {
    name: "NaN",
    a: null,
    b: null,
  });
  assert.throws(() => parseRecord("{bad}"));
});
