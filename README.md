# Yinglong UI Skill

This repository retains the existing design knowledge base under `yinglong/`. The new full-coverage workflow is additive; existing sources and design records are not replaced.

## Work locally

1. Follow your organization's permission rules. Do not commit private design files, exported nodes, screenshots or generated inventories to a public repository.
2. Run `python3 tools/build_registry.py` to index the local source component records, all pages, images, existing artboard metadata, and draft layer database. Output is written under `.private/`.
3. For additional Figma files, use the read-only exporter in `tools/figma-exporter/`. Open the authorized source file and export each page, then put the JSON exports under `.private/figma-pages/` and rerun the registry builder.
4. Read `core/design-protocol.md` before generating any UI. Validate a design plan with `python3 tools/check_plan.py plan.json`.

This is a coverage and evidence layer, not a complete React/Vue library or a finished Figma generator. Native rendering, component implementation, font parity, and visual regression remain separate milestones.
