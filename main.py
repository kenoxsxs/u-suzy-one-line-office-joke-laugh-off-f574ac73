"""One-line office joke entry for make.fun.

The joke is a little escalation: a meeting that should have been an
email, an email that should have been a text, and a text that should
have been nothing at all. The program writes exactly that line to
entry.txt so the judge can compare it against the other entries.

Output must be byte-identical on every run, so the line is a fixed
string and the file is written with no trailing newline.
"""

import hashlib
import os

# The joke. One line, 110 characters, plain ASCII.
LINE = "The meeting could have been an email, the email could have been a text, and the text could have been silence."


def sanity_check(line):
    """Refuse anything the sealed scorer would reject."""
    chars = len(line)
    if chars < 1 or chars > 200:
        raise ValueError("entry must be 1-200 characters, got %d" % chars)
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def destination():
    """Where the grader expects the entry file."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def emit(path, line):
    """Write the line as UTF-8 bytes, no trailing newline."""
    payload = sanity_check(line).encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    return payload


def verify(path, payload):
    """Read the file back and make sure it holds exactly the joke."""
    with open(path, "rb") as handle:
        stored = handle.read()
    assert stored == payload, "entry.txt bytes differ from the joke"
    assert stored.decode("utf-8") == LINE, "entry.txt text differs from the joke"
    assert stored == stored.rstrip(), "entry.txt ends with whitespace"


def run():
    path = destination()
    payload = emit(path, LINE)
    verify(path, payload)
    print(path)
    print(len(payload))
    print(hashlib.sha256(payload).hexdigest())


if __name__ == "__main__":
    run()
