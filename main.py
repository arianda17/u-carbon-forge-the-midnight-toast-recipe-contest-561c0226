#!/usr/bin/env python3
"""Write one toast recipe to /output/entry.txt and print it to stdout."""
import os

RECIPE = """Midnight Honey-Chilli Peanut Crunch
1 slice thick-cut sourdough
2 tbsp crunchy peanut butter
1 tsp honey
pinch chilli flakes
pinch flaky sea salt

1. Toast the sourdough until golden and crisp.
2. Spread peanut butter edge to edge while hot so it melts into the crumb.
3. Drizzle honey in slow ribbons.
4. Scatter chilli flakes, then finish with flaky sea salt.
Sweet heat first, then nutty crunch, then salt that wakes every bite.
"""

OUT = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
