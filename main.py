import os

ENTRY = (
    "4 g ceremonial matcha, 50 g water at 75°C, 160 g cold whole milk, "
    "12 g honey, 90 g ice. Sift the matcha, whisk with 15 g of the water "
    "to a smooth paste, add remaining 35 g, whisk in W strokes 20 seconds "
    "to fine foam. Stir honey into milk, add ice, pour matcha slowly over "
    "a spoon so it layers. Tip: weigh the ice, 90 g chills without "
    "drowning the 1:12.5 ratio as it melts."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
