"""Certify the reciprocal-mass and height bounds when one member is 3 times a prime."""

from fractions import Fraction
from itertools import compress
from math import isqrt

from check_witness import is_prime


def odd_prime_blocks(limit, width=1 << 21):
    """Yield odd primes other than 3 in segments of at most width odd numbers."""
    base = [p for p in range(3, isqrt(limit) + 1, 2) if is_prime(p)]
    for low in range(3, limit + 1, 2 * width):
        stop = min(low + 2 * width, limit + 1)
        size = (stop - low + 1) // 2
        sieve = bytearray(b"\x01") * size
        for p in base:
            if p * p >= stop:
                break
            first = max(p * p, ((low + p - 1) // p) * p)
            if first % 2 == 0:
                first += p
            index = (first - low) // 2
            if index < size:
                sieve[index::p] = bytes((size - index - 1) // p + 1)
        if low == 3:
            sieve[0] = 0
        yield low, sieve.count(1), compress(range(low, stop, 2), sieve)


def check_three():
    last = 2_358_926_351
    scale = 2**90
    count, lower, log_eighths = 1, scale // 2, 8
    for low, block_count, primes in odd_prime_blocks(last - 1):
        lower += sum(scale // p for p in primes)
        count += block_count
        # Each prime in the block contributes at least this many eighths of a binary digit.
        log_eighths += block_count * ((low**8).bit_length() - 1)
    assert is_prime(last) and count == 114_916_197
    gap = 3 * scale - (lower + count)
    assert gap == 474_980_906_502_419_281 and 2**57 * gap > 9 * scale
    assert lower + scale // last - 3 * scale == 49_808_703_181_457_377
    log_eighths += (last**8).bit_length() - 1
    # 10^3 < 2^10, so this proves the product exceeds 4 * 10^(10^9).
    assert 3 * log_eighths > 80 * 10**9 + 48
    print(f"At least {count + 1:,} partner primes; largest partner prime at least {last:,}.")
    print(f"Product lower bound: log2(e) >= {log_eighths}/8; q > 10^(10^9).")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the bounds.")
    for limit in (3, 10, 49, 50, 130):
        actual = [p for _, _, block in odd_prime_blocks(limit, width=7) for p in block]
        assert actual == [p for p in range(5, limit + 1, 2) if is_prime(p)]
    first = [p for p in range(2, 300) if is_prime(p)][:58]
    assert len(first) == 58 and sum(Fraction(1, p) for p in first) < 2
    for p in range(1, 32, 2):
        for v in range(1, 16, 2):
            derivative = ((2 * p - 1) * v - p * p) // 2
            jacobi = 1 if v % 8 in (1, 3) else -1
            count = 2 + v * (derivative - 1) + 2 * (1 - jacobi)
            predicted = (v - 1) // 2 + (1 if p % 4 == 1 else -1)
            assert (count - predicted) % 8 == 0
    check_three()
