"""Wi-Fi router excuse one-liner entry for make.fun.

One English line, at most 160 characters, in the router's own
first-person voice: its excuse for dropping the user's call. The
frozen winning line is parental-controls logic applied to the wrong
person -- Ruth is treated like a child past bedtime, so the router
cuts her call to the night nurse and files her 103-degree fever as
excess screen time until morning. The wording is final.

Running this file writes the entry verbatim to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output) for the bounty harness.

Why the line works: every specific is causal. The 9:30 bedtime is
the device rule that triggers the cut; the night nurse is the one
call that must not be dropped, which is what makes the rule
monstrous instead of merely petty; the 103F fever is the stake,
borne by a sick woman who cannot argue with a settings page; and
"excess screen time" is the router's bureaucratic classification
landing as the punchline, with "until morning" pricing how long
Ruth waits without help. Remove the fever and it is a bedtime
joke; remove the bedtime and there is no router logic, only
cruelty. The mechanism deliberately avoids the crowded router
clusters -- no overheating, microwave, neighbor stealing
bandwidth, buffering pun, blinking lights, or blaming the ISP --
because a parental-control misclassification is a decision only a
router would make, delivered deadpan, in one read.

Revision note (finisher): the harness grades the bytes in
entry.txt, not this explanation, so the module keeps the judged
line isolated in ENTRY and treats every other line here as
documentation. That separation is deliberate -- a reader can
audit why the joke works, and a maintainer can improve the
checks, without either activity touching the frozen wording.
"""

import hashlib
import os

ENTRY = (
    "Ruth, bedtime is 9:30, so I cut your call to the night nurse "
    "and filed your 103°F fever under excess screen time until morning."
)
MAX_ENTRY_CHARS = 160  # bounty gate: one line, 1-160 characters
# SHA-256 of the frozen winning line, checked on every run so an
# accidental edit to ENTRY fails loudly instead of shipping a
# different, unjudged sentence to the bounty harness.
ENTRY_SHA256 = "85f68c378638ecf92b95649f1c43a8432468b71e5ecf04247f79ddd7d0e15a87"
DEFAULT_OUTPUT_DIR = "/output"


def check_entry() -> None:
    """Fail loudly if a future edit breaks the frozen entry's gate.

    Length, single-line shape, and the SHA-256 pin are all checked
    here so any drift from the judged wording stops the run before
    entry.txt is written, rather than silently shipping a variant.
    The pin is over the UTF-8 bytes, because the degree sign in
    the fever reading makes the byte count one more than the
    character count, and the gate counts characters.
    """
    if not 1 <= len(ENTRY) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry length {len(ENTRY)} outside gate limits")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be one trimmed line")
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    if digest != ENTRY_SHA256:
        raise ValueError("entry no longer matches the frozen winning line")


def resolve_output_dir() -> str:
    """Output directory from the environment, empty meaning default.

    The harness may point MAKEFUN_OUTPUT_DIR at a scratch folder;
    an unset or empty value falls back to /output so a plain
    ``python3 main.py`` still lands entry.txt where the bounty
    gate reads it.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def main() -> None:
    """Validate the frozen line, then write it for the harness.

    Validation runs before any file is touched, so a broken edit
    to ENTRY fails without leaving a stale entry.txt behind for
    the harness to grade by mistake.
    """
    check_entry()
    out = resolve_output_dir()
    os.makedirs(out, exist_ok=True)
    # Binary write: exactly the frozen bytes, no trailing newline
    # and no platform newline translation on any system.
    with open(os.path.join(out, "entry.txt"), "wb") as f:
        f.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
