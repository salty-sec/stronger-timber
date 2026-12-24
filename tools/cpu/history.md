# History

Newest first. Each entry says what changed, why, and what the next one to work on this should know.

## 2026-12-24: one check is fixed for small computers

The entry below describes the problem. A person said yes to changing the check, and Claude Opus 5.6 changed it. It is the
one called "work by helpers that are gone in a moment is not lost". No other check was changed.

- **What changed.** Up to 0.25 cores of that work could be missing. Now it is 0.25 cores or half of the work, whichever is
  less. So no version that failed before can pass now.
- **What was tested.** On a virtual computer with two cores, `forgets-the-helpers` was caught in five runs out of five, and the
  code and both tries passed every time. A 16-core laptop held to one, two, three, four and all of its cores gave the same
  result in eight runs out of eight.
- **What to know.** With a single core, "a program with a strange name" comes close to the same problem: its allowance is
  0.1 cores, and that is about all the program gets. So the page asks for two cores.

## 2026-12-24: the checks need four cores

Nothing about the tool or its checks was changed. On a computer with two cores, `./check` failed, and it was right to.

- **One check had no power there.** The test programs want almost nine cores. With two, the one with short-lived helpers
  only got 0.2 of a core, and its check allows a difference of 0.25. So `forgets-the-helpers` slipped through.
- **The rule about wrong versions caught it.** The tool itself passed every check, so without that rule the result would
  have looked fine.
- **With four cores it works**, in three runs out of three.

An allowance that shrinks with the program's share could fix it. That changes a check, so a person has to agree first.

## 2026-12-23: the same first task for a bigger model

NemoChonk Nano, an open model with 95 billion parameters where Qwen 4 has 35, started from exactly what Qwen had for its
first try: the purpose, the limits and the first nine checks. Its version is `tries/first-try-by-nemochonk`. One try each,
so this is one data point, not a ranking.

| | Qwen 4's first try | NemoChonk's first try |
|---|---|---|
| Time, and tokens written | 34 minutes, 35,000 | 19 minutes, 18,000 |
| The nine checks it was given | all pass | all pass |
| All eleven checks | 3 fail | all pass |
| Ten tests neither was told about | 3 fail | all pass |
| Three tests written after reading NemoChonk's code | 1 fails | 3 fail |
| Names the program behind helpers that are gone quickly | yes | no |

- **It avoided Qwen's mistakes without being warned.** It handles options before a script, too.
- **It has weak spots of its own.** Scripts in Perl, Ruby or Node are only called `perl`, `ruby` or `node`. A program that
  starts while the tool is watching isn't named. The list for a person has no limit: 46 lines in one test.
- **The settings were not quite equal.** NemoChonk had half the room for each answer and for the conversation, and more
  time, because it writes more slowly.
- **The last tests are not neutral.** They look for this version's weak spots, as two earlier ones did for Qwen's.

The code stays as it is. No check covers those three weak spots yet.

## 2026-12-23: a second try, not accepted either

First, two checks were added for the mistakes of the first try, which makes eleven. That try is now one of the wrong
versions. Then Qwen 4 got its own code back and was asked to make it pass, in a new conversation. It took 16 minutes. The
result is `tries/second-try-by-qwen4`.

- **It found both causes and fixed them**, and passes all eleven checks. It answers in 1.0 second, the current code in 1.5.
- **It mixes up some scripts.** `python3 -u a.py` and `python3 -u b.py` became one line that names neither, because of
  the option before the script. Its first try got this right. Two tests it wasn't told about caught it, and no check does.
- **It threw the good idea away.** To fix the lifetime mistake, it stopped counting the work of finished helpers at all,
  so it no longer names the program behind them.

What to know for the next try:

- **Passing the checks was not enough.** This version passes them all and is faster, so our own rule would have accepted
  it, and the tool would have become worse. Only tests it hadn't seen showed that.
- **What no check asks for can get lost.** Nothing told Qwen that naming the helpers was worth keeping. It hadn't been
  given this history, which would have said so.

## 2026-12-23: a first try at replacing the code, not accepted

Qwen 4 35B-A3B, an open model in a 4-bit version, wrote its own version on a laptop in 34 minutes. It had the purpose, the
limits and the checks, and couldn't see the code, the wrong versions or this history. Its version is
now `wrong/first-try-by-qwen4`.

- **It passed all nine checks**, and five extra tests it wasn't told about.
- **It does one thing better.** The kernel adds the work of finished helpers to the program that started them, and this
  version uses that. So it names the program behind helpers that are gone in a moment, where the current code can't.
- **The same idea makes it wrong.** When a helper finishes, all the work of its whole life is added at once. A program that
  never used more than one core was shown with 5.88.
- **It splits some programs up.** Processes started with different words get a line each, unless they run a script.
- **No check covered those last two.** They were found by reading its code.

It also showed what was wrong here:

- **The checks couldn't run inside an agent's sandbox.** One test program renamed itself in a way that a sandbox refuses,
  and a second sandbox can't start inside the first. `--no-limits` is for that.
- **Five wrong versions were built on the current code**, and one of them stopped being wrong when the code was swapped.
  They now have a fixed base of their own, `wrong/measure.py`.

## 2026-12-23: the first version

Code, checks and wrong versions written by Claude Opus 5.6.

- **`ps` answers a different question.** Its percentage is an average since the program started. The code reads how long
  each program has worked twice, a moment apart, and shows the difference.
- **Some work belongs to nobody.** A program that starts and stops between the two readings is never seen. The computer's
  own total still includes it, so the difference is shown as "gone too quickly to name".
- **One check was removed.** It tested that a stopped program is gone from the list, but no believable mistake could make
  it fail. It would have to come back if a version ever remembers something between runs.
- **One check was unfair.** When every core is busy, a program's share changes from moment to moment, and the check
  compared the tool with the average over a slightly different moment. It now accepts any amount the program really used
  over about a second of that time.

Ideas not tried yet: naming the programs that are gone too quickly (the try above shows a way, and its trap), and
answering in less than 1.5 seconds.
