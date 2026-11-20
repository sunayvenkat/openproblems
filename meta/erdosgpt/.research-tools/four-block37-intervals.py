"""Run independent intervals of exact ideal descent, with resumable results."""

import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

work = Path(".research-tools")
records = work / "four-block37-ideal-intervals"
records.mkdir(exist_ok=True)
start, end, cap, jobs = map(int, sys.argv[1:])
step = 1_000_000


def run(pair):
    lo, hi = pair
    output = records / f"{lo}-{hi}-{cap}.json"
    if output.exists():
        row = json.loads(output.read_text())
        assert row[:3] == [lo, hi, cap] and row[3] > 0
        return
    code = ('default(parisizemax,536870912);\n'
            'read(".research-tools/four-block37-ideal-descent.gp");\n'
            f'iferr(ideals37({lo},{hi},{cap}),E,print(E);quit(1));\n')
    process = subprocess.run(
        [str(work / "pari-gp-2.19.1.exe"), "-fq", "-s", "64000000"],
        input=code, text=True, capture_output=True,
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0), check=True,
    )
    row = json.loads(process.stdout.strip())
    assert row[:3] == [lo, hi, cap] and len(row) == 7 and row[3] > 0
    output.write_text(json.dumps(row) + "\n", encoding="ascii")
    print(f"Through interval {lo:,} to {hi:,}: {row[3]:,} ideals.", flush=True)


with ThreadPoolExecutor(max_workers=jobs) as executor:
    list(executor.map(run, [(max(lo, 2), min(lo+step-1, end))
                            for lo in range(start, end+1, step)]))
