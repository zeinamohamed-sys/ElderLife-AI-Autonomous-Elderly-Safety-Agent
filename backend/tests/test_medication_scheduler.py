import unittest
from datetime import date, datetime
from app.services.medication_scheduler import parse_hhmm, due_occurrences, occurrence_status

class MedicationSchedulerTests(unittest.TestCase):
    def setUp(self):
        self.rows=[{"id":2,"time":"08:30","weekdays":[]},{"id":1,"time":"07:00","weekdays":[1,3,5]}, {"id":3,"time":"09:00","weekdays":[],"start_date":"2026-11-25","end_date":"2026-11-30"}]
    def test_sorting_and_weekdays(self):
        result=due_occurrences(self.rows,date(2026,11,24))
        self.assertEqual([x["schedule_id"] for x in result],[2])
        result=due_occurrences(self.rows,date(2026,11,25))
        self.assertEqual([x["schedule_id"] for x in result],[1,2,3])
    def test_date_bounds_are_inclusive(self):
        self.assertEqual(len(due_occurrences(self.rows,date(2026,11,25))),3)
        self.assertEqual(len(due_occurrences(self.rows,date(2026,12,1))),1)
    def test_invalid_time(self):
        with self.assertRaises(ValueError): parse_hhmm("25:70")
    def test_pending_then_missed(self):
        at=datetime(2026,11,24,8,0)
        self.assertEqual(occurrence_status(at,datetime(2026,11,24,8,30),None),"pending")
        self.assertEqual(occurrence_status(at,datetime(2026,11,24,9,1),None),"missed")
    def test_recorded_status_is_preserved(self):
        at=datetime(2026,11,24,8,0)
        self.assertEqual(occurrence_status(at,datetime(2026,11,24,15,0),"taken"),"taken")
        self.assertEqual(occurrence_status(at,datetime(2026,11,24,15,0),"skipped"),"skipped")
if __name__=="__main__": unittest.main()
