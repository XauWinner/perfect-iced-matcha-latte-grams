import os

LINES = (
    "Iced Matcha Latte",
    "4g ceremonial matcha, 60g water (80°C), 160g cold milk, 10g honey, 120g ice.",
    "1. Sift matcha into a bowl; whisk matcha, honey and 20g warm water to a dissolved paste, add the rest, then whisk M strokes ~20 seconds until foamy.",
    "2. Put ice in a tall glass, pour milk over it.",
    "3. Slowly pour matcha over the ice so it layers green above the milk; stir to drink.",
    "Tip: 80°C, never boiling — hotter water turns matcha bitter.",
)

MAX_CHARS = 500


def build_entry(lines=LINES):
    text = "\n".join(lines)
    if not text.strip():
        raise ValueError("entry text must not be empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} characters, over the {MAX_CHARS} gate")
    return text


def main():
    text = build_entry()
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
