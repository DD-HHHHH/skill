# Local read-only Figma page exporter

Use Figma desktop development plugins (Plugins > Development > Import plugin from manifest). If Figma requests a plugin ID, create a local development plugin and use its generated ID in manifest.json. Open an authorized document, choose a stable source namespace and export all pages, one download per page. Save files to .private/figma-pages/ and run the registry builder. Large pages may exceed browser/plugin memory; split them or export through an approved source parser. No network calls, edits, or publication.

Exports available plugin properties only; unsupported/mixed values are explicitly marked. This does not guarantee complete binary vector geometry, image bytes, inaccessible remote masters, variables, fonts or render parity. Keep the original .fig as the authoritative lossless archive. Run and verify the plugin in Figma before relying on it.
