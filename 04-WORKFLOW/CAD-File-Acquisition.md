# Vendor CAD acquisition SOP

1. Match the exact product **SKU and selected variant** on an official manufacturer product page.
2. Locate a CAD download or Onshape document link. Save the **direct** link separately from the product page; do not fabricate one.
3. Confirm extension/format (STEP, STP, SLDPRT, SLDASM etc), units, version and license. STEP files may lack metadata and need geometry validation.
4. Request permission to download/import. Reject suspicious executable attachments, unexpected archive content and third-party macro instructions.
5. Download through authorized tooling; record source, retrieval date, local path, SHA-256, byte size and status.
6. Import into the authorized CAD environment. Inspect **bounding box, bore, hole pattern, orientation and units** against the official drawing.
7. Record import evidence, any mismatches and revised status in `outputs/cad-acquisition-ledger.csv`.
8. If CAD is unavailable: request approval for a **clearly labeled proxy**, keep separate from verified vendor geometry and do not claim it is production-ready.

**No vendor CAD models are bundled in this release.** Product URLs and collection pages do not prove CAD availability. Respect vendor licensing and redistribution limits.
