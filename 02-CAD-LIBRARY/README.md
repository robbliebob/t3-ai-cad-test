# CAD source index
`component-index.csv` lists **product source URLs** with `status=SOURCE_ONLY` and `cad_downloaded=NO` unless separately verified. Entries may represent product families rather than exact SKUs. Verify variants, licenses, dimensions and direct CAD links before importing.

`wheel-collections-to-index.csv` identifies **partial** collection coverage for Thrifty Bot pulleys, WCP wheels/hubs and REV ION wheels. Do not claim the full collections were indexed.

The `tools/validate_library.py` script checks CSV shape, URL syntax, duplicates and statuses. It does **not** browse vendor websites or verify product pages.
