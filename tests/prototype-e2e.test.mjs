import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { spawnSync } from "node:child_process";
const input = process.env.YL_MINING_HTML;
test(
  "private mining prototype, real board retrieval and replay",
  { skip: !input, timeout: 300000 },
  () => {
    const out =
      process.env.YL_TEST_OUT ||
      fs.mkdtempSync(path.join(os.tmpdir(), "yinglong-qa-"));
    const r = spawnSync(process.execPath, ["tools/prototype.mjs", input, out], {
      encoding: "utf8",
      timeout: 280000,
    });
    assert.equal(r.status, 0, r.stderr);
    const load = (name) =>
      JSON.parse(fs.readFileSync(path.join(out, name + ".json")));
    const qa = load("qa"),
      mapping = load("mapping"),
      manifest = load("manifest");
    assert.equal(
      load("retrieval").boards.filter((x) => x.title === "数据挖掘").length,
      6,
    );
    assert.ok(mapping.page?.id);
    assert.ok(
      manifest.columns.length &&
        mapping.modules.length &&
        mapping.mappings.length,
    );
    assert.ok(mapping.mappings.every((x) => x.decision === "pending"));
    assert.ok(qa.mounted > 0 && qa.mounted === qa.expected);
    assert.deepEqual(qa.errors, []);
    assert.ok(qa.sameText && qa.nodes[0] === qa.nodes[1]);
    assert.deepEqual(qa.tokenDifferences, []);
    assert.ok(
      qa.widths.every((w) => w.sameText && w.overflow[1] <= w.overflow[0]),
    );
    assert.ok(
      qa.interactions.length > 0 && qa.interactions.every((x) => x.equal),
    );
    assert.ok(qa.interactions.some((x) => x.changed));
    assert.ok(
      qa.visual.items.every(
        (x) => !x.missing && x.textEqual && x.geometry <= 6,
      ),
    );
    assert.equal(qa.release, false);
  },
);
