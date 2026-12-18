import os

ENTRY = (
    "1. Off the heat, don't stir: spoon top rice into a wide bowl, stopping "
    "2 cm above crust; leave all dark grains. "
    "2. Lay 1 slice white bread on top; cover (towel + lid) 10 minutes to "
    "absorb smoke. "
    "3. Discard bread, fork-fluff, serve; still smoky? Repeat 5 minutes, "
    "fresh slice."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
