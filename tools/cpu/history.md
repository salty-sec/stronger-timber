# History

Newest first. Each entry says what changed, why, and what the next one to work on this should know.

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

Ideas not tried yet: naming the programs that are gone too quickly, and answering in less than 1.5 seconds.
