<p align="center">
  <img src="docs/media/stronger-timber.svg" width="100%" alt="Stronger Timber, ἰσχυρὰ ξύλα. A Greek vase painting of the ship of Theseus, rowed by mice. Its old planks fall into the sea one by one and new ones take their place. A cracked plank is refused. When every plank is new, the black sail turns white, and the captain, a clockwork mouse, says: same ship!">
  <br>
  <sub>Theseus forgot to change his black sail on the way home. This crew remembers, once every plank has been checked.</sub>
</p>

<p align="center">
  <a href="https://github.com/salty-sec/stronger-timber/actions/workflows/ci.yml"><img src="https://github.com/salty-sec/stronger-timber/actions/workflows/ci.yml/badge.svg?branch=main" alt="Checks on main"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-Apache%202.0-c96f36" alt="Apache 2.0 licence"></a>
  <img src="https://img.shields.io/badge/Python-3.11%2B-c96f36" alt="Python 3.11 or newer">
  <img src="https://img.shields.io/badge/runs%20on-Linux-5b6b79" alt="Runs on Linux">
</p>

<p align="center">
  <a href="#try-it"><b>Try it</b></a> ·
  <a href="#why-the-checks-matter-most">Why checks</a> ·
  <a href="#what-a-tool-looks-like">What a tool looks like</a> ·
  <a href="#the-question">The question</a> ·
  <a href="#where-this-stands">Where this stands</a> ·
  <a href="CONTRIBUTING.md">Contributing</a>
</p>

> They took away the old planks as they decayed, putting in new and stronger timber in their place.
>
> Plutarch, on [the ship of Theseus](https://classics.mit.edu/Plutarch/theseus.html)

An AI can write a small tool in a minute, and next year's AI will write a better one. So which part of a tool is worth
keeping?

**Our answer: not the code.** Keep **what the tool is for** and **how you know it's right**, and let the code be replaced
whenever something better comes along.

<p align="center">
  <img src="docs/media/check.svg" width="100%" alt="A terminal running ./check cpu. The tool passes 11 checks, and then each of the 9 versions that are known to be wrong is caught by one of them.">
  <br>
  <sub>A real run, with the lines shown one by one. The tool has to pass every check, and every wrong version has to be
  caught.</sub>
</p>

## Try it

You need Linux, at least two processor cores, Python 3.11 or newer, and
[bubblewrap](https://github.com/containers/bubblewrap) (`sudo apt install bubblewrap` on Debian and Ubuntu).

```sh
git clone https://github.com/salty-sec/stronger-timber.git
cd stronger-timber
./check cpu             # check the tool, and check the checks; takes about ten seconds
tools/cpu/code/cpu      # use the tool: what is using my processor right now?
```

Bubblewrap stops the tool from changing files or going online while it is checked. It doesn't stop it from reading your
files, and the checks themselves run without limits, so read a tool and its checks before you run them.

<details>
<summary><b>It says that the limits can't be enforced</b></summary>
<br>

Bubblewrap is missing, or your system doesn't let it start. Ubuntu 24.04 and later can restrict the feature it needs.
`sudo sysctl kernel.apparmor_restrict_unprivileged_userns=0` allows it until you restart. That is a security setting for
the whole computer, so it's your choice.

An AI working in a sandbox of its own can't start a second one either. It can use `./check cpu --no-limits`, and the full
check has to pass outside the sandbox afterwards.

</details>

<details>
<summary><b>It says that a check proves nothing yet</b></summary>
<br>

One of the wrong versions wasn't caught by the check that is there for it. Either that check has a gap, or your computer
has only one processor core. The test programs keep several cores busy, and on a single one they get so little time that a
wrong amount can look right.

</details>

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
| `wrong/` | Versions known to be wrong, on purpose or not | Anyone can add one |
| `history.md` | What was changed, why, and what was learned | Whoever makes the change adds to it |
| `tries/` | New code that wasn't accepted, kept to learn from | Anyone can add one |
| `code/` | The tool itself, in any language | Any AI, at any time |

New code has to pass every check and be measurably better at something. And the checks are checked too: each one has to
catch at least one of the wrong versions, because a check that never fails proves nothing.

There is one tool so far, [`cpu`](tools/cpu/purpose.md).

## The question

> If you keep a tool's purpose and its checks, and let the code be replaced, does the tool get better with each new AI
> model, without a person rewriting it?

To find out, give the same everyday tools to weaker and stronger models in three ways: **keep** the first code forever,
**start fresh** every time, or **replace** the code but keep the rest. Then score them all on checks the models never saw.

If starting fresh does just as well, we are wrong, and there is no reason to keep anything.

## Where this stands

This is an idea with one example, and it doesn't answer the question yet. The code hasn't been replaced, and the same AI
wrote the code, the checks and the wrong versions.

Two open models that run on laptops have written versions of their own. We don't expect them to replace the code. They
show what a first version looks like, and they test the checks. All three versions so far passed every check they were
given, and in each one we then found mistakes that no check covered.

So the most important thing we have learned is a warning: **a version can pass every check and still be worse.** It took
tests the model hadn't seen, or someone reading the code, to notice. We keep ours outside this repo, which works for our
own tries but not for anyone else's. How to do it in an open project is a question we haven't answered.

The real test comes next: a stronger model takes over a weaker one's version. [The history](tools/cpu/history.md) has the
details so far.

## Taking part

**The most useful thing you can send is a mistake:** a version that passes every check and is still wrong. New versions,
new tools and results with other models are welcome too, also when they show that the idea doesn't work.

You may use AI tools, as long as you say so. [CONTRIBUTING.md](CONTRIBUTING.md) explains how, and
[SECURITY.md](SECURITY.md) how to report a security problem privately.

## Related work

- [Freehand](https://arxiv.org/abs/2612.02442) finds that fixed instructions help weaker models and hold back the
  strongest ones.
- [Dynamic Agent Skills](https://arxiv.org/abs/2607.10113) surveys 124 papers on AI agents that store and maintain skills.
- [Large Language Models as Tool Makers](https://arxiv.org/abs/2305.17126) has one model make tools for another to use.

## Licence

Stronger Timber is under the [Apache License 2.0](LICENSE). Use it for anything, commercial products included. In return,
the credit stays with the code: if you pass it on, or something made from it, include the licence and what the
[NOTICE](NOTICE) file says about where it came from, and mark the files that you changed.
