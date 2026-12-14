"""Write the one-line excuse to /output/entry.txt.

The entry must pass the bounty gate: a single line, 1-280 UTF-8
characters, with no trailing newline.
"""

import os

ENTRY = "I kept telling myself I'd start after lunch. I've now had four lunches and still haven't started it."

# Fail loudly instead of silently writing an entry that breaks the gate.
encoded = ENTRY.encode("utf-8")
assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
tmp_path = "/output/.entry.txt.tmp"
with open(tmp_path, "wb") as f:
    f.write(encoded)
    f.flush()
    os.fsync(f.fileno())
os.replace(tmp_path, "/output/entry.txt")
os.chmod("/output/entry.txt", 0o644)

# Verify what landed on disk matches the entry byte-for-byte, so a
# partial or misdirected write fails loudly instead of passing silently.
with open("/output/entry.txt", "rb") as f:
    assert f.read() == encoded, "entry.txt on disk does not match ENTRY"
