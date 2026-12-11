# Erdős143 common translate extension

This is an independent Lean development of the added common-coset and
rational-power theorem. It does not reuse Apicella's unlicensed Lean source.
The main existence proposition has been stated; its proof is in progress.
No closed extension theorem or verified catalog refutation is claimed yet.

The live counterexample task is
`fc-v2-parts-ii-5a760eeda330ce6e8fab27e0-counterexample` at tasks commit
`ab3ecc93d19428ced0f14cdc467a6a075e3dd852`.
Its environment pins Lean4.35.0-rc2, commit
`11acb17ec6b07a8f9e9173e6845197929540936b`, and mathlib
`065356127b1dc0016f66b7283ce0ce2c4055aa55`.

Local dependencies are the pinned snapshots under `../.research-tools/`.
The Formal Conjectures snapshot is base commit
`7d1a8c9912747679d0093f6d1216420c33ee5ffa` with the published patch whose
SHA256 is `e6ca8e4278bb9332c04af38d23306fc70b208b652176621710f15682f0770e9b`.
The official compiler archive hash was verified before execution.

Successful verification requires a closed proof of the complete extension,
the exact site's negated target as a corollary, and an axiom/dependency audit
allowing only `propext`, `Quot.sound`, and `Classical.choice`.
The admitted original conjecture, `sorryAx`, and any new assumptions of the
preparation or extension lemmas must not occur in those dependency graphs.
