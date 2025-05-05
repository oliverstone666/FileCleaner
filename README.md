# FileCleaner

Small solo utility to scan folders, list large or old files, and generate a cleanup plan. Focus is on simple, scriptable usage without any external deps.

Planned bits (incremental, evenings/weekends):
- CLI args: target path, modes (largest, oldest), limits
- Dry-run report to stdout and JSON
- Ignore patterns via `.filecleanerignore`
- Optional interactive confirm (later)

No build/run requirements here; this is a hobby repo with incremental commits.

Quick usage
- `python3 -m src.cli . --mode largest --limit 15`
- `python3 -m src.cli . --mode oldest --json`
