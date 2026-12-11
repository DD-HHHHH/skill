# Design execution protocol / 全量收录执行协议

## Coverage is not approval

Retain every original source, page, artboard, node, component variant, image and available source relationship. Do not discard historical, hidden, internal, duplicate, or unnamed records. Mark such records as unreviewed or reference-only until a human approves their use. Do not count nodes as independent components. Use source-scoped IDs; a node ID alone is not globally unique.

Existing sources under yinglong/ remain authoritative. For a known application instance, use its exact local overrides and geometry; for a new component variant use the matching approved component master. Distinguish Drafts application tokens from generic component-library styles; do not merge conflicting values based on their names. Source frame versions and fonts must be resolved before any exact-match claim.

## Workflow

1. Determine requested output (Figma, React, Vue or all) and business requirements.
2. Locate all relevant candidates in the generated registry. Read the actual source records, not only a summary. Select a human-approved layout and exact component variants; log source namespace, node ID, variant/state, dimensions and any overrides.
3. Produce a machine-readable plan using design-plan.schema.json. Separate locked appearance from editable business data. For unknown variants, dimensions or behavioral semantics, record a blocker and stop strict generation; never invent a source match.
4. Figma: prefer copying original native instances or importing authorized published component keys. Keep Auto Layout, component links and variants; change only approved business slots. Do not flatten to an image.
5. React/Vue: share the same tokens, CSS, assets, component contracts, fixtures and interaction state model. Do not use unrelated default component-library styles. Preserve accessible keyboard and focus behavior; identify engineering additions absent from the original.
6. Verify geometry, font availability, state coverage, asset licensing, data changes, screenshots under matching viewport/browser/device pixel ratio, and functional behavior. Compare fixed visual regions only when business content differs. Record differences; do not promise pixel identity without measured evidence.

## Source precedence

- Application replica: approved exact Drafts instance > its master and overrides > documented sample.
- Generic reusable component: approved native component library variant > matching approved application usage > documented inference (requires approval).
- Historical or unknown sources are reference only.
- New visual decisions are proposals, never source facts.

## Confidentiality

Keep unapproved assets and generated inventory local/private. The exporter is read-only. Do not publish exports or assets without authorization. Never redistribute font files.
