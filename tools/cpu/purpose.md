# What is using my processor?

When the computer is slow or the fan gets loud, I want to know which programs are using the processor **right now**,
busiest first, in words I recognise.

## What a good answer looks like

- It is about this moment, not an average since each program started.
- Amounts are in cores: `1.0` means one processor core kept fully busy. Percentages are avoided, because some tools mean
  a share of one core by them, and others a share of the whole computer.
- A program that runs as several processes is one line, with everything it uses added up.
- A script goes by its own name: `python3 render.py`, not only `python3`.
- If some of the work can't be pinned on a program, because the program was gone too quickly, the tool says so.

## How it is used

The tool is one program, in any language, in `code/`.

- Run plainly, it prints a short list for a person.
- With `--json`, it prints one object, which the checks read:

  ```json
  {"cores": 8, "busy": 2.6, "unnamed": 0.1,
   "programs": [{"name": "python3 render.py", "cores": 2.0, "processes": 2}]}
  ```

  `cores` is how many the computer has, `busy` how many are in use, and `unnamed` the part of `busy` that belongs to no
  program in the list. `programs` is sorted, busiest first.

## Corrections

What people said after using it, each with the check that now covers it. None yet.
