"""Write the single reply that ends a group-chat argument to /output/entry.txt."""

import os

ENTRY = 'Ruling: you are both right. Argument over. Someone pick dinner in five minutes.'


def main(output_path="/output/entry.txt"):
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
