#!/usr/bin/env python3
"""Build a source-derived manifest for every Figma link supplied by the user."""
from __future__ import annotations
import argparse, collections, json, pathlib, re, sqlite3

ROOT = pathlib.Path(__file__).resolve().parents[1]
INPUT = ROOT / "standards" / "figma-link-input.json"
CATEGORY_TITLES = {
    "01-foundations": "基础设计规范",
    "02-page-templates": "页面模板",
    "03-ai-experience": "AI 体验",
    "04-basic-components": "基础组件",
    "05-navigation": "导航组件",
    "06-form-input": "表单与数据输入",
    "07-data-display": "数据展示",
    "08-feedback": "反馈与消息",
    "09-layout-and-pattern-demos": "布局、排版与交互示例",
}

def slug_for(title: str, node_id: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return slug or "page-" + node_id.replace(":", "-")

def subtree_count(root_id: str, children: dict[str, list[tuple]]) -> int:
    stack = list(children.get(root_id, []))
    count = 1
    while stack:
        row = stack.pop()
        count += 1
        stack.extend(children.get(row[0], []))
    return count

def build_catalog(manifest: dict) -> str:
    lines = [
        "# 应龙组件_终极形态：64 个 Figma 节点分类索引", "",
        "> 根据用户提供的 64 个唯一 Figma node-id，在仓库中的原始 `.fig` 解码数据库中逐一匹配节点标题。输入文本有 128 次链接文本/目标 URL 出现，去重后为 64 个目标。保留原始标题与状态符号，不将标题中的勾号解释为质量验收。", "",
        "## 覆盖总览", "", "| 指标 | 数量 |", "|---|---:|",
        "| 用户提供的唯一目标节点 | 64 |",
        "| 对应 Figma Canvas 页面 | 64 |",
        "| 目标为 Frame（位于 Canvas 内） | 5 |",
        f"| 全部 64 个 Canvas 页面子树节点 | {manifest['coverage']['page_subtree_node_records']:,} |",
        f"| 页面直属一级节点 | {manifest['coverage']['page_top_level_nodes']:,} |", "",
        "| 分类 | 数量 |", "|---|---:|",
    ]
    for key, value in manifest["coverage"]["categories"].items():
        lines.append(f"| {value['title']} | {value['count']} |")
    lines += [
        "", "## 使用规则", "",
        "- 所有目标都使用 `target_node_id` 定位；不可仅按显示名称匹配。",
        "- `page_node_id` 是完整 Canvas 页；五个 demo 目标是 Canvas 内 Frame，保留其父 Canvas 全页作为上下文。",
        "- 每页的直属一级节点 ID 和名称均在 JSON 清单 `top_level_nodes` 中。",
        "- GitHub Actions 从原始 `.fig` 重新解码并导出每个页面完整子树，保留节点原始 JSONL、Blob、图片资源和源元数据。",
        "- 观测值不是自动批准的 token；按源 ID、变量绑定、实例覆盖及审核记录使用。", "",
    ]
    for category in CATEGORY_TITLES:
        lines += [f"## {CATEGORY_TITLES[category]}", ""]
        for page in manifest["pages"]:
            if page["category"] != category:
                continue
            lines += [
                f"### {page['title']}",
                f"- Figma target: `{page['target_node_id']}` ({page['target_node_type']})",
                f"- Canvas page: **{page['page_title']}** · `{page['page_node_id']}`",
                f"- Page subtree: {page['page_subtree_node_count']:,} nodes; {page['page_direct_child_count']} top-level nodes",
                f"- Target subtree: {page['target_subtree_node_count']:,} nodes; {page['target_direct_child_count']} direct children",
                f"- [Open in Figma]({page['figma_url']})", "",
            ]
    return "\n".join(lines)

def build(db_path: pathlib.Path, output: pathlib.Path, input_path: pathlib.Path = INPUT,
          check_catalog: pathlib.Path | None = None) -> dict:
    source = json.loads(input_path.read_text(encoding="utf-8"))
    targets = source["targets"]
    assert len(targets) == 64, f"expected 64 input targets, got {len(targets)}"
    assert len({x["node_id"] for x in targets}) == 64, "duplicate input node ID"
    assert all(x["category"] in CATEGORY_TITLES for x in targets), "unknown category"

    with sqlite3.connect(db_path) as db:
        rows = db.execute(
            "SELECT id,parent,kind,name,ordinal,record_sha256 FROM standards WHERE source='components'"
        ).fetchall()
    by_id = {r[0]: r for r in rows}
    children: dict[str, list[tuple]] = collections.defaultdict(list)
    for row in rows:
        children[row[1]].append(row)
    for items in children.values():
        items.sort(key=lambda r: r[4] if r[4] is not None else -1)

    pages = []
    for item in targets:
        target_id = item["node_id"]
        target = by_id.get(target_id)
        assert target is not None, f"target missing from source: {target_id}"
        title = (target[3] or "").strip()
        assert title == item["title"], f"source title changed for {target_id}: {title!r}"
        assert target[2] in ("CANVAS", "FRAME"), f"unsupported linked node type: {target[2]}"
        page_id = target_id if target[2] == "CANVAS" else target[1]
        root = by_id.get(page_id)
        assert root is not None and root[2] == "CANVAS", f"parent Canvas missing for {target_id}"
        # Confirm selected target belongs to the chosen page.
        current = target_id
        seen = set()
        while current != page_id:
            assert current not in seen, f"parent cycle: {target_id}"
            seen.add(current)
            current = by_id.get(current, (None, None))[1]
            assert current is not None, f"target not within page Canvas: {target_id}"
        page_children = children.get(page_id, [])
        top = [{
            "node_id": row[0], "type": row[2], "name": row[3], "ordinal": row[4],
            "direct_child_count": len(children.get(row[0], []))
        } for row in page_children]
        figma_url = (
            f"https://www.figma.com/design/{source['source_file_key']}/"
            f"%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id={target_id.replace(':', '-')}"
        )
        pages.append({
            "category": item["category"],
            "category_title": CATEGORY_TITLES[item["category"]],
            "slug": slug_for(title, target_id),
            "title": title,
            "target_node_id": target_id,
            "target_node_type": target[2],
            "target_parent_id": target[1],
            "target_record_sha256": target[5],
            "page_node_id": page_id,
            "page_title": (root[3] or "").strip(),
            "page_node_type": root[2],
            "page_record_sha256": root[5],
            "page_direct_child_count": len(page_children),
            "page_subtree_node_count": subtree_count(page_id, children),
            "target_direct_child_count": len(children.get(target_id, [])),
            "target_subtree_node_count": subtree_count(target_id, children),
            "top_level_nodes": top,
            "figma_url": figma_url,
        })
    pages.sort(key=lambda p: (p["category"], p["title"]))
    category_counts = collections.Counter(p["category"] for p in pages)
    roots = {p["page_node_id"] for p in pages}
    assert len(roots) == 64, "the 64 targets do not map to 64 distinct Canvas pages"
    manifest = {
        "schema_version": "1.0.0",
        "source": {
            "name": source["source_name"],
            "figma_file_key": source["source_file_key"],
            "repository_source": "yinglong/源组件库/应龙组件.fig",
            "decoded_source": "components",
            "note": "Titles and IDs are resolved and checked against the decoded source archive."
        },
        "input": {
            "unique_target_node_ids": len(targets),
            "expected_link_occurrences_in_pasted_text": 128
        },
        "coverage": {
            "linked_target_nodes": len(pages),
            "unique_canvas_pages": len(roots),
            "frame_targets": sum(p["target_node_type"] == "FRAME" for p in pages),
            "page_subtree_node_records": sum(p["page_subtree_node_count"] for p in pages),
            "page_top_level_nodes": sum(p["page_direct_child_count"] for p in pages),
            "categories": {
                key: {"title": title, "count": category_counts.get(key, 0)}
                for key, title in CATEGORY_TITLES.items()
            }
        },
        "pages": pages
    }
    output.mkdir(parents=True, exist_ok=True)
    (output / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    catalog = build_catalog(manifest)
    (output / "catalog.md").write_text(catalog, encoding="utf-8")
    if check_catalog:
        committed = check_catalog.read_text(encoding="utf-8")
        missing = [
            p for p in pages
            if f"### {p['title']}" not in committed or f"`{p['target_node_id']}`" not in committed
        ]
        if missing:
            details = ", ".join(f"{p['title']} ({p['target_node_id']})" for p in missing)
            raise AssertionError(f"committed title catalogue is missing source targets: {details}")
    return manifest

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("database", type=pathlib.Path)
    ap.add_argument("output", type=pathlib.Path)
    ap.add_argument("--input", type=pathlib.Path, default=INPUT)
    ap.add_argument("--check-catalog", type=pathlib.Path, default=ROOT / "standards" / "figma-link-catalog.md")
    args = ap.parse_args()
    result = build(args.database, args.output, args.input, args.check_catalog)
    print(json.dumps(result["coverage"], ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
