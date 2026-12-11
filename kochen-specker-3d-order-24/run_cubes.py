"""Cube-and-conquer driver: python run_cubes.py <n> <k> [workers]

Splits order n on the first k columns with `ks n cubes k`, solves every cube
with `ks n cube <bits>` in parallel, and writes out/cand<n>.txt plus a
per-cube log out/cubes<n>.log (cube, candidates, seconds).
"""
import subprocess, sys, time, os, re
from concurrent.futures import ThreadPoolExecutor, as_completed

n, k = sys.argv[1], sys.argv[2]
workers = int(sys.argv[3]) if len(sys.argv) > 3 else 14
here = os.path.dirname(os.path.abspath(__file__))
ks = os.path.join(here, "ks.exe")
os.makedirs(os.path.join(here, "out"), exist_ok=True)

t0 = time.time()
r = subprocess.run([ks, n, "cubes", k], capture_output=True, text=True, check=True)
cubes = r.stdout.split()
t_cube = time.time() - t0
print(f"{len(cubes)} cubes in {t_cube:.1f}s", flush=True)


def solve(c):
    p = subprocess.run([ks, n, "cube", c], capture_output=True, text=True, check=True)
    sec = float(re.search(r"time=([\d.]+)s", p.stderr).group(1))
    return c, p.stdout.split(), sec


cands, cpu = [], t_cube
logpath = os.path.join(here, "out", f"cubes{n}.log")
# resume: a finished cube is a complete log line "cube count seconds cand..."
done = set()
if os.path.exists(logpath):
    for line in open(logpath):
        f = line.split()
        if line.endswith("\n") and len(f) >= 3 and len(f) == 3 + int(f[1]):
            done.add(f[0]); cands += f[3:]; cpu += float(f[2])
todo = [c for c in cubes if c not in done]
print(f"resuming: {len(done)} cubes done, {len(todo)} left", flush=True)
with ThreadPoolExecutor(workers) as ex, open(logpath, "a") as log:
    if os.path.getsize(logpath) and not open(logpath).read().endswith("\n"):
        log.write("\n")  # terminate a line cut off by a kill
    for i, fut in enumerate(as_completed([ex.submit(solve, c) for c in todo])):
        c, sols, sec = fut.result()
        cands += sols
        cpu += sec
        log.write(" ".join([c, str(len(sols)), str(sec)] + sols) + "\n")
        log.flush()
        if (i + 1) % max(1, len(cubes) // 20) == 0:
            print(f"{i + 1}/{len(todo)} cubes, {len(cands)} candidates, cpu {cpu:.0f}s", flush=True)

assert len(set(cands)) == len(cands), "duplicate candidates across cubes"
with open(os.path.join(here, "out", f"cand{n}.txt"), "w") as f:
    f.write("".join(s + "\n" for s in cands))
print(f"n={n} candidates={len(cands)} cubes={len(cubes)} cpu={cpu:.1f}s wall={time.time() - t0:.1f}s")
