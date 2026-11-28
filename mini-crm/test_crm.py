"""
test_crm.py — automatic checks for the CRM database code.
Uses a temporary database, so your real leads.db is never touched.

Run:  python3 test_crm.py
"""

import unittest

import crm_db


class TestCRM(unittest.TestCase):
    def setUp(self):
        self.conn = crm_db.connect(":memory:")  # a throwaway database that lives in memory

    def tearDown(self):
        self.conn.close()

    def test_add_lead_starts_as_new(self):
        result = crm_db.add_lead(self.conn, "Priya Nair", company="Infosys", email="Priya@Example.com")
        self.assertTrue(result["added"])
        self.assertEqual(result["lead"]["status"], "new")
        self.assertEqual(result["lead"]["email"], "priya@example.com")  # stored in lowercase

    def test_name_is_required(self):
        with self.assertRaises(crm_db.CRMError):
            crm_db.add_lead(self.conn, "   ")

    def test_duplicate_email_is_not_added(self):
        crm_db.add_lead(self.conn, "Priya Nair", email="priya@example.com")
        result = crm_db.add_lead(self.conn, "Someone Else", email="PRIYA@example.com")
        self.assertFalse(result["added"])
        self.assertEqual(len(crm_db.find_lead(self.conn)), 1)

    def test_duplicate_allowed_when_asked(self):
        crm_db.add_lead(self.conn, "Priya Nair", email="priya@example.com")
        result = crm_db.add_lead(self.conn, "Priya (2nd)", email="priya@example.com", allow_duplicate=True)
        self.assertTrue(result["added"])

    def test_find_by_part_of_company(self):
        crm_db.add_lead(self.conn, "Priya Nair", company="Infosys")
        crm_db.add_lead(self.conn, "Arjun Menon", company="TCS")
        found = crm_db.find_lead(self.conn, "infos")
        self.assertEqual([lead["name"] for lead in found], ["Priya Nair"])

    def test_find_by_status(self):
        crm_db.add_lead(self.conn, "Priya Nair")
        crm_db.add_lead(self.conn, "Arjun Menon")
        crm_db.update_status(self.conn, 2, "qualified")
        found = crm_db.find_lead(self.conn, status="qualified")
        self.assertEqual([lead["name"] for lead in found], ["Arjun Menon"])

    def test_update_status_adds_dated_note(self):
        crm_db.add_lead(self.conn, "Priya Nair")
        lead = crm_db.update_status(self.conn, 1, "contacted", note="Called, interested")
        self.assertEqual(lead["status"], "contacted")
        self.assertIn("new → contacted: Called, interested", lead["notes"])

    def test_unknown_status_is_rejected(self):
        crm_db.add_lead(self.conn, "Priya Nair")
        with self.assertRaises(crm_db.CRMError):
            crm_db.update_status(self.conn, 1, "contcted")

    def test_missing_lead_is_reported(self):
        with self.assertRaises(crm_db.CRMError):
            crm_db.update_status(self.conn, 99, "won")


if __name__ == "__main__":
    unittest.main(verbosity=2)
