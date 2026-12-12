#!/usr/bin/env python3
"""Verify every user-supplied Figma node link against the decoded source index."""
from __future__ import annotations
import argparse, json, sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / ".private" / "linked-page-manifest" / "manifest.json"

def load_manifest(path: Path = MANIFEST):
    return json.loads(path.read_text(encoding="utf-8"))

def verify(db_path: Path, manifest_path: Path = MANIFEST, docs_dir: Path | None = None):
    m = load_manifest(manifest_path)
    if docs_dir is None:
        docs_dir = ROOT / "yinglong" / "组件终极形态"
    pages = m["pages"]
    assert len(pages) == 64, f"expected 64 linked targets, got {len(pages)}"
    if docs_dir.exists():
        expected_files = {p["target_node_id"].replace(":", "-") + ".md" for p in pages}
        actual_files = {p.name for p in docs_dir.glob("*.md") if p.name != "README.md"}
        assert actual_files == expected_files, (
            f"detail document set mismatch; missing={sorted(expected_files-actual_files)}, "
            f"extra={sorted(actual_files-expected_files)}"
        )
        index_path = docs_dir / "README.md"
        assert index_path.exists(), "missing categorized component README.md"
        index_text = index_path.read_text(encoding="utf-8")
        for filename in expected_files:
            assert f"({filename})" in index_text, f"missing detail link from index: {filename}"
    target_ids = [p["target_node_id"] for p in pages]
    page_ids = [p["page_node_id"] for p in pages]
    assert len(set(target_ids)) == len(target_ids), "duplicate target node IDs"
    assert len(set(page_ids)) == len(page_ids), "duplicate canvas page IDs"
    expected_categories = {k: v["count"] for k, v in m["coverage"]["categories"].items()}
    actual_categories = {}
    for p in pages:
        actual_categories[p["category"]] = actual_categories.get(p["category"], 0) + 1
    assert actual_categories == expected_categories, "category coverage mismatch"

    with sqlite3.connect(db_path) as db:
        db.row_factory = sqlite3.Row
        rows = db.execute(
            "SELECT id,parent,kind,name,record_sha256 FROM standards WHERE source='components'"
        ).fetchall()
        by_id = {r["id"]: r for r in rows}
        parent = {r["id"]: r["parent"] for r in rows}
        children = {}
        for r in rows:
            children.setdefault(r["parent"], []).append(r["id"])

        page_node_total = 0
        for p in pages:
            target = by_id.get(p["target_node_id"])
            root = by_id.get(p["page_node_id"])
            assert target is not None, f"missing target: {p['target_node_id']}"
            assert root is not None and root["kind"] == "CANVAS", f"missing Canvas: {p['page_node_id']}"
            assert target["kind"] == p["target_node_type"], f"target type drift: {p['title']}"
            assert root["name"].strip() == p["page_title"], f"page title drift: {p['title']}"
            assert target["record_sha256"] == p["target_record_sha256"], f"target record changed: {p['title']}"
            assert root["record_sha256"] == p["page_record_sha256"], f"page record changed: {p['title']}"
            assert p["figma_url"].split("node-id=")[-1] == p["target_node_id"].replace(":", "-")
            # Each supplied link must have a matching source-derived Markdown detail page.
            doc_path = docs_dir / (p["target_node_id"].replace(":", "-") + ".md")
            assert doc_path.exists(), f"missing detail document: {doc_path}"
            first_line = doc_path.read_text(encoding="utf-8").splitlines()[0]
            assert first_line == "# " + p["title"], f"title mismatch in {doc_path}: {first_line}"
            # Walk the target's ancestors; the target must belong to the declared Canvas page.
            current = p["target_node_id"]
            seen = set()
            while current != p["page_node_id"]:
                assert current not in seen, f"parent cycle for {p['title']}"
                seen.add(current)
                current = parent.get(current)
                assert current is not None, f"target is not inside page: {p['title']}"
            # Confirm the complete page subtree and direct children are still exact.
            stack = list(children.get(p["page_node_id"], []))
            count = 1
            while stack:
                node_id = stack.pop()
                count += 1
                stack.extend(children.get(node_id, []))
            assert count == p["page_subtree_node_count"], f"subtree count drift: {p['title']}"
            direct = children.get(p["page_node_id"], [])
            assert len(direct) == p["page_direct_child_count"], f"direct child count drift: {p['title']}"
            actual_top = set(direct)
            expected_top = {n["node_id"] for n in p["top_level_nodes"]}
            assert actual_top == expected_top, f"top-level index drift: {p['title']}"
            page_node_total += count

        assert page_node_total == m["coverage"]["page_subtree_node_records"]
        assert len({p["page_node_id"] for p in pages if p["target_node_type"] == "FRAME"}) == 5
    return {
        "linked_targets": len(pages),
        "unique_canvas_pages": len(set(page_ids)),
        "frame_targets": sum(p["target_node_type"] == "FRAME" for p in pages),
        "page_subtree_node_records": page_node_total,
        "categories": actual_categories,
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("database", type=Path)
    ap.add_argument("--manifest", type=Path, default=MANIFEST)
    ap.add_argument("--docs-dir", type=Path, default=ROOT / "yinglong" / "组件终极形态")
    args = ap.parse_args()
    result = verify(args.database, args.manifest, args.docs_dir)
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
