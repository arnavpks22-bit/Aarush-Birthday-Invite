"""Anonymous vote validation, update and shared counts."""
import sqlite3
import tempfile
import unittest
import uuid
from pathlib import Path
from rsvp_store import RsvpStore, validate_submission

class CountsTests(unittest.TestCase):
    def test_only_votes_no_names(self):
        voter=str(uuid.uuid4())
        event=validate_submission({"guest_id":voter,"attendance":"yes","name":"Should not be retained"})
        self.assertEqual(set(event),{"voter","attendance"})
        self.assertNotEqual(event["voter"],voter)
    def test_counts_shared_and_change_no_duplicates(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/"data"/"anonymous.sqlite3"
            store=RsvpStore(path)
            self.assertEqual(store.counts(),{"yes":0,"no":0})
            a,b=str(uuid.uuid4()),str(uuid.uuid4())
            for guest,answer in [(a,"yes"),(b,"no"),(a,"yes"),(a,"no")]:
                store.save(validate_submission({"guest_id":guest,"attendance":answer}))
            self.assertEqual(RsvpStore(path).counts(),{"yes":0,"no":2})
            store.save(validate_submission({"guest_id":a,"attendance":"yes"}))
            self.assertEqual(RsvpStore(path).counts(),{"yes":1,"no":1})
            with sqlite3.connect(path) as db:
                columns={row[1] for row in db.execute("PRAGMA table_info(anonymous_votes)")}
            self.assertEqual(columns,{"voter","attendance"})
    def test_invalid(self):
        for event in [{"guest_id":"invalid","attendance":"yes"},{"guest_id":str(uuid.uuid4()),"attendance":"maybe"}]:
            with self.assertRaises(ValueError):
                validate_submission(event)

if __name__=="__main__":unittest.main()
