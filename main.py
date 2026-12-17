"""Write the mock-official ruling that ends a group-chat argument by declaring both sides right in different fonts to /output/entry.txt."""

import os

ENTRY = "Official ruling: you're both right, in different fonts. Argument adjourned—first person to pick dinner in five minutes wins the chat."


def main(output_path="/output/entry.txt"):
    assert ENTRY.strip(), "entry must not be empty"
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
