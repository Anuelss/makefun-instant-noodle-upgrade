#!/usr/bin/env python3
"""Write the instant-noodle upgrade sentence for make.fun."""

from pathlib import Path


UPGRADE = (
    "Whisk a raw egg into the hot seasoning broth so it sets in silky "
    "ribbons, then crown the noodles with chili crisp, scallions, and "
    "a squeeze of lime."
)


def choose_destination() -> Path:
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        probe = preferred / ".write-check"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return preferred / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    assert 1 <= len(UPGRADE) <= 180, "entry must fit the 1-180 character gate"
    assert UPGRADE.strip(), "entry must not be only whitespace"
    destination = choose_destination()
    destination.write_text(UPGRADE, encoding="utf-8")
    written = destination.read_text(encoding="utf-8")
    assert written == UPGRADE, "read-back did not match the intended entry"
    print(destination)


if __name__ == "__main__":
    main()
