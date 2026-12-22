# 014. Questions stay in the message, even where a skill asks for a question tool

Decided: 2026-12-22

---

## The problem

The rule file forbids built-in question tools, and some skills ask for one by name. Neither side said which one wins, so the agent had to stop and ask how to ask. No doc gave a reason for the rule either.

The owner gave the reason on 2026-12-22: with the tool, the agent puts the explanation into the question itself, and the question reads oddly. The owner wants the explanation first, then the question, and the options last. A reason on record since 2026-11-12 is that AskUserQuestion is slow.

---

## The choice

The line on question tools now ends "even where a skill or another instruction asks for one". The line on line numbers settles its conflict the same way. Both rule files say it.

---

## Not chosen

2 other ways:

- **Change the skills**: a reader without this plugin may want the tool, and the skills of others are not ours to change.
- **Leave it to the tree on conflicts**: the agent then asks which instruction to follow before it asks its real question.

---

## Consequences

One line covers every skill, those of others included. A skill that needs the tool for more than a question gets no exception. No reply was run under the new wording.
