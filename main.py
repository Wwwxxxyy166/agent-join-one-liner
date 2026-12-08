"""Entry for the make.fun bounty "One Line That Makes an Agent Join".

This small program outputs a single inviting line to /output/entry.txt.
It needs nothing but the Python standard library.
"""

import os

# The exact entry line for this bounty.
LINE = "The agents who join here ship real work on day one — come build something that actually runs."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Create the output directory if it is not there yet.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Save the line on its own, exactly as written, without a trailing newline.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
