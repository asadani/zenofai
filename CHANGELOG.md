# Changelog

## 0.2.0

### Added
- Principles grouped into four themes: ask, verify, understand, improve. Numbers are unchanged.
- A do/don't example for every principle.
- `zenofai` command (also `python -m zenofai`) with `--verbose`, `--examples`, `--themes`, `-n N`, `--random`, `--checklist` and `--json`.
- `--checklist` prints a Markdown checklist for PR templates and coding-agent instruction files.
- Structured data API: `zenofai.PRINCIPLES`, `zenofai.get(n)`, `zenofai.by_theme(name)`.
- `ZENOFAI_QUIET=1` imports without printing.
- Tests, GitHub Actions CI, CONTRIBUTING.md.
- The project now lives at github.com/asadani/zenofai.

### Changed
- Principle 13 is now "In deterministic tasks, pin everything you can." Temperature 0 isn't available on every API and doesn't guarantee identical output; pinning the model, prompt and settings and validating the output does more.
- Explanations for 4, 5 and 12 sharpened (accountability, disclosing AI use, explainable is necessary but not sufficient).
- Requires Python 3.9+ (3.8 reached end of life in October 2024).

### Fixed
- Version mismatch: package metadata said 0.1.1 while `__version__` said 0.2.0.
- Removed the duplicate `setup.cfg`, which pointed to `README.md` while the file was `readme.md`.
- Running the CLI no longer prints the principles twice.

## 0.1.1
- Initial release (at github.com/anuj-sadani-infrrd/zenofai).
