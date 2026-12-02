# zenofai

[![CI](https://github.com/asadani/zenofai/actions/workflows/ci.yml/badge.svg)](https://github.com/asadani/zenofai/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/zenofai)](https://pypi.org/project/zenofai/)

> **Moved:** this project used to live at `anuj-sadani-infrrd/zenofai`. That repo is no longer maintained; this one is the home of zenofai.

### The Zen of GenAI: principles for AI-assisted software engineering

Writing software with AI is no longer just about what you type. It's about what you **ask**, what you **verify**, what you **understand**, and what you **improve**.

`import this` gave Python a shared mindset. `import zenofai` tries to do the same for working with AI: 16 short principles you can remember, cite by number and argue about.

```bash
pip install zenofai        # or: uv pip install zenofai / uv add zenofai
uvx zenofai --random       # run the CLI without installing (uv)
```

```python
>>> import zenofai
The Zen of GenAI, by Anuj Sadani

1. Clarity of intent is better than volume of output.
2. Prompt with purpose—lazy prompting leads to lazy outcome.
...
```

---

## The principles

Numbers are stable across releases, so "see principle 3" in a code review always means the same thing.

### Ask with intent
1. **Clarity of intent is better than volume of output.**
2. **Prompt with purpose**—lazy prompting leads to lazy outcome.
13. **In deterministic tasks, pin everything you can.**

### Verify before you trust
3. **Verify relentlessly**—AI can hallucinate; your tests should not.
5. **Transparency is a powerful ally.**
9. **Every suggestion deserves scrutiny**—trust is earned, even by models.
10. **Errors should never be silently ignored** unless explicitly understood and accepted.

### Understand what you ship
4. **Human judgment is irreplaceable.**
11. **If code is hard for a human to explain, it's a bad idea.**
12. **If code is easy for a human to explain, it may be a good idea.**
16. **The best output is the one you truly understand.**

### Improve, don't just generate
6. **Readability counts, especially in generated code.**
7. **Refactor good ideas rather than reinventing vague ones.**
8. **Reuse wisdom, not just code.**
14. **Let code be the documentation.**
15. **Bias compounds**—challenge familiar patterns.

Every principle comes with an explanation and a concrete do/don't example: `zenofai --examples`.

---

## Usage

### On import (the easter egg)

```python
import zenofai               # prints the 16 principles
from zenofai import verbose  # prints them with explanations
```

Set `ZENOFAI_QUIET=1` to import without printing.

### Command line

```bash
zenofai               # the 16 principles
zenofai --verbose     # with explanations
zenofai --examples    # with a do/don't example for each
zenofai --themes      # grouped by ask / verify / understand / improve
zenofai -n 3          # one principle in full
zenofai --random      # one at random: a daily reminder for your shell profile
zenofai --checklist   # Markdown checklist for PRs and agent instructions
zenofai --json        # machine-readable
```

`python -m zenofai` works the same way.

### As data

```python
import os; os.environ["ZENOFAI_QUIET"] = "1"
import zenofai

zenofai.get(3).do              # "Run the test suite on generated code, ..."
zenofai.by_theme("verify")     # list of Principle objects
[p.text for p in zenofai.PRINCIPLES]
```

---

## Putting it into your workflow

A slogan is not a process. Reading principles doesn't catch hallucinations; tests, reviews and type checks do. The principles help most when they show up where decisions are made:

- **Pull requests.** Paste `zenofai --checklist` into `.github/pull_request_template.md`. Reviewers can then point to a principle by number.
- **Coding agents.** Add the checklist (or `zenofai --themes`) to `AGENTS.md`, `CLAUDE.md` or your editor's rules file so your agent works by the same standard you review by.
- **Onboarding.** `zenofai --examples` makes a 10-minute read for new team members on how the team uses AI.
- **Daily reminder.** Put `zenofai --random` in your shell profile.

---

## What this is, and isn't

- It **is** a compact, opinionated philosophy and a shared vocabulary for teams.
- It **isn't** a linter, a test runner or a replacement for engineering process. Regulated systems, data pipelines and UI work will need their own concrete checks on top.
- It's **vendor-neutral**: no principle depends on a particular model or tool.

---

## Contributing

The principles should evolve through discussion, not by decree. Propose a new principle, a rewording or a better example by opening an issue. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](https://opensource.org/licenses/MIT)
