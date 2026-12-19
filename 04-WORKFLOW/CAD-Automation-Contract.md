# CAD automation — tool contract and safe execution

**This ZIP includes NO browser control, SolidWorks API, Onshape API keys, MCP server, or CAD automation runtime.** The user must install/authorize one independently.

## Minimum tool capabilities
1. Read current document/assembly metadata and active units.
2. Create/edit sketches, features and assemblies or execute a reproducible CAD script.
3. Import STEP from a permitted local path or cloud file picker.
4. Query measured geometry, mates and interference; capture screenshot or export an evidence report.
5. Save/export and return stable file references.

## Execution protocol
- Discover tools first. Identify CAD software, version, workspace and account permission.
- Perform a **read-only preflight** before any mutation.
- Present a concise operation plan; request confirmation for project modifications, downloads, uploads and replacements.
- Save a checkpoint / copy before edits; use reversible steps and named features.
- After every import: confirm success, inspect units and bounding box; do not infer success from a click alone.
- For every mate: verify degrees of freedom and run an interference check at multiple travel positions.
- Export STEP only when the user requests it and the export is supported; verify that the file exists.
- Never expose API tokens or credentials in logs, prompts, BOM or public repositories.

## Fallback when no CAD tool is connected
Return a part selection table, dimensional sketch plan, mates list, calculation assumptions and step-by-step manual build instructions. **State explicitly: CAD NOT CREATED.**

## Onshape notes
Browser control or an authorized API integration is required. Public Onshape links may be view-only; check permissions and licensing. A STEP URL cannot be directly assumed to import.

## SolidWorks notes
Authorized desktop control or separately configured automation is required. Confirm version, units, rebuild success and resolved references. Never assume desktop access from a text prompt.
