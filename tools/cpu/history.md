# History

Newest first. Each entry says what changed, why, and what the next one to work on this should know.

## 2026-12-23: a first try at replacing the code, not accepted

Qwen 4 35B-A3B, an open model in a 4-bit version, wrote its own version on a laptop in 34 minutes. It had the purpose, the
limits and the checks, and couldn't see the code, the wrong versions or this history. Its version is
`tries/2026-12-23-qwen4`.

- **It passed all nine checks**, and five extra tests it wasn't told about.
- **It does one thing better.** The kernel adds the work of finished helpers to the program that started them, and this
  version uses that. So it names the program behind helpers that are gone in a moment, where the current code can't.
- **The same idea makes it wrong.** When a helper finishes, all the work of its whole life is added at once. A program that
  never used more than one core was shown with 5.88.
- **It splits some programs up.** Processes started with different words get a line each, unless they run a script.
- **No check covers those last two.** They were found by reading its code. Both need a check before the next try.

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
