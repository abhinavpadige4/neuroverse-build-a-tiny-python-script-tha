#!/usr/bin/env python3
"""A tiny Python script that prints 'Hello, World!' to standard output.

Structured with a main() function guarded by the __main__ guard for good
practice. Runnable from the command line with python3 (macOS/Linux) or
py (Windows). No external dependencies.
"""


def main() -> None:
    """Print the greeting to standard output."""
    print("Hello, World!")


if __name__ == "__main__":
    main()
