from pathlib import Path

DEDUPE_PART = "\n".join(
    (
        "// JSON Cleanup Sprint: first record per id wins, numeric id sort.",
        "// O(n) dedupe with a Set, then O(n log n) sort; fields untouched.",
        "const fs = require('fs');",
        "const rows = JSON.parse(fs.readFileSync(0, 'utf8'));",
        "const seen = new Set();",
        "const out = [];",
        "for (const row of rows) {",
        "  if (!seen.has(row.id)) { seen.add(row.id); out.push(row); }",
        "}",
    )
)

SORT_AND_OUTPUT_PART = "\n".join(
    (
        "// Comparator, not subtraction: exact for safe integers, negatives included.",
        "out.sort((a, b) => (a.id > b.id) - (a.id < b.id));",
        "process.stdout.write(JSON.stringify(out));",
    )
)

ENTRY = "\n".join((DEDUPE_PART, SORT_AND_OUTPUT_PART))


def main() -> None:
    out_path = Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
