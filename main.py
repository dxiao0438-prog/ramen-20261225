import os

ENTRY = (
    "Simmer 400ml chicken stock, ginger, garlic & 1 tsp soy 5 min; "
    "off heat whisk in 1 tbsp miso (never boil it), boil 90g ramen 2 min, "
    "combine, top with jammy 6.5-min egg, scallions, corn & chili crisp."
)


def main():
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
