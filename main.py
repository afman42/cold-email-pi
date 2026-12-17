"""make.fun entry: reusable cold email formula (any sales team, any product).

Writes the copy-paste-ready formula to entry.txt in MAKEFUN_OUTPUT_DIR
(or /output when the env var is not set). Standard library only,
deterministic, no network, no input files.
"""

import os

ENTRY_TEXT = """SUBJECT (pick one):
1. {{firstName}}, quick idea for {{company}}'s {{painPoint}}
2. {{company}} + {{result}} in {{timeframe}}?
3. Saw {{trigger}} — worth a look?

Hi {{firstName}},

Saw {{company}} {{specificTrigger: hiring / launched X / expanded to Y}} — congrats. Teams at that stage usually tell us {{painPoint}} starts eating {{cost: hours / budget / deals}}.

We help {{similarCompanies}} {{outcome}} without {{usualTradeoff}} — e.g. {{proof: name + result}}.

Open to a 15-min look at how it'd work for {{company}}? If it's not relevant, I'll close the loop.

— {{yourName}}, {{title}}

P.S. Not the right person? A pointer to whoever owns {{area}} means a lot.

FOLLOW-UP (3 days later):
Subject: Re: {{originalSubject}}
Hi {{firstName}} — floating this up. Worth a quick yes/no? If timing's off, tell me when to check back and I'll disappear till then. — {{yourName}}

BUMP (day 7): {{firstName}}, should I close your file, or is {{painPoint}} still on your plate this quarter?"""


REQUIRED_FRAGMENTS = (
    "SUBJECT (pick one):",
    "{{firstName}}",
    "15-min",
    "FOLLOW-UP (3 days later):",
    "BUMP (day 7):",
)


def validate(text):
    """Check length limits and required formula sections; raise ValueError otherwise."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry length out of range: {len(text)}")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    missing = [frag for frag in REQUIRED_FRAGMENTS if frag not in text]
    if missing:
        raise ValueError(f"entry missing required fragments: {missing}")


def main():
    validate(ENTRY_TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
