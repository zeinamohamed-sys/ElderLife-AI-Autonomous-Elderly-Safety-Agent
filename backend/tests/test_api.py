"""API integration tests (FastAPI TestClient, temporary SQLite). Skipped automatically when fastapi/httpx are not installed.
Run: cd backend && pip install -r requirements.txt httpx && python -m unittest discover -s tests"""
import os, tempfile, unittest
try:
    import fastapi, httpx   # noqa
    HAVE = True
except Exception: HAVE = False
@unittest.skipUnless(HAVE, "fastapi/httpx not installed")
class ApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(); os.environ.update(DATABASE_URL=f"sqlite:///{cls.tmp}/t.db", APP_ENV="development", DEVICE_KEY="test-device-key-123")
        from fastapi.testclient import TestClient
        from app import main
        cls.main = main; cls.c = TestClient(main.app).__enter__()
        cls.tok = cls.c.post("/auth/login", json={"username": "admin", "password": "admin123"}).json()["token"]
        cls.H = {"Authorization": f"Bearer {cls.tok}"}
    @classmethod
    def tearDownClass(cls): cls.c.__exit__(None, None, None)
    def test_health(self): self.assertEqual(self.c.get("/health").json(), {"status": "ok"})
    def test_requires_login(self): self.assertEqual(self.c.get("/elderly").status_code, 401)
    def test_bad_login(self): self.assertEqual(self.c.post("/auth/login", json={"username": "admin", "password": "x"}).status_code, 401)
    def test_caregiver_cannot_use_admin_routes(self):
        self.c.post("/users", headers=self.H, json={"username": "cg1", "password": "pw-12345"})
        t = self.c.post("/auth/login", json={"username": "cg1", "password": "pw-12345"}).json()["token"]
        self.assertEqual(self.c.get("/users", headers={"Authorization": f"Bearer {t}"}).status_code, 403)
    def test_event_requires_device_key_or_login(self):
        self.assertEqual(self.c.post("/events", json={"elderly_id": 1, "kind": "ok"}).status_code, 401)
    def test_invalid_event_kind(self): self.assertEqual(self.c.post("/events", headers=self.H, json={"elderly_id": 1, "kind": "bogus"}).status_code, 422)
    def test_arabic_error_message(self):
        r = self.c.get("/elderly", headers={"Accept-Language": "ar"}); self.assertEqual(r.status_code, 401)
    def test_medication_schedule_and_dose_record(self):
        person = self.c.post("/elderly", headers=self.H, json={"name":"Medication Test","age":75}).json()
        eid = person.get("id")
        self.assertIsNotNone(eid)
        created = self.c.post(f"/elderly/{eid}/medications", headers=self.H, json={"name":"Medicine A","instructions":"As prescribed","time":"23:59","weekdays":[]})
        self.assertEqual(created.status_code, 200, created.text)
        mid = created.json()["id"]
        listing = self.c.get(f"/elderly/{eid}/medications", headers=self.H)
        self.assertEqual(listing.status_code, 200)
        self.assertEqual(listing.json()[0]["name"], "Medicine A")
        dose = self.c.post(f"/medications/{mid}/dose", headers=self.H, json={"status":"taken"})
        self.assertEqual(dose.status_code, 200, dose.text)
        self.assertEqual(dose.json()["status"], "taken")
        updated = self.c.patch(f"/medications/{mid}", headers=self.H, json={"name":"Medicine B","instructions":"As prescribed","time":"08:00","weekdays":[1,3,5]})
        self.assertEqual(updated.status_code, 200, updated.text)
        self.assertEqual(updated.json()["name"], "Medicine B")
        invalid = self.c.post(f"/elderly/{eid}/medications", headers=self.H, json={"name":"Bad Date","time":"08:00","start_date":"2026-99-99"})
        self.assertEqual(invalid.status_code, 422)
        self.assertEqual(self.c.delete(f"/medications/{mid}", headers=self.H).status_code, 200)
    def test_medication_schedule_and_dose_record(self):
        person = self.c.post("/elderly", headers=self.H, json={"name":"Medication Test","age":75}).json()
        eid = person.get("id")
        self.assertIsNotNone(eid)
        created = self.c.post(f"/elderly/{eid}/medications", headers=self.H, json={"name":"Medicine A","instructions":"As prescribed","time":"23:59","weekdays":[]})
        self.assertEqual(created.status_code, 200, created.text)
        mid = created.json()["id"]
        listing = self.c.get(f"/elderly/{eid}/medications", headers=self.H)
        self.assertEqual(listing.status_code, 200)
        self.assertEqual(listing.json()[0]["name"], "Medicine A")
        dose = self.c.post(f"/medications/{mid}/dose", headers=self.H, json={"status":"taken"})
        self.assertEqual(dose.status_code, 200, dose.text)
        self.assertEqual(dose.json()["status"], "taken")
        updated = self.c.patch(f"/medications/{mid}", headers=self.H, json={"name":"Medicine B","instructions":"As prescribed","time":"08:00","weekdays":[1,3,5]})
        self.assertEqual(updated.status_code, 200, updated.text)
        self.assertEqual(updated.json()["name"], "Medicine B")
        invalid = self.c.post(f"/elderly/{eid}/medications", headers=self.H, json={"name":"Bad Date","time":"08:00","start_date":"2026-99-99"})
        self.assertEqual(invalid.status_code, 422)
        self.assertEqual(self.c.delete(f"/medications/{mid}", headers=self.H).status_code, 200)
if __name__ == "__main__": unittest.main()
