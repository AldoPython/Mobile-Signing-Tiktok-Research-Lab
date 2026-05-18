# AI-Assisted Research

AI can help during reverse-engineering research, but it should be treated as a helper, not an authority.

Useful AI-assisted tasks include:

- Brainstorming possible explanations.
- Organizing notes.
- Drafting toy examples.
- Suggesting test cases.
- Summarizing repeated observations.

AI can also be wrong. During this kind of research, plausible explanations can fail when checked against runtime evidence. That is especially common with VM-style control flow, fake execution paths, and code that looks meaningful in a decompiler but does not affect the final output.

A practical workflow is:

- Let AI generate hypotheses.
- Test each hypothesis with controlled input/output comparison.
- Prefer runtime evidence over confident explanations.
- Keep notes on wrong turns.
- Remove target-specific details before publication.

Decompiler output needs the same caution. It is a source of clues, not proof by itself.
