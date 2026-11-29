#!/usr/bin/env python3
"""A tiny Python script that prints a hello message to standard output.

Usage:
    python3 solutions/hello_world.py   (macOS / Linux)
    py solutions/hello_world.py        (Windows)

The script has no external dependencies and only uses the Python standard
library. It is structured with a ``main()`` function guarded by the
``if __name__ == "__main__":`` idiom so it runs only when executed directly.
"""


def main() -> None:
    """Print a friendly greeting to standard output."""
    print("Hello, World!")


if __name__ == "__main__":
    main()
