"""Export aggregate RSVP counts from this machine, not names."""
import csv
from pathlib import Path
from rsvp_store import RsvpStore

root = Path(__file__).resolve().parent
counts = RsvpStore(root / "data" / "anonymous_rsvp.sqlite3").counts()
with (root / "rsvps.csv").open("w", newline="", encoding="utf-8-sig") as out:
    writer = csv.writer(out)
    writer.writerow(["Response", "Count"])
    writer.writerows([("Yes", counts["yes"]), ("No", counts["no"]), ("Total", counts["yes"] + counts["no"])])
print("Saved rsvps.csv on this computer.")
