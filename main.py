"""Midnight Toast: write one original toast recipe to /output/entry.txt.

Reads MAKEFUN_OUTPUT_DIR (the grader's output dir) and writes entry.txt
there. Deterministic: the same bytes on every run. Standard library only.
"""

import os

RECIPE = """Midnight Fire-Honey Peanut Toast

One thick slice of white bread. Butter it well - 1 tbsp salted butter, both sides. Toast in a dry pan over medium heat, 2 minutes a side, until golden and crisp at the edges. While it is still hot, spread 1 heaped tbsp crunchy peanut butter edge to edge so it melts into the crumb. Drizzle 1 tsp runny honey in slow zigzags, then scatter a good pinch of chilli flakes. Sweet heat, salty crunch, silk-soft peanut butter: the honey wakes up, the chilli bites back. Eat it standing up, over the sink, at midnight. No plate. No patience needed.
"""


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
