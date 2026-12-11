# Yinglong UI Skill

The original design evidence is retained in `yinglong/`. The cross-target engine is under development; no unverified implementation is an exact replica.

## Local workflow

1. Keep company design assets private and obtain permission before distributing them. Do not commit new exports or private registries to a public repository.
2. Archive original Figma files: `python3 tools/import_fig.py /path/to/source.fig`.
3. Export remaining pages using the local read-only plugin in `tools/figma-exporter/`; save to `.private/figma-pages/`.
4. Run `python3 tools/build_registry.py`, `python3 tools/catalog.py`, and `python3 tools/build_reference_index.py`. Query with `python3 tools/search_catalog.py Button`.
5. Review actual source variants and layout mappings against the original. Store local request, catalog, approvals and implementation mapping JSON in `.private/`. Run `node tools/compile.mjs request.json catalog.json approvals.json mappings.json output.json`. See `core/compile.mjs` and `tests/compile.test.mjs` for the contract and synthetic example.
6. Load approved Figma output into `packages/figma/` development plugin in the correct source document. Web output uses the shared renderer from `packages/react/` or `packages/vue/` and `packages/shared/style.css`.
7. `npm install`, `npm test`, `npm run dev`, `npm run build`. Compare actual original and candidate screenshots using `python3 validation/compare.py reference.png candidate.png` (Pillow required); geometry checker is `validation/geometry.mjs`.

`core/implementation-status.md` records scope and missing coverage. The demo is synthetic, not a source screenshot.

Reviewed layout mappings now require an explicit `webTree` and `figmaPlacements` keyed by request component ID. Native placement values use `targetId` (original instance node ID), not a layer name. See `tests/compile.test.mjs` for the current synthetic example. Earlier mapping files need migration.
