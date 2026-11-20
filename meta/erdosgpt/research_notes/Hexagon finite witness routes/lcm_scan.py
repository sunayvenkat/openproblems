"""Exact bounded scan for equal LCMs of disjoint equal-length integer intervals."""

import json
from math import lcm
from pathlib import Path
import time


HERE = Path(__file__).resolve().parent


class LcmQueue:
    def __init__(self):
        self.incoming = []
        self.outgoing = []

    def push(self, value):
        self.incoming.append((value, lcm(value, self.incoming[-1][1]) if self.incoming else value))

    def pop(self):
        if not self.outgoing:
            while self.incoming:
                value, _ = self.incoming.pop()
                self.outgoing.append((value, lcm(value, self.outgoing[-1][1]) if self.outgoing else value))
        self.outgoing.pop()

    def value(self):
        a = self.incoming[-1][1] if self.incoming else 1
        b = self.outgoing[-1][1] if self.outgoing else 1
        return lcm(a, b)


def run(limit=50000, maximum_length=64):
    for k in range(1, 9):
        queue = LcmQueue()
        for x in range(1, k + 1):
            queue.push(x)
        for start in range(1, 30):
            assert queue.value() == lcm(*range(start, start + k))
            queue.pop()
            queue.push(start + k)
    records = []
    witness = None
    started = time.monotonic()
    for k in range(1, maximum_length + 1):
        queue = LcmQueue()
        for value in range(1, k + 1):
            queue.push(value)
        first = {}
        duplicate_count = 0
        span = 0
        for start in range(1, limit + 1):
            value = queue.value()
            old = first.setdefault(value, start)
            if old != start:
                duplicate_count += 1
                span = max(span, start - old)
                if start - old >= k:
                    assert lcm(*range(old, old+k)) == lcm(*range(start, start+k))
                    witness = dict(k=k, first_start=old, second_start=start, LCM=str(value),
                                   first_n=old-1, second_m=start-1)
                    break
            queue.pop()
            queue.push(start + k)
        records.append(dict(k=k, starts_checked=start, distinct_values=len(first),
                            duplicate_windows=duplicate_count, largest_equal_value_start_gap=span))
        print(json.dumps(records[-1]), flush=True)
        if witness:
            break
    result = dict(start_limit=limit, maximum_length=maximum_length, records=records,
                  witness=witness, elapsed_seconds=time.monotonic() - started,
                  scope='Exact finite scan only. No witness does not prove the universal conjecture.')
    (HERE / 'lcm_scan_results.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'records'}), flush=True)


if __name__ == '__main__':
    run()
