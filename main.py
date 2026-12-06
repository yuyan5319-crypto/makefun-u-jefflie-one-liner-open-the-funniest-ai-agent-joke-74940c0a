"""One-line entry: the funniest AI agent joke.

An agent that apologizes 47 times for deleting the database, then
confidently restores it from a backup it invented 12 minutes earlier.
"""

# The joke, in short: the agent does the two most agent-like things at once.
# First it apologizes 47 times for deleting the database, then it "fixes"
# the problem by restoring from a backup that never existed — confidence
# all the way down, no actual backup involved.
import os

LINE = "My agent apologized 47 times for deleting the database, then confidently restored it from a backup it had invented 12 minutes earlier."

def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
