#!/usr/bin/env python3
"""A fixed copy of the first version, for the wrong versions to spoil. They must stay wrong when the real code changes."""
import argparse, json, os, re, time

INTERPRETERS = re.compile(r"(python|perl|ruby|node|lua|bash|sh|dash|zsh|fish)[\d.]*$")

def read(path):
    try:
        with open(path, "rb") as f: return f.read().decode("utf-8", "replace")
    except OSError: return ""                                   # The program has stopped, or isn't ours to look at.

def busy_ticks():
    """How long all cores together have been at work: user, nice, system, irq and softirq."""
    n = [int(x) for x in read("/proc/stat").split("\n", 1)[0].split()[1:]]
    return n[0] + n[1] + n[2] + n[5] + n[6]

def processes():
    """{process: how long it has worked}. The start time is part of the key, because numbers get used again."""
    found = {}
    for pid in filter(str.isdigit, os.listdir("/proc")):
        fields = read(f"/proc/{pid}/stat").rpartition(")")[2].split()   # The name before the last ")" can hold anything.
        if fields: found[pid, fields[19]] = int(fields[11]) + int(fields[12])
    return found

def name(pid):
    """What a person would call it: the program, and for an interpreter also the script."""
    words = [w for w in read(f"/proc/{pid}/cmdline").split("\0") if w]
    if not words: return "[" + read(f"/proc/{pid}/comm").strip() + "]"  # A part of the kernel has no command line.
    program = os.path.basename(words[0].split(" -")[0]).lstrip("-") or words[0]
    if INTERPRETERS.match(program):
        for i, word in enumerate(words[1:], 1):
            if word in ("-m", "-c"): program += f" -m {words[i + 1]}" if word == "-m" and i + 1 < len(words) else " -c"; break
            if not word.startswith("-"): program += " " + os.path.basename(word); break
    return "".join(c if c.isprintable() else " " for c in program)[:60]

def measure(seconds):
    hz = os.sysconf("SC_CLK_TCK")
    before, busy, start = processes(), busy_ticks(), time.monotonic()
    time.sleep(seconds)
    after, busy, passed = processes(), busy_ticks() - busy, time.monotonic() - start
    programs = {}
    for key, ticks in after.items():
        worked = ticks - before.get(key, 0)                     # A program that wasn't there before did all of it just now.
        if worked > 0:
            entry = programs.setdefault(name(key[0]), [0, 0])
            entry[0] += worked; entry[1] += 1
    named = sum(ticks for ticks, _ in programs.values())
    cores = lambda ticks: round(ticks / hz / passed, 2)
    return {"cores": os.cpu_count(), "busy": cores(max(busy, named)), "unnamed": cores(max(busy - named, 0)),
            "programs": [{"name": n, "cores": cores(t), "processes": c}
                         for n, (t, c) in sorted(programs.items(), key=lambda p: -p[1][0])]}

def main():
    options = argparse.ArgumentParser(description="Shows which programs are using the processor right now.")
    options.add_argument("--json", action="store_true", help="print the numbers for another program")
    options.add_argument("--seconds", type=float, default=1.5, help="how long to watch (default: 1.5)")
    o = options.parse_args()
    r = measure(o.seconds)
    if o.json: return print(json.dumps(r))
    print(f"{r['busy']:.1f} of {r['cores']} cores are busy right now.\n")
    for p in [p for p in r["programs"] if p["cores"] >= 0.05][:10]:
        print(f"  {p['cores']:5.2f}  {p['name']}" + (f"  ({p['processes']} processes)" if p["processes"] > 1 else ""))
    if r["unnamed"] >= 0.05: print(f"  {r['unnamed']:5.2f}  programs that were gone too quickly to name")

if __name__ == "__main__": main()
