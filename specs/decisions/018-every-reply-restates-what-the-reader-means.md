# 018. Every reply restates what the reader means

Decided: 2026-12-24

---

## The problem

The rules asked the agent to say how it reads the goal only when the task is undefined. In a discussion, or on a task that looked clear, a wrong reading showed only in the body of the reply. The owner asked for more replies that say what the owner means.

---

## The choice

The brief of a reply opens with `<restatement>`: what I mean, as a complete sentence in the agent's own words. It is due in every reply, unless my message only answers a question of the agent's.

On 2026-12-28 the owner let the agent choose how to restate, and held that restating the context is needed. The line now asks for what I mean and the context that the reply depends on, in the form and position that suit the reply. It is still due in every reply.

The goal left `<definition>`, since the restatement holds it. `<definition>` keeps the scope and the completion criteria.

---

## Not chosen

6 other ways:

- **A fixed format, such as "You mean: <my intent>"**: the owner turned it down, since every reply would then open with the same words.
- **Only when my message is ambiguous**: the model judges that condition, and in [004](004-a-recap-takes-the-place-of-the-big-picture-block.md) a condition of that kind was missed in 10 of 10 replies of one task.
- **Every reply with no exception**: a message such as "yes" has nothing to restate.
- **The restatement inside the lead, with no line of its own**: the agent's pick on 2026-12-28, to bring the answer to the first line. The owner holds that the context is needed.
- **A fixed place after the lead**: offered the same day, and the owner left the place to the agent.
- **A sixth want in the rule file**: the restatement serves "I want a discussion to progress quickly".

---

## Consequences

The restatement may repeat my words instead of my intent, as the optional recap did in chats of one turn. It may also settle on one opening phrase without being told to. No reply was run under the line, and the rubric has no line for it.
