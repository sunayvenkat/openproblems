# Erdős #141: Eleven consecutive primes in arithmetic progression

**Problem.** For every k ≥ 3, are there k consecutive primes in arithmetic progression? The catalogue entry asks specifically for k = 11. The record is 10, and one example of length 11 would settle the entry. ([conjectures.io](https://conjectures.io/problems/erdos141-erdos-141))

## Status: OPEN / NUM (a completed targeted search found no example)

Eleven consecutive primes in progression with first term above 11 need common difference divisible by 2310, so 2310 is the minimum difference. This folder records two exact computations at d = 2310. Neither found an example.

1. **Greedy CRT sieve.** Residues for every p ≤ 193 cover 20,869 of the 23,090 intermediate offsets. All 2²⁴ translates were sieved by primes up to 10,000, leaving 40,220 survivors. Each survivor had a base-2 Miller–Rabin compositeness witness among its first five targets. This is a negative result on 16,777,216 starts from one residue class.
2. **A fully covered progression.** Each of the remaining 2,221 offsets gets its own prime above 23,100, giving a 10,142-digit modulus. Every intermediate value then has a certified divisor, and the eleven target forms are admissible. Any simultaneous prime value of these forms would give 11 consecutive primes in AP. Proving that one exists is a Dickson-type problem, so this reduces the entry but does not solve it.

The note also proves a combinatorial limit. An adversarial subset can keep at least 90% of any prescribed tuple without containing 11 equally spaced successive members. So a Maynard-type count of prime members cannot by itself force the configuration.

## Files

- [notes/cpap-eleven.md](notes/cpap-eleven.md): the method, counts and the combinatorial limit.
- `code/search_cpap11.mjs`: reproduces both computations with plain Node.js and exact integers (`node code/search_cpap11.mjs`).

Origin: the workspace round "Searching for an Erdős counterexample" (28 November 2026). It was uploaded on 11 December 2026.
