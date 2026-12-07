"""Write the one-line entry for the 47-tabs typo bounty."""

from pathlib import Path


# The joke is built from an audited tab budget: every tab is accounted for,
# and the counts deliberately add up to the 47 tabs in the brief.
TAB_BUDGET = (
    (12, "dictionaries"),
    (9, "grammar forums"),
    (25, "searches for whether 'teh' is legal in Delaware"),
    (1, "tab to build courage for one backspace"),
)

EXPECTED_TABS = 47
MAX_ENTRY_CHARS = 200


def build_entry() -> str:
    """Assemble the entry from its tab-budget fragments."""
    total_tabs = sum(count for count, _label in TAB_BUDGET)
    if total_tabs != EXPECTED_TABS:
        raise ValueError(f"tab budget totals {total_tabs}, expected {EXPECTED_TABS}")

    investigations = [f"{count} {label}" for count, label in TAB_BUDGET]
    listed = ", ".join(investigations[:-1]) + f", and {investigations[-1]}"
    entry = f"{total_tabs} tabs for one typo: {listed}."

    if not 1 <= len(entry) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry is {len(entry)} characters, outside the gate")
    if "\n" in entry:
        raise ValueError("entry must stay on one line")
    return entry


def write_entry(entry: str) -> Path:
    """Write the entry to the grader output, with a local fallback."""
    output_dir = Path("/output")
    try:
        if not output_dir.exists():
            output_dir.mkdir(parents=True)
        target = output_dir / "entry.txt"
        target.write_text(entry + "\n", encoding="utf-8")
        return target
    except OSError:
        # Local runs may not be able to create or write /output. The grader
        # provides it, so this fallback only affects local verification.
        fallback = Path(__file__).with_name("entry.txt")
        fallback.write_text(entry + "\n", encoding="utf-8")
        return fallback


def main() -> None:
    write_entry(build_entry())


if __name__ == "__main__":
    main()
