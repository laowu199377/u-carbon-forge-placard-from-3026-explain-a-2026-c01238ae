# Placard from 3026: Explain a 2026 Household Object to Future Archaeologists
# Writes the museum wall card to $MAKEFUN_OUTPUT_DIR/entry.txt.
# The card must be a single sentence, 1-280 characters, no newlines.
import os
import sys

LINE = (
    "Toaster, 2026: a countertop box with two slots that browned bread by means "
    "of exposed wires and ejected it with a spring-loaded catapult, and was "
    "emptied by shaking it upside down over a sink, as the crumbs it produced "
    "were considered part of its function."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
if not out_dir:
    print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
    sys.exit(1)

if len(LINE) < 1 or len(LINE) > 280:
    print(f"Line is {len(LINE)} characters, must be 1-280", file=sys.stderr)
    sys.exit(1)
if "\n" in LINE or "\r" in LINE:
    print("Line must be a single line", file=sys.stderr)
    sys.exit(1)
# The gate rejects whitespace-only text, and edge whitespace would be
# sloppy in a one-line entry, so refuse it rather than trimming silently.
if LINE != LINE.strip():
    print("Line must not start or end with whitespace", file=sys.stderr)
    sys.exit(1)

os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(f"Wrote {len(LINE)} characters to entry.txt")
