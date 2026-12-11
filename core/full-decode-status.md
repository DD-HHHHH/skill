# Complete offline binary decode (local verification)

Both newly supplied version-106 files were decoded locally with all message bytes consumed. The original archive remains the authority for byte-for-byte retention. No new private node, image, text, blob, or source archive is included in the public Git repository.

| Source | Nodes | CANVAS pages | Binary blobs | Images | Decoded message bytes |
| --- | ---: | ---: | ---: | ---: | ---: |
| Drafts | 371993 | 14 | 46704 | 919 | 251684100 |
| Component library | 154584 | 78 | 19505 | 505 | 100049507 |
| Total | 526577 | 92 | 66209 | 1424 | 351733607 |

Both sources had no duplicate IDs within the source and no unresolved parent IDs. Counts describe raw records, not distinct approved components. JSON preserves decoded fields and base64 byte arrays; it does not certify visual interpretation of each proprietary property or nested binary blob. Keep the original source and use Python or another lossless numeric JSON reader for 64-bit values. Exact Figma geometry/render semantics, component approval, and original visual regression remain separate work.

## Reproduce privately

Install Python 3 and the zstd command-line program. From the repository root:

```sh
python3 tools/decode_kiwi.py /authorized/path/drafts.fig .private/full-decode/drafts
python3 tools/decode_kiwi.py /authorized/path/components.fig .private/full-decode/components
python3 tools/build_full_index.py .private/full-decode
```

Each source directory contains complete raw node records, binary blob records, schema, other message fields, metadata, image hash manifest and a verification summary. Original image bytes reside in the original archive. Do not commit the .private directory to a public repository. No auto-approval.
