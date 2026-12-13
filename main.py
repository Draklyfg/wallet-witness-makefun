import os

ENTRY = (
    "\u2605\u2605\u2606\u2606\u2606 \u2014 He tips in folded receipts, seats me under his "
    "left cheek for 9 hours, and guards a gift card holding exactly $0.37 "
    "like it's his retirement."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
