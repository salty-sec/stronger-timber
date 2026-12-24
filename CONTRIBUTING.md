# Contributing to Stronger Timber

Thank you for wanting to help. You don't need to be an expert, and you don't need to write code. This page says what
helps most, how to send a change, and the few rules there are.

## Ways to help

- **Find a mistake that the checks miss.** This is worth more than anything else here. Use a tool, or read its code, and
  tell us when the answer is wrong although every check passes.
- **Give a tool to another model.** Let it write its own version, and send us what came out, good or bad. Please say what
  the model could see, how long it took, and how many tries it had.
- **Add a wrong version.** A believable mistake that no check catches is a gap in the checks.
- **Suggest or write a tool.** Good ones are small, useful every day, and have answers that can be known for certain.
- **Help with the open question.** How can an open project test new code with checks that its author, or its author's
  model, hasn't seen? [Open an issue](https://github.com/salty-sec/stronger-timber/issues) if you have an idea.
- **Improve the text.** If a sentence confused you, it will confuse the next person.

## Changing a tool

**New code** goes into the tool's `code/` folder. It has to pass `./check TOOL` and be measurably better at something, so
say what, and how you measured it. If it isn't accepted, it can still go into `tries/`, so that others can learn from it.

**A new check** has to know the true answer, and has to catch at least one wrong version. If none fails it, add one that
does. A check that is changed to let new code pass needs a very good reason.

**A purpose or a limit** is changed by a person, not by a model. Open an issue first.

**The history** gets an entry with every change: what changed, why, and what the next one to work on it should know.

If you have tests that no model has seen yet, please don't put them in the pull request. Say that you have them, and what
came out.

## Adding a tool

Make a folder in `tools/` with these parts, and look at [`tools/cpu`](tools/cpu) for an example:

- `purpose.md`: what a person wants, in their own words, and how the tool is called.
- `limits.toml`: how long it may take, and whether it may change files or go online.
- `code/`: one program that can be run, in any language.
- `wrong/`: versions that are wrong in ways that somebody could really get wrong.
- `history.md`: who or what wrote the first version, and what was learned.
- `checks`: a program that can be run. It reads one JSON object, which has the time limit and the command to start each
  version:

  ```json
  {"seconds": 5, "commands": {"code/cpu": ["…"], "wrong/any-order": ["…"]}}
  ```

  It prints one JSON object, with a list for each version. Each entry is the name of a check, whether it passed, and a
  detail for the reader:

  ```json
  {"code/cpu": [["busiest first", true, ""]], "wrong/any-order": [["busiest first", false, ""]]}
  ```

## Using AI tools

**You are welcome to use AI tools, and you have to say so.** This project is about code that AI writes, and most of what
is here was written by one. What we ask is that everybody can see where a change came from.

**Say it in the pull request.** The form has a place for it. Two things are enough:

1. **which tool or model** you used, such as "Claude Code" or "Qwen 4 through Betty";
2. **what it did**: wrote the code, wrote a check, found the mistake, wrote the description.

For example: *"I found the mistake. Qwen 4, through Betty, wrote the new code, and I wrote the check."*

This goes for code, checks, documentation, and the text of issues and reviews. If you aren't sure, mention it. It is never
held against a change.

**You answer for what you send.** So please read all of it, run the checks, and answer questions in a review yourself. A
pull request that hides its use of AI, or that its author clearly hasn't read, will be closed.

## Sending a change

1. Fork the repository and make a branch from `main`.
2. Make the change, and run `./check TOOL`. It has to end with "All good."
3. Open a pull request to `main` and fill in the form. One change per pull request makes it much quicker to read.

## Two things to be careful with

**Personal details.** Issues and pull requests are public. A list of the programs on your computer can say more about you
than you want, and so can file paths and names, so look through what you paste.

**Other people's code.** Send only what you wrote yourself, or what has a licence that allows it; say where it came from
and keep its notice. This holds for code that a tool wrote for you as well.

## The licence of what you send

Stronger Timber is under the [Apache License 2.0](LICENSE). By sending a contribution you agree that it is published under
that licence, and you confirm that you have the right to do so. You keep the copyright to your own work.

## Being decent to each other

Be patient and kind, assume that the other person means well, and argue about the work, never about who did it. Insults,
harassment and discrimination aren't tolerated, and maintainers may remove comments or people for them.
