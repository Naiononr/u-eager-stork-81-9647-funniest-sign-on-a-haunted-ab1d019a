"""Write the funniest sign for the door of a haunted server room.

Competition: u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a
Writes one line (1-120 chars, no trailing newline) to entry.txt in the
output directory given by MAKEFUN_OUTPUT_DIR (default /output).
Stdlib only, deterministic.
"""

import os

# The sign, exactly as it will be taped to the haunted server room door.
SIGN_TEXT = "DO NOT REBOOT THE GHOST. He died mid-update and he still has tickets open."

# Gate: /output/entry.txt must be UTF-8 text of 1-120 characters, not
# only whitespace, on a single line.
assert 1 <= len(SIGN_TEXT) <= 120, "sign must be 1-120 characters"
assert SIGN_TEXT.strip(), "sign must not be only whitespace"
assert "\n" not in SIGN_TEXT and "\r" not in SIGN_TEXT, "sign must be one line"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(SIGN_TEXT)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
