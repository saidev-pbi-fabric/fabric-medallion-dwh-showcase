# Proof: pipeline pl_dwh_full_load, Lookup and ForEach

## 2026-12-06: canvas screenshot
Screenshot removed from the public copy because it showed the private workspace.

The canvas shows LookupLoadConfig connected by a green On success line to the ForEach LandSourceFiles. Settings: Sequential ticked, Items starts with @activity(LookupLoadConfig).outp... (text cut off in the screenshot). The ForEach holds no activities yet (Activities 0).

Not yet read back through the definition: the full Items text.

## 2026-12-06: read back through the pipeline definition
Claude read the saved pipeline definition live (read-only call). Matches the recipe: Lookup, then ForEach LandSourceFiles (sequential, On success from the Lookup), with Copy activity CopySourceFile inside. Source: HTTP, GET, Binary, relative URL from item().source_url. Sink: Lakehouse lh_dwh_landing, root Files, Binary, folder from landing_folder plus the UTC trigger date, file name from item().file_name. The pipeline has not run yet.
