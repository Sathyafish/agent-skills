"""Example Python script invoked by the sample-skill.

Replace with the actual logic the skill needs.
"""

import sys


def main(argv: list[str]) -> int:
    print("sample-skill: hello from example_script.py")
    print(f"args: {argv[1:]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
