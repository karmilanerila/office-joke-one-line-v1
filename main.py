"""One office joke, one sentence, written to /output/entry.txt.

The joke: a calendar that auto-declines a holiday request, then
invites its owner to a 7am Saturday meeting about burnout prevention.
The office is the joke's own world (a calendar invite), the turn lands
in the last few words, and the mechanism is the calendar working
exactly as designed -- against its owner.
"""

import os
import stat

JOKE = (
    "Our calendar auto-declined my holiday request and then invited me "
    "to a meeting called 'Burnout Prevention' at 7am on a Saturday."
)


def output_path():
    """Resolve the entry path, honouring MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def validate(text):
    """Zero-defect pre-check against the sealed gate.

    The gate accepts UTF-8 text of 1 to 200 characters, not only
    whitespace. Refuse loudly instead of writing an invalid entry.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 200:
        raise ValueError("entry is {} chars, over the 200 cap".format(len(text)))
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    joke = validate(JOKE)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = joke.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print("wrote {} ({} chars)".format(path, len(joke)))


if __name__ == "__main__":
    main()
