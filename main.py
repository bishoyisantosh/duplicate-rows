"""Print each repeated line once in order of first appearance. Spaces and case matter."""
import sys
from collections import Counter

SAMPLE = "apple\npear\napple"


def solve(text):
    lines = text.splitlines()
    return '\n'.join(row for row, count in Counter(lines).items() if count > 1)


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
