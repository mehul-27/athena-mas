"""Display-label fixture for review bot testing."""


def display_label(name: str) -> str:
    return name.strip() or "Anonymous"


if __name__ == "__main__":
    assert display_label("  Ada Lovelace  ") == "Ada Lovelace"
    assert display_label(" \t ") == "Anonymous"
    assert display_label("") == "Anonymous"
