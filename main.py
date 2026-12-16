"""Write the cold email formula entry to /output/entry.txt."""

import os

ENTRY = """Fill each [bracket] once; the same words carry through every part.

SUBJECTS (pick one)
1. [Company]'s [trigger]
2. how [peer] fixed [pain]
3. [pain] at [Company]?
4. a 3-line idea for [Company]
5. [trigger] + [pain]

Hi [Name],

Saw [Company]'s [trigger: new launch / hiring push / post on ___] — teams at that point often hit [pain: the costly problem that follows]. We help teams like [peer] get [result: cut ___ by ___ / win ___ without ___], and [peer] saw [proof: number + timeframe, or delete this clause].

Worth a look? Reply "send" and I'll share the 3-line breakdown. No call, no deck.

[Your name] | [Your company]

FOLLOW-UP (3 days later, reply in the same thread)
Hi [Name], one nudge, then I'll stop. [Peer] started small, not with a rollout. If [pain] is not a priority, reply "close" and I'll drop it. If it is, reply "send" and the breakdown is yours.
[Your name]

For the next prospect, swap only [trigger] and [pain]; keep the rest."""


def main():
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local run without a writable /output: write beside this file.
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
