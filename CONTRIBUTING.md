# Contributing to zenofai

The Zen of GenAI is meant to be a shared philosophy, so changes to the principles go through open discussion.

## Kinds of change

| Change | How |
| --- | --- |
| Typo, packaging, CLI or test fix | Open a PR directly. |
| Better explanation or do/don't example | Open a PR; explain why the new example is clearer. |
| Rewording a principle | Open an issue labelled `principle` first. |
| Adding or removing a principle | Open an issue labelled `principle` first; expect a longer discussion. |

## What makes a good principle

- **Vendor-neutral.** It applies whatever model, editor or agent you use.
- **Durable.** It should still make sense when today's tools are gone.
- **Actionable.** It has a concrete "do" and "don't" you could spot in a code review.
- **Short.** One line, memorable, in the spirit of `import this`.
- **Distinct.** It says something the other principles don't.

## Stable numbering

Principle numbers never change meaning, so citations like "principle 3" stay valid. A removed principle's number is retired, not reused. A new principle gets the next free number and is placed in a theme.

## Development

No dependencies are needed to run the tests:

```bash
python -m unittest discover -s tests -v
```

The principles live in `zenofai/principles.py`. Everything else (README, CLI output, checklist) is generated from or checked against that file, so edit it first.

## Releasing

1. Bump `version` in `pyproject.toml` and `__version__` in `zenofai/__init__.py` (a test checks they match), and add a section to `CHANGELOG.md`.
2. Merge to `main`.
3. Create a GitHub release with tag `v<version>` (for example `v0.3.0`).

The `Publish to PyPI` workflow then tests, builds and uploads to PyPI via trusted publishing. It refuses to run if the tag doesn't match the version. No API token is needed.
