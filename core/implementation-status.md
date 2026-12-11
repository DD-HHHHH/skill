
# Implementation status (V0.2 development)

- Local raw source archive + SHA-256 object deduplication: implemented, no binary node decode.
- Registry and SQLite search: implemented; complete original corpus ingestion is not yet verified.
- Matcher: exact ID/name/state/variant, explicit allow-list and allowed business slots. No fuzzy or semantic guessing.
- Native Figma clone adapter: source frame must be in the open document, target instance names unique, text slots explicitly named. Supports original native component swaps, not arbitrary generation or cross-file layout cloning. Requires desktop verification and approved inputs.
- React and Vue: 23 shared semantic component types. These are development implementations, NOT verified replicas of the 64 original index entries. Existing source CSS tokens are reused; component behavior and CSS not evidenced in the source are engineering proposals. Unsupported component families fail explicitly.
- Validation: geometry and PNG difference tools, basic shared interaction unit tests, synthetic cross-framework demo. Actual Figma reference screenshots, fonts, browser render parity, accessibility and original component state coverage are pending.
- Public repository: no new source exports, images, internal data or private inventory in this commit.

Run:
```sh
python3 tools/import_fig.py /path/to/source1.fig /path/to/source2.fig
python3 tools/build_registry.py
python3 tools/catalog.py
python3 tools/search_catalog.py Button
npm install
npm test
npm run dev
npm run build
```

The .private output must remain local. Do not call this a complete V1.0 until all original variants and layouts have verified source mapping, native and frontend implementations, and passing reference comparisons.

## Verified existing-corpus coverage

CI run 48711357225 completed the coverage job: 293,566 distinct source-scoped node records, zero duplicate IDs, and no missing files from existing page/image manifests. This is coverage of the existing repository corpus, not the entire newly supplied Drafts binary. The browser test initially failed at navigation because baseURL was missing; this revision corrects that configuration. Native Figma runtime and reference visual validation remain pending.

## Review hardening
CI 48711737607 passed 9 unit/SSR tests, production build, a Chromium interaction test and synthetic React/Vue comparison (12 changed pixels of 514064). The next revision rejects duplicate request identities, namespace collisions, unsupported slot types, missing approved explicit layout trees and duplicate native placements. Native targets use source instance IDs and structural paths into the cloned layout, not ambiguous names. This is not Figma runtime verification. Review flags still require actual source comparison.
