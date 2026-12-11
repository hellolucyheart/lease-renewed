"""Write the dog's one-line Yelp review of its owner to /output/entry.txt."""

import os

REVIEW = (
    "★★★★☆ My landlord apologizes to the coffee table he bumps, "
    "then steps on my paw and tells ME to watch it. "
    "But he dumps the warm laundry right where I nap. Lease renewed."
)


def main() -> None:
    # Gate: one UTF-8 line of 1..199 characters, rating first.
    assert 1 <= len(REVIEW) <= 199
    assert "\n" not in REVIEW and REVIEW == REVIEW.strip()
    assert REVIEW.startswith("★★★★☆ ")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
