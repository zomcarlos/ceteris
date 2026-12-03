# Project Data (`data/`)

Files inside `data/raw/` are gitignored to avoid versioning large or restricted datasets. Never commit personally identifiable microdata or API credentials.

## Raw Data Reproduction Instructions
1. Document public URLs, official API endpoints (FRED, World Bank, IPUMS, IBGE, BCB, etc.), extraction dates/versions, and SHA-256 checksums for every file placed in `data/raw/`.
2. Every transformation between `data/raw/` and final estimation datasets must run through versioned scripts in `code/scripts/` and be documented in `artifacts/04_data_lineage.md`.
