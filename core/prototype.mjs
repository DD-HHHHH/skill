import fs from "node:fs";
import { gunzipSync } from "node:zlib";
import { createHash } from "node:crypto";
import { supported } from "../packages/shared/model.mjs";
import { library, parseRecord } from "./library.mjs";
const read = (p) => fs.readFileSync(p, "utf8"),
  json = (p) => JSON.parse(read(p));
const norm = (s) =>
  String(s ?? "")
    .toLowerCase()
    .replace(/[^\p{L}\p{N}]/gu, "");
const guid = (g) => g && g.sessionID + ":" + g.localID;
const digest = (x) =>
  createHash("sha256").update(JSON.stringify(x)).digest("hex");
const source = "yinglong/Drafts/";
export function walk(root, map, seen = new Set()) {
  if (!root || seen.has(root.id))
    throw Error("missing or repeated child " + root?.id);
  seen.add(root.id);
  return [root, ...root.children.flatMap((id) => walk(map.get(id), map, seen))];
}
export function retrieve(a, viewport) {
  const words = new Set(
    a.nodes
      .filter((n) => n.visible)
      .flatMap((n) => [n.text, n.label])
      .map(norm)
      .filter((x) => x.length >= 2 && x.length < 40),
  );
  const title = norm(a.title.split(/[·|—]/)[0]);
  const changes = json("knowledge/updates.json");
  const names = new Map(changes.rows.map((row) => [row[0], row[3]]));
  const pages = Object.entries(json(source + "pages.json"))
    .map(([id, name]) => {
      const live = names.get(id.replace("-", ":"));
      const t = norm(live || name);
      return {
        id,
        name,
        score: !t
          ? 0
          : title === t || title === norm(name)
            ? 100
            : title.includes(t) || (t.includes(title) && title)
              ? 60
              : words.has(t)
                ? 10
                : 0,
      };
    })
    .sort((x, y) => y.score - x.score);
  const boards = [],
    trees = new Map();
  for (const p of pages.filter((x) => x.score && x.score === pages[0].score)) {
    const file = source + "layers/" + p.id + ".jsonl.gz";
    const index = read(source + "pages/" + p.id + ".md");
    const rows = gunzipSync(fs.readFileSync(file))
      .toString()
      .trim()
      .split("\n")
      .map(parseRecord);
    const map = new Map(rows.map((r) => [r.id, r]));
    if (map.size !== rows.length) throw Error("duplicate IDs");
    const root = map.get(p.id.replace("-", ":"));
    for (const id of root.children) {
      if (changes.absent.includes(id)) continue;
      const b = map.get(id);
      if (b.type !== "FRAME" || !index.includes(id)) continue;
      const tree = walk(b, map),
        texts = new Set(
          tree.map((n) => norm(n.textData?.characters)).filter(Boolean),
        );
      const hits = [...words].filter((x) => texts.has(x));
      const names = tree
        .map((n) => n.name)
        .join(" ")
        .toLowerCase();
      const structure = [
        ...new Set(
          a.nodes
            .filter((n) => n.visible)
            .map(kind)
            .filter((k) => k && names.includes(k.toLowerCase())),
        ),
      ];
      const geometry =
        ((Math.min(viewport.width, b.size.x) /
          Math.max(viewport.width, b.size.x)) *
          Math.min(viewport.height, b.size.y)) /
        Math.max(viewport.height, b.size.y);
      const cardCount = a.nodes.filter(
        (n) => n.visible && kind(n) === "Card" && n.w > 160 && n.h > 80,
      ).length;
      const tileGroups = new Map();
      for (const node of tree)
        if (
          node.size?.x > b.size.x * 0.12 &&
          node.size.x < b.size.x * 0.45 &&
          node.size.y > 80 &&
          node.size.y < b.size.y * 0.5
        ) {
          const key =
            guid(node.parentIndex?.guid) +
            "/" +
            node.size.x +
            "x" +
            node.size.y;
          tileGroups.set(key, (tileGroups.get(key) || 0) + 1);
        }
      const repeat = Math.max(0, ...tileGroups.values());
      const cardScore = cardCount >= 3 && repeat >= 3 ? 18 : 0;
      const score =
        cardScore +
        (norm(changes.rename[id] || b.name) === norm(p.name) ? 30 : 0) +
        hits.length * 2 +
        structure.length * 3 +
        geometry * 10;
      boards.push({
        id,
        title: changes.rename[id] || b.name,
        snapshotTitle: b.name,
        parent: p.id.replace("-", ":"),
        file,
        size: b.size,
        hits,
        geometry,
        structure,
        cardCount,
        repeat,
        cardScore,
        score,
        count: tree.length,
        instances: tree.filter((x) => x.type === "INSTANCE").length,
        sha256: digest(tree),
      });
      trees.set(id, tree);
    }
  }
  boards.sort((a, b) => b.score - a.score);
  const best = boards[0];
  return {
    pages,
    boards,
    trees,
    best:
      best && best.hits.length && best.score !== boards[1]?.score ? best : null,
  };
}
export function kind(n) {
  const c = n.attr.class || "",
    t = n.tag;
  if (t === "input")
    return n.attr.type === "date"
      ? "DatePicker"
      : /搜索|查询|search/i.test(n.label + " " + n.attr.type)
        ? "Search"
        : n.attr.type === "checkbox"
          ? "Checkbox"
          : "Input";
  if (t === "select") return "Select";
  if (t === "svg") return "Icon";
  if (t === "a" || /text-link|link-button/.test(c)) return "Link";
  if (/page-number|paging/.test(c) || /^(上一页|下一页)$/.test(n.label))
    return "Pagination";
  if (/nav-item|sidebar-nav/.test(c)) return "Menu";
  if (/^(tabs|main-tabs)\b/.test(c) || n.role === "tab") return "Tabs";
  if (t === "summary") return "Dropdown";
  if (t === "button") return "Button";
  if (/^(table|form|dialog|progress|textarea)$/.test(t))
    return t === "textarea" ? "Input" : t[0].toUpperCase() + t.slice(1);
  if (n.role === "dialog" || /(^| )dialog( |$)/.test(c)) return "Dialog";
  if (/(^|[- ])(status|tag)([- ]|$)/.test(c)) return "Tag";
  if (/\bcard\b/.test(c)) return "Card";
  if (/\bavatar\b/.test(c)) return "Avatar";
  if (/\bdrawer\b/.test(c)) return "Drawer";
  if (n.action) return "Unknown";
}
export const region = (n) =>
  /^(aside|header|main|section|nav|footer|article|form|dialog|table)$/.test(
    n.tag,
  ) ||
  /\b(toolbar|filter-row|tabs|sidebar|paging|topbar|surface|page-title|drawer|card)\b/.test(
    n.attr.class || "",
  );
function sample(png, n) {
  const x = Math.floor(n.x + Math.min(8, n.w / 2)),
    y = Math.floor(n.y + n.h / 2);
  if (x < 0 || y < 0 || x >= png.width || y >= png.height) return null;
  return [
    ...png.data.subarray((y * png.width + x) * 4, (y * png.width + x) * 4 + 3),
  ];
}
const cache = new Map();
export function search(q, category) {
  const aliases = json("knowledge/aliases.json");
  q = Object.hasOwn(aliases, q) ? aliases[q] : q;
  const { targets, source_file_key } = json("standards/figma-link-input.json");
  return targets
    .filter(
      (t) =>
        (!category || category === t.category) &&
        (!q ||
          t.node_id === q ||
          norm(t.title).includes(norm(q)) ||
          t.category === q),
    )
    .map((t) => ({
      ...t,
      source_file_key,
      path: "yinglong/组件终极形态/" + t.node_id.replace(":", "-") + ".md",
    }));
}
function variants(t) {
  const linked = library(t);
  if (linked) return linked.symbols;
  if (!cache.has(t.path)) {
    const rows = fs.existsSync(t.path)
      ? read(t.path)
          .split("\n")
          .map((l) => l.split("|").map((v) => v.trim()))
          .filter((r) => r[3] === "SYMBOL")
          .map(([, name, id, , size, radius]) => {
            const [w, h] = size.split("×").map(Number);
            return { id, name, w, h, radius };
          })
      : [];
    cache.set(t.path, rows);
  }
  return cache.get(t.path);
}
const ratio = (a, b) => (a && b ? Math.min(a, b) / Math.max(a, b) : 0);
export function plan(a, result) {
  const { best, trees } = result,
    tree = trees.get(best?.id) || [];
  prepare(tree);
  const modules = a.nodes.filter(region).map((n) => {
    const scope = a.nodes.slice(n.id, n.id + 1 + count(n, a.nodes));
    const words = new Set(
      scope.map((x) => norm(x.text || x.label)).filter((s) => s.length >= 2),
    );
    const candidates = tree
      .filter((x) => x.size && ["FRAME", "INSTANCE", "GROUP"].includes(x.type))
      .map((x) => {
        const hits = treeWords.get(x.id) || [];
        return {
          id: x.id,
          title: x.name,
          hits: hits.filter((w) => words.has(w)),
          geometry: ratio(n.w, x.size.x) * ratio(n.h, x.size.y),
        };
      })
      .filter((x) => x.hits.length)
      .sort((x, y) => y.hits.length * y.geometry - x.hits.length * x.geometry)
      .slice(0, 3);
    return { id: n.id, heading: n.label, candidates };
  });
  function count(n, all) {
    return n.children.reduce((s, i) => s + 1 + count(all[i], all), 0);
  }
  const mappings = [];
  for (const n of a.nodes) {
    const parent = a.nodes[n.parent],
      k =
        kind(parent || { attr: {} }) === "Tabs" && n.action ? "Tabs" : kind(n);
    if (!k) continue;
    let m = parent;
    while (m && !region(m)) m = a.nodes[m.parent];
    const module = modules.find((x) => x.id === m?.id);
    const state = n.disabled ? "disabled" : n.selected ? "selected" : "default";
    const titles = search(k).filter(
      (t) => t.title.split(" ")[0].toLowerCase() === k.toLowerCase(),
    );
    const candidates = titles.map((t) => {
      const lib = library(t);
      const terms = t.title.split(" ").map(norm).filter(Boolean);
      const context = tree
        .filter(
          (x) =>
            terms.some((s) => norm(x.name).includes(s)) &&
            ["FRAME", "INSTANCE", "SYMBOL"].includes(x.type),
        )
        .map((x) => {
          const hits = treeWords.get(x.id) || [];
          const exact = hits.includes(norm(n.label)) && !!n.label;
          const geometry = ratio(n.w, x.size?.x) * ratio(n.h, x.size?.y);
          const inModule =
            module?.candidates.some((y) => branches.get(y.id)?.has(x.id)) ||
            false;
          return {
            id: x.id,
            title: x.name,
            parent: guid(x.parentIndex?.guid),
            master: guid(x.symbolData?.symbolID),
            namespace: "drafts",
            type: x.type,
            componentKey: x.componentKey ?? null,
            size: x.size,
            exact,
            geometry,
            inModule,
            score: 4 * Number(exact) + geometry + Number(inModule),
          };
        })
        .sort((x, y) => y.score - x.score)
        .slice(0, 3);
      const pixel = a.png && n.visible ? sample(a.png, n) : null;
      const options = variants(t)
        .map((v) => {
          const geometry = ratio(n.w, v.w) * ratio(n.h, v.h);
          const status =
            state === "disabled"
              ? /disabled[^,=]*=true|状态=disabled|状态=禁用/i.test(v.name)
              : state === "selected"
                ? /selected[^,=]*=true|状态=selected|状态=选中/i.test(v.name)
                : /normal|默认|default/i.test(v.name) &&
                  !/禁用=true/i.test(v.name);
          const radius = Number(v.radius) === parseFloat(n.style.borderRadius);
          const icon = n.children.some((i) => a.nodes[i].tag === "svg");
          const props = v.name.includes("图标=" + icon);
          const visual =
            v.fill && pixel
              ? 1 -
                Math.hypot(
                  ...["r", "g", "b"].map(
                    (key, i) => v.fill[key] - pixel[i] / 255,
                  ),
                ) /
                  Math.sqrt(3)
              : null;
          const spacing = v.gap != null && parseFloat(n.style.gap) === v.gap;
          const score =
            geometry * 4 +
            Number(status) +
            Number(radius) * 0.5 +
            Number(props) +
            (visual || 0) +
            Number(spacing) * 0.5;
          return {
            ...v,
            visual,
            spacing,
            geometry,
            status,
            radiusMatch: radius,
            props,
            score,
          };
        })
        .sort((x, y) => y.score - x.score)
        .slice(0, 3);
      return {
        ...t,
        context,
        options,
        pixel,
        partition: lib?.page ?? null,
        variantCount: variants(t).length,
        ambiguous: options.length > 1 && options[0].score === options[1].score,
        detailAvailable: fs.existsSync(t.path),
        implementation: supported.includes(k.toLowerCase())
          ? k.toLowerCase()
          : null,
        confidence:
          context.length && options.length ? "candidate" : "insufficient",
        approval: "unverified",
      };
    });
    const row = {
      id: n.id,
      parent: n.parent,
      module: m?.id,
      kind: k,
      state,
      label: n.label,
      props: {
        value: n.value,
        options: n.options,
        placeholder: n.attr.placeholder,
        disabled: n.disabled,
      },
      styleRef: "source-ast.json#/nodes/" + n.id + "/style",
      events: n.action
        ? [
            n.tag === "select"
              ? "change"
              : n.tag === "input"
                ? "input"
                : "click",
          ]
        : [],
      candidates,
      decision: "pending",
    };
    row.reason = !best
      ? "page unresolved"
      : !titles.length
        ? "no title"
        : !candidates[0].context.length
          ? "no instance evidence"
          : !candidates[0].options.length
            ? "no symbol evidence"
            : "variant or approval unresolved";
    mappings.push(row);
  }
  return { page: best, modules, mappings };
}
const treeWords = new Map(),
  branches = new Map();
export function prepare(tree) {
  treeWords.clear();
  branches.clear();
  const map = new Map(tree.map((x) => [x.id, x]));
  for (const n of tree) {
    const descendants = walk(n, map);
    branches.set(n.id, new Set(descendants.map((x) => x.id)));
    treeWords.set(n.id, [
      ...new Set(
        descendants.map((x) => norm(x.textData?.characters)).filter(Boolean),
      ),
    ]);
  }
}
