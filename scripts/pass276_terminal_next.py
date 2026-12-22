#!/usr/bin/env python3
"""Terminal NEXT.txt writer — pass_next.py has no completed-state branch
(state.json next_chunk=2228 is outside 0..2227 and the script exits 1).
This is the one hand-authored NEXT.txt of the project; it records the
terminal state the generator cannot express. Re-run after any future
re-open of the read (e.g. a re-read pass) replaces this with the
generator's output again."""

block = """# scripts/pass_next.py output - generated, rerun after pass_measure --update; do not edit
# NOTE (terminal state, 2026-12-22): written by scripts/pass276_terminal_next.py because
# pass_next.py dies with "state.json next_chunk 2228 is outside 0..2227" once the corpus
# is fully consumed. There is no next pass.
== read complete ==
chunks  2228/2228 read (0000..2227); state.json next_chunk = 2228 = chunk count
text    0x140001000-0x142f2c360  (all 42,864,695 B of .text consumed)
pass    276 was the final pass: ranges/0x142ec9700-0x142f2c360.md
next    none - corpus ends here
"""

open('NEXT.txt', 'w').write(block)
print(block)
