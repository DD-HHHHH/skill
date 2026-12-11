#!/usr/bin/env python3
"""Export every linked Figma Canvas page subtree, preserving raw records and assets.

Usage:
  python tools/export_linked_pages.py DECODE_ROOT STANDARDS_DB SOURCE_FIG OUTPUT
"""
from __future__ import annotations
import argparse, collections, gzip, hashlib, json, pathlib, shutil, sqlite3, zipfile, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.verify_linked_pages import load_manifest, verify, MANIFEST

def resolve_owner(node_id: str, page_roots: set[str], parent_by_id: dict[str, str | None],
                  cache: dict[str, str | None]) -> str | None:
    if node_id in page_roots:
        return node_id
    if node_id in cache:
        return cache[node_id]
    chain = []
    current = node_id
    seen = set()
    while current and current not in page_roots and current not in cache:
        if current in seen:
            raise ValueError(f"parent cycle at {current}")
        seen.add(current)
        chain.append(current)
        current = parent_by_id.get(current)
    owner = current if current in page_roots else cache.get(current)
    for item in chain:
        cache[item] = owner
    return owner

def safe_extract_images(fig_path: pathlib.Path, output: pathlib.Path):
    image_dir = output / "assets" / "images"
    image_dir.mkdir(parents=True, exist_ok=True)
    count = 0
    with zipfile.ZipFile(fig_path) as zf:
        for info in zf.infolist():
            name = info.filename
            if not name.startswith("images/") or name.endswith("/"):
                continue
            rel = pathlib.PurePosixPath(name)
            if ".." in rel.parts or rel.is_absolute():
                raise ValueError(f"unsafe image path in Figma archive: {name}")
            dest = image_dir.joinpath(*rel.parts[1:])
            dest.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(info) as src, dest.open("wb") as dst:
                shutil.copyfileobj(src, dst)
            count += 1
    return count

def export(decode_root: pathlib.Path, db_path: pathlib.Path, fig_path: pathlib.Path,
           output: pathlib.Path, manifest_path: pathlib.Path = MANIFEST):
    manifest = load_manifest(manifest_path)
    verification = verify(db_path, manifest_path)
    output.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as db:
        rows = db.execute(
            "SELECT id,parent,kind,name,record_sha256 FROM standards WHERE source='components'"
        ).fetchall()
    parent_by_id = {r[0]: r[1] for r in rows}
    record_hash_by_id = {r[0]: r[4] for r in rows}
    page_roots = {p["page_node_id"] for p in manifest["pages"]}
    page_by_root = {p["page_node_id"]: p for p in manifest["pages"]}
    cache: dict[str, str | None] = {}

    # Open one gzip writer per selected Canvas page. The original JSONL line is copied unchanged.
    page_dir = {}
    writers = {}
    for root_id, page in page_by_root.items():
        dest = output / "pages" / page["category"] / page["slug"]
        dest.mkdir(parents=True, exist_ok=True)
        page_dir[root_id] = dest
        writers[root_id] = gzip.open(dest / "nodes.jsonl.gz", "wt", encoding="utf-8", compresslevel=6)

    counts = collections.Counter()
    try:
        with gzip.open(decode_root / "nodes.jsonl.gz", "rt", encoding="utf-8") as src:
            for line in src:
                item = json.loads(line)
                node_id = item.get("id")
                if not node_id:
                    continue
                expected_hash = record_hash_by_id.get(node_id)
                actual_hash = hashlib.sha256(line.rstrip("\\n").encode("utf-8")).hexdigest()
                if expected_hash is None or actual_hash != expected_hash:
                    raise AssertionError(f"raw node hash mismatch or unknown node: {node_id}")
                owner = resolve_owner(node_id, page_roots, parent_by_id, cache)
                if owner in writers:
                    writers[owner].write(line if line.endswith("\\n") else line + "\\n")
                    counts[owner] += 1
    finally:
        for writer in writers.values():
            writer.close()

    # Copy complete blob archive and source metadata so vector/blob references can be resolved.
    for name in ("blobs.jsonl.gz", "schema.json", "message-other.json", "images.json", "meta.json", "summary.json"):
        src = decode_root / name
        if src.exists():
            shutil.copy2(src, output / name)

    image_count = safe_extract_images(fig_path, output)
    exported = []
    for root_id, page in page_by_root.items():
        expected = page["page_subtree_node_count"]
        actual = counts[root_id]
        if actual != expected:
            raise AssertionError(f"{page['title']}: expected {expected} nodes, exported {actual}")
        details = {
            "category": page["category"],
            "category_title": page["category_title"],
            "title": page["title"],
            "target_node_id": page["target_node_id"],
            "target_node_type": page["target_node_type"],
            "page_node_id": root_id,
            "page_title": page["page_title"],
            "node_count": actual,
            "nodes_file": str((page_dir[root_id] / "nodes.jsonl.gz").relative_to(output)),
            "figma_url": page["figma_url"],
        }
        (page_dir[root_id] / "page.json").write_text(
            json.dumps(details, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        exported.append(details)

    # Keep a self-contained index and human-readable title grouping next to the exports.
    index = {
        "schema_version": "1.0.0",
        "source": manifest["source"],
        "coverage": manifest["coverage"],
        "verification": verification,
        "asset_image_count": image_count,
        "pages": exported,
    }
    (output / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output / "figma-link-manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    lines = [
        "# Yinglong linked Figma pages export", "",
        f"- Linked targets: {verification['linked_targets']}",
        f"- Full Canvas pages: {verification['unique_canvas_pages']}",
        f"- Raw node records exported: {sum(counts.values()):,}",
        f"- Embedded images extracted: {image_count}",
        "- Each page folder contains the original decoded node JSONL and page metadata.",
        "- `blobs.jsonl.gz` preserves the complete source blob table; `assets/images/` preserves embedded images.",
        "- Figma page titles, target node IDs, parent Canvas IDs and category are listed in `index.json`.",
        "", "## Categories", ""
    ]
    for category, info in manifest["coverage"]["categories"].items():
        lines.append(f"- {info['title']}: {info['count']} targets")
    (output / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return index

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("decode_root", type=pathlib.Path)
    ap.add_argument("standards_db", type=pathlib.Path)
    ap.add_argument("source_fig", type=pathlib.Path)
    ap.add_argument("output", type=pathlib.Path)
    ap.add_argument("--manifest", type=pathlib.Path, default=MANIFEST)
    args = ap.parse_args()
    result = export(args.decode_root, args.standards_db, args.source_fig, args.output, args.manifest)
    print(json.dumps({"pages": len(result["pages"]), "nodes": result["verification"]["page_subtree_node_records"],
                      "images": result["asset_image_count"]}, ensure_ascii=False))

if __name__ == "__main__":
    main()
