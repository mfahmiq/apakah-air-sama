#!/usr/bin/env python3
"""Write the champion one-liner to /output/entry.txt.

Entry for make.fun competition
u-coral-stork-91-apakah-semua-air-sama-09b3382a ("Apakah semua air sama?").

The line is the winner of an internal pairwise tournament over 16
candidate one-liners (see TOURNAMENT.md). It is embedded here so the
program is fully self-contained: it reads nothing from the network,
the repository, or the environment.

Champion: candidate C6, 104 characters — the sacred-vs-sewer contrast
(zamzam drunk with prayer, got drunk with bravery) won the final
against C1 on wit, sharpness, and originality.
"""

import os

ENTRY = "Tidak, buktinya air zamzam diminum dengan doa, air got diminum dengan keberanian, padahal sama-sama air."


def main() -> None:
    # The gate requires 1-140 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
