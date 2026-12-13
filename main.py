"""Entry: one line to your boss you'd never send, 200 chars max.

The exact moment is the 6 p.m. Friday 'quick question'; the line
returns it unopened, with the meeting that could have been this message.
"""
import os

TEXT = (
    "Per my last email: your 6 p.m. Friday 'quick question' took my "
    "entire weekend, so I'm returning it unopened, along with the "
    "meeting that could have been this message."
)


def main():
    assert "\n" not in TEXT and len(TEXT) <= 200, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
