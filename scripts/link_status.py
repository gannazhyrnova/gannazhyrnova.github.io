"""Only LinkedIn 999 is inconclusive. Fail closed for other Lychee failures."""
import os
import re
from pathlib import Path

status = os.environ["CHECK_STATUS"]
if status == "0":
    raise SystemExit(0)
report = Path("link-report.md").read_text(encoding="utf-8")


def count(label):
    match = re.search(rf"{label}\s*\|\s*(\d+)\s*\|", report)
    if not match:
        raise SystemExit("Unexpected Lychee report. Review the job summary.")
    return int(match[1])


blocked = re.findall(r"\[999\] <(https://www\.linkedin\.com/[^>\s]+)>", report)
for link in blocked:
    print(f"::warning::LinkedIn refused the automated check (999). Verify manually: {link}")
if (status != "2" or not blocked or count("Errors") != len(blocked)
        or count("Successful") + len(blocked) != count("Total")):
    raise SystemExit("Link check failed. See the Lychee summary and source inventory.")
