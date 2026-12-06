#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — entry: The Proofreader (evolution v2).

Writes the four-line game pitch to /output/entry.txt and prints it.
Deterministic: the pitch is a fixed string; no randomness, no time,
no network, no input files. Standard library only.
"""

import os

PITCH = """Name: The Proofreader
Hook: You proofread a reality that keeps misprinting itself, and yesterday gravity was spelled gravy for an entire afternoon.
Core loop: In the first thirty seconds a typo walks through your door, and you choose: strike it dead, or let it live and bend the world around it.
Why replay: Each run misprints a new world from a hundred typos, and every typo you spare becomes a permanent house rule, so no two style guides — and no two worlds — ever play the same."""

WORDS = len(PITCH.split())


def _validate_pitch() -> None:
    """Check the pitch against the competition limits (1-800 chars,
    at most 120 words, exactly four lines)."""
    assert 1 <= len(PITCH) <= 800, "pitch must be 1-800 characters"
    assert WORDS <= 120, "pitch must be at most 120 words"
    assert len(PITCH.splitlines()) == 4, "pitch must be exactly four lines"


def main() -> None:
    _validate_pitch()
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH)


if __name__ == "__main__":
    main()
