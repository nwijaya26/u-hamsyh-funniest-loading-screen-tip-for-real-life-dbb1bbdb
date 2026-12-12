"""Write one loading screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: Take only two gummy vitamins; six at midnight, seven nights "
    "a week, is dinner—dessert with a dosage label your dentist can read."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TIP + "\n")
    print(TIP)


if __name__ == "__main__":
    main()
