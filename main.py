#!/usr/bin/env python3
"""Running-late one-liner entry writer.

Emits the excuse as UTF-8 text at entry.txt inside the chosen output
folder. The folder may be a mount point, so only its contents are emptied;
staging happens in that same folder and the file lands with mode 0644.
No third-party imports, no network.
"""

import os
import shutil
import sys
import tempfile

EXCUSE = (
    "I'm late because my house keys held a meeting in the sofa cushions, "
    "elected the TV remote chair, and only released the spare after I "
    "apologised to the cat."
)
GATE_LIMIT = 200


def check_gate(text):
    """Enforce the sealed gate: 1-200 characters, real content, one line."""
    if not 1 <= len(text) <= GATE_LIMIT:
        raise ValueError("entry must be 1 to 200 characters")
    if not text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be one non-blank line")


def encoded_excuse():
    check_gate(EXCUSE)
    return EXCUSE.encode("utf-8")


def empty_folder(folder):
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)


def write_entry(output, data):
    fd, staging = tempfile.mkstemp(dir=output, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        os.chmod(staging, 0o644)
        os.replace(staging, os.path.join(output, "entry.txt"))
    except BaseException:
        if os.path.exists(staging):
            os.unlink(staging)
        raise


def main(argv):
    output = argv[1] if len(argv) > 1 else "/output"
    os.makedirs(output, exist_ok=True)
    data = encoded_excuse()
    empty_folder(output)
    write_entry(output, data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
