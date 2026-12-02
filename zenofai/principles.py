"""The principles as structured data. Importing this module prints nothing
beyond what ``import zenofai`` itself prints (silence that with ZENOFAI_QUIET=1).
"""

from dataclasses import dataclass
from typing import Dict, List, Tuple

THEMES: Dict[str, str] = {
    "ask": "Ask with intent",
    "verify": "Verify before you trust",
    "understand": "Understand what you ship",
    "improve": "Improve, don't just generate",
}


@dataclass(frozen=True)
class Principle:
    number: int
    text: str
    explanation: str
    theme: str
    do: str
    dont: str


PRINCIPLES: Tuple[Principle, ...] = (
    Principle(
        1, "Clarity of intent is better than volume of output.",
        "Define your goal precisely; a targeted, concise result is more valuable than pages of unfocused code.",
        "ask",
        do="State the input, output, constraints and one example before asking for code.",
        dont="\"Write me a data pipeline\" and then accept 400 lines you didn't scope.",
    ),
    Principle(
        2, "Prompt with purpose—lazy prompting leads to lazy outcome.",
        "Thoughtful, well-structured prompts guide the AI to meaningful solutions; vague or hasty prompts produce shallow or irrelevant results.",
        "ask",
        do="Give the relevant files, the error message and what you already tried.",
        dont="Paste \"fix it\" with no context and re-roll until something compiles.",
    ),
    Principle(
        3, "Verify relentlessly—AI can hallucinate; your tests should not.",
        "Write and run tests, review edge cases and validate assumptions. Don't accept AI output at face value.",
        "verify",
        do="Run the test suite on generated code, and add a test for the case you asked about.",
        dont="Merge because the code \"looks right\" and the model sounded confident.",
    ),
    Principle(
        4, "Human judgment is irreplaceable.",
        "AI can suggest options, but decisions about design, security, ethics and fit remain with you. Using AI does not transfer accountability.",
        "understand",
        do="Treat the model's design proposal as one input; decide and record why.",
        dont="Ship an auth change because \"the AI said it was secure\".",
    ),
    Principle(
        5, "Transparency is a powerful ally.",
        "Make it visible how AI was used and how it reached its suggestions. Understanding the rationale helps you debug, improve and trust the code.",
        "verify",
        do="Ask the model to explain its reasoning, and note AI-assisted changes in the PR.",
        dont="Hide that a tricky module was generated, leaving reviewers to guess.",
    ),
    Principle(
        6, "Readability counts, especially in generated code.",
        "Prioritize clear naming, consistent style and simple structure so anyone, including future you, can maintain the output.",
        "improve",
        do="Rename, split and simplify generated code to match your codebase's conventions.",
        dont="Keep `data2`, `temp_result` and a 90-line function because it works.",
    ),
    Principle(
        7, "Refactor good ideas rather than reinventing vague ones.",
        "Integrate AI improvements into existing code; avoid generating entirely new, unvetted implementations.",
        "improve",
        do="Ask for a focused diff against the existing function.",
        dont="Let the model rewrite the whole module from scratch to fix one bug.",
    ),
    Principle(
        8, "Reuse wisdom, not just code.",
        "Learn patterns, idioms and best practices from AI suggestions. Don't copy blindly—understand and adapt.",
        "improve",
        do="When a suggestion teaches you an idiom, use it deliberately next time.",
        dont="Copy the same generated snippet into five places without knowing why it works.",
    ),
    Principle(
        9, "Every suggestion deserves scrutiny—trust is earned, even by models.",
        "Review each line of AI-generated code for correctness, performance and security risks.",
        "verify",
        do="Check that every imported package and API actually exists and does what's claimed.",
        dont="Install a dependency name the model invented.",
    ),
    Principle(
        10, "Errors should never be silently ignored unless explicitly understood and accepted.",
        "Log, handle or escalate exceptions. If you suppress an error, document why doing so is safe.",
        "verify",
        do="Catch the specific exception and say in a comment why it is safe to continue.",
        dont="Accept a generated `except Exception: pass` that hides real failures.",
    ),
    Principle(
        11, "If code is hard for a human to explain, it's a bad idea.",
        "Keep the ability to say what each function and module does. Opaque AI output often hides brittle logic.",
        "understand",
        do="Explain the generated function to a colleague (or a rubber duck) before merging.",
        dont="Merge a clever regex or one-liner nobody on the team can read.",
    ),
    Principle(
        12, "If code is easy for a human to explain, it may be a good idea.",
        "Favor straightforward implementations where the rationale and flow are clear, even if they're more verbose. Easy to explain is necessary, not sufficient.",
        "understand",
        do="Prefer the plain loop you can explain over the generated metaprogramming trick.",
        dont="Assume simple code is correct and skip testing it.",
    ),
    Principle(
        13, "In deterministic tasks, pin everything you can.",
        "Fix the model version, prompt and settings (temperature 0 where the API offers it), and still validate the output: no setting guarantees identical results.",
        "ask",
        do="Version prompts in the repo, pin the model ID and check output against a schema.",
        dont="Rely on \"temperature=0\" alone and assume tomorrow's SQL will match today's.",
    ),
    Principle(
        14, "Let code be the documentation.",
        "Aim for self-explanatory code with meaningful names and structure. Avoid comments that merely restate the code.",
        "improve",
        do="Delete generated comments like `# increment i` and keep the ones that explain why.",
        dont="Ship every line wrapped in AI-written narration.",
    ),
    Principle(
        15, "Bias compounds—challenge familiar patterns.",
        "Question repetitive or biased suggestions inherited from training data. Make your code reflect your domain's needs, not the model's defaults.",
        "improve",
        do="Ask whether the suggested library, pattern or data assumption fits your context.",
        dont="Accept the most common Stack Overflow pattern because the model always suggests it.",
    ),
    Principle(
        16, "The best output is the one you truly understand.",
        "Only integrate AI-generated code once you can trace its logic, justify its existence and foresee its behavior under different conditions.",
        "understand",
        do="Be able to answer \"what happens if this input is empty?\" for code you merge.",
        dont="Merge code you would have to ask the model to explain back to you.",
    ),
)


def by_theme(theme: str) -> List[Principle]:
    """Return the principles in one theme (ask, verify, understand, improve)."""
    if theme not in THEMES:
        raise ValueError("unknown theme %r; choose from %s" % (theme, ", ".join(THEMES)))
    return [p for p in PRINCIPLES if p.theme == theme]


def get(number: int) -> Principle:
    """Return principle by its stable number (1-16)."""
    for p in PRINCIPLES:
        if p.number == number:
            return p
    raise KeyError(number)
