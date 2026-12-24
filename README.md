# Stronger Timber

**ἰσχυρὰ ξύλα**

> They took away the old planks as they decayed, putting in new and stronger timber in their place.
>
> Plutarch, on [the ship of Theseus](https://classics.mit.edu/Plutarch/theseus.html)

An AI can write a small tool in a minute, and next year's AI will write a better one. So which part of a tool is worth
keeping?

Our answer: not the code. Keep **what the tool is for** and **how you know it's right**, and let the code be replaced
whenever something better comes along.

## Why the checks matter most

Ask a computer which program is using its processor, and the obvious tool can be badly wrong. In our test, a program
waited a few seconds and then kept one core fully busy. The obvious tool, `ps`, said 0.15 of a core, because it gives an
average since the program started, not what is happening now. Nothing about the answer looked wrong.

An AI writing that tool can easily make the same mistake, and so can the next one. A check that knows the true answer
catches it, whoever wrote the code.

## What a tool looks like

| Part | What it holds | Who can change it |
|---|---|---|
| `purpose.md` | What a person wants, and what a good answer looks like | A person |
| `checks` | Tests where the true answer is known | A person, or an AI with a person's yes |
| `limits.toml` | What the tool is allowed to do | A person |
| `wrong/` | Versions that are wrong on purpose | Anyone can add one |
| `history.md` | What was changed, why, and what was learned | Whoever makes the change adds to it |
| `code/` | The tool itself, in any language | Any AI, at any time |

New code has to pass every check and be measurably better at something. And the checks are checked too: each one has to
catch at least one of the wrong versions, because a check that never fails proves nothing.

## Try it

You need Linux, Python 3.11 or newer, and [bubblewrap](https://github.com/containers/bubblewrap), which stops the tool
from changing files or going online while it is checked.

```bash
./check cpu
```

It takes about ten seconds. To use the tool itself, run `tools/cpu/code/cpu`.

## The question

> If you keep a tool's purpose and its checks, and let the code be replaced, does the tool get better with each new AI
> model, without a person rewriting it?

To find out, give the same everyday tools to weaker and stronger models in three ways: **keep** the first code forever,
**start fresh** every time, or **replace** the code but keep the rest. Then score them all on checks the models never saw.

If starting fresh does just as well, we are wrong, and there is no reason to keep anything.

## Where this stands

This is an idea with one example. The example shows that checks can catch mistakes that look right. It doesn't answer the
question: its code has not been replaced yet, and the same AI wrote the code, the checks and the wrong versions.

Two things are still missing. Nothing compares new code with the old yet, so "measurably better" is up to whoever looks.
And the limits only hold while a tool is being checked, and don't stop it from reading your files, so read a tool before
you use it.

## Related work

- [Freehand](https://arxiv.org/abs/2612.02442) finds that fixed instructions help weaker models and hold back the
  strongest ones.
- [Dynamic Agent Skills](https://arxiv.org/abs/2607.10113) surveys 124 papers on AI agents that store and maintain skills.
- [Large Language Models as Tool Makers](https://arxiv.org/abs/2305.17126) has one model make tools for another to use.
