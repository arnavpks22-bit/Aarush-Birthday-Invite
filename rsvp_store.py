"""Anonymous RSVP counts, stored exclusively on the Streamlit server."""
from __future__ import annotations

import hashlib
import sqlite3
import uuid
from contextlib import closing
from dataclasses import dataclass
from pathlib import Path


def validate_submission(event: dict) -> dict:
    attendance = event.get("attendance")
    if attendance not in ("yes", "no"):
        raise ValueError("Please choose Yes or No.")
    try:
        browser_id = str(uuid.UUID(str(event.get("guest_id", ""))))
    except (ValueError, TypeError, AttributeError):
        raise ValueError("Please reload the invitation and try again.")
    return {
        "voter": hashlib.sha256(browser_id.encode("utf-8")).hexdigest(),
        "attendance": attendance,
    }


@dataclass(frozen=True)
class RsvpStore:
    sqlite_path: Path

    def _connect(self):
        self.sqlite_path.parent.mkdir(parents=True, exist_ok=True)
        return sqlite3.connect(self.sqlite_path, timeout=15)

    @staticmethod
    def _ensure_table(db):
        db.execute("""CREATE TABLE IF NOT EXISTS anonymous_votes (
            voter TEXT PRIMARY KEY NOT NULL,
            attendance TEXT NOT NULL CHECK(attendance IN ('yes', 'no'))
        )""")

    def save(self, data: dict) -> None:
        with closing(self._connect()) as db, db:
            db.execute("BEGIN IMMEDIATE")
            self._ensure_table(db)
            db.execute("""INSERT INTO anonymous_votes(voter,attendance) VALUES(?,?)
                ON CONFLICT(voter) DO UPDATE SET attendance=excluded.attendance""",
                (data["voter"], data["attendance"]))

    def counts(self) -> dict[str, int]:
        with closing(self._connect()) as db, db:
            self._ensure_table(db)
            counts = {"yes": 0, "no": 0}
            counts.update(dict(db.execute(
                "SELECT attendance,COUNT(*) FROM anonymous_votes GROUP BY attendance"
            )))
        return counts
