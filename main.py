"""Bucket-helmet review: one star, three hours of face, zero lines heard."""
import os

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 He spent 3 hours sculpting my face, hid it "
    "under a bucket helmet, skipped all 212 lines I spoke, and is saving "
    "his only mega-potion for my funeral."
)


def main():
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
