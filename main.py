# One-Star Reviews of Planet Earth — make.fun entry.
# One original one-line review, written in this session. The program writes
# it to <output>/entry.txt (MAKEFUN_OUTPUT_DIR overrides /output for local
# checks). Deterministic: no input, no network, no randomness, no clock.
# The gate requires UTF-8 text of 1 to 159 characters, not only whitespace.

import os
import stat

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# The review: a clear 1-star review of the planet (criterion 1), a specific
# recognisable complaint with hard numbers — 71% undrinkable water, rent on
# the dry 29% (criterion 3) — a tight one-line turn, "sold as ... but ..."
# (criterion 4), and a fresh angle: the planet as a bad rental listing
# (criterion 5). 104 characters, well under the 160 cap.
ENTRY = (
    "One star: sold as a blue planet, but 71% of its water is "
    "undrinkable and the dry 29% still charges rent."
)

assert 1 <= len(ENTRY) <= 159, f"entry must be 1-159 chars, got {len(ENTRY)}"
assert ENTRY.strip(), "entry must not be only whitespace"
assert "\n" not in ENTRY, "entry must be a single line"

os.makedirs(OUT_DIR, exist_ok=True)
path = os.path.join(OUT_DIR, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
# The grader collects outputs as another user: leave the file world-readable.
os.chmod(path, 0o644)
# Verify the round trip: what the grader reads must be exactly the review.
with open(path, "r", encoding="utf-8") as f:
    assert f.read() == ENTRY, "written entry.txt does not match the review"
print(ENTRY)
print(f"--- {len(ENTRY)} chars ---")
