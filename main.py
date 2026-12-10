# make.fun bounty entry: "Famous Last Words Before Prod Breaks".
# The bounty asks for a memorable line before a production mishap.
# This entire program delivers its joke in one line of text.
# Keep the entry small, direct, and easy to run from the command line.
# Entry title: "Deploying Now, Boarding in Ten".

"""Entry point for the make.fun "Famous Last Words Before Prod Breaks" bounty.

The program's complete joke is a single line, printed as-is for the entry.
Running this module invokes the same small check before displaying that line.
"""

from pathlib import Path

LINE = "It's one line of code and I already tested it in my head — deploying now, my flight boards in ten minutes."


def main() -> None:
    """Check the bounty's length limit and print its one-line entry."""
    # Guard the bounty's 140-character limit.
    assert len(LINE) <= 140
    # Save the entry for the judge when its output directory is available.
    output_dir = Path("/output")
    if output_dir.is_dir():
        (output_dir / "entry.txt").write_text(f"{LINE}\n")
    print(LINE)


if __name__ == "__main__":
    main()
