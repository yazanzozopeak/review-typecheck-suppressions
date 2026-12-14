"""Find line-leading TypeScript suppression candidates in an ordinary Git patch."""
import re
import sys
from pathlib import Path

HUNK = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@")
DIRECTIVE = re.compile(r"^\s*(?://+|/\*+|\*)\s*@(ts-ignore|ts-nocheck|ts-expect-error)\b")

def scan(patch):
    path = ""
    remaining = 0
    for line in patch.splitlines():
        if line.startswith("diff --git "):
            path, remaining = "", 0
        elif line.startswith("@@@"):
            raise ValueError("Combined diff not supported; compare base and candidate directly.")
        elif not remaining and line.startswith("+++ "):
            path = line[4:].split("\t", 1)[0]
        elif (h := HUNK.match(line)):
            number, remaining = int(h[1]), int(h[2] or 1)
        elif remaining and line.startswith(("+", " ")):
            if line.startswith("+") and path.endswith((".ts", ".tsx", ".mts", ".cts", ".js", ".jsx", ".mjs", ".cjs")):
                hit = DIRECTIVE.match(line[1:])
                if hit:
                    yield path, number, hit[1]
            number += 1
            remaining -= 1

def main(argv):
    if len(argv) != 2:
        print("usage: python scan-patch.py UTF8_GIT_PATCH", file=sys.stderr)
        return 2
    try:
        raw = Path(argv[1]).read_text(encoding="utf-8-sig")
        if raw and not raw.startswith(("diff --git ", "--- ")):
            raise ValueError("Expected a plain Git diff, not compiler output or an arbitrary file.")
        if re.search(r'^' + r"\+\+\+ \"", raw, re.MULTILINE):
            raise ValueError("Quoted path not supported. Try git -c core.quotePath=false diff -U0.")
        results = list(scan(raw))
    except (OSError, UnicodeError, ValueError) as exc:
        print("input error: " + str(exc), file=sys.stderr)
        return 2
    for path, line, reason in results:
        print(f"{path}:{line}: review @{reason}")
    return int(bool(results))

if __name__ == "__main__":
    sys.exit(main(sys.argv))
