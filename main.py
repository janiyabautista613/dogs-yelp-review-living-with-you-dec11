"""Write the dog's one-line Yelp review to entry.txt."""

import os
from pathlib import Path

# Revised: simpler dog voice ("says sorry"), a pinned-down 2 a.m.
# habit, a sharper rug joke, and the laundry basket that smells most
# like him as the reason this reviewer keeps coming back.
REVIEW = (
    "★★★★☆ He says sorry to the Roomba when he bumps it, then steps "
    "over me at 2 a.m. like a rug that owes him rent. Still, his "
    "laundry basket smells most like him, so I sleep there."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
