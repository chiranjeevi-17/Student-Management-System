
import tempfile
import unittest
from pathlib import Path
import sqlite3

import app as student_app


class StudentManagementTests(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        student_app.DATABASE = Path(self.temp_dir.name) / "test_students.db"
        student_app.init_db()

        student_app.app.config["TESTING"] = True
        self.client = student_app.app.test_client()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_home_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Student Management System", response.data)

    def test_add_student(self):
        response = self.client.post(
            "/add",
            data={"name": "Asha", "course": "Computer Science"}
        )
        self.assertEqual(response.status_code, 302)

        page = self.client.get("/")
        self.assertIn(b"Asha", page.data)
        self.assertIn(b"Computer Science", page.data)

    def test_edit_student(self):
        self.client.post(
            "/add",
            data={"name": "Asha", "course": "CS"}
        )

        response = self.client.post(
            "/edit/1",
            data={"name": "Asha Rao", "course": "IT"}
        )

        self.assertEqual(response.status_code, 302)

        page = self.client.get("/")
        self.assertIn(b"Asha Rao", page.data)
        self.assertIn(b"IT", page.data)

    def test_delete_student(self):
        self.client.post(
            "/add",
            data={"name": "Asha", "course": "CS"}
        )

        response = self.client.post("/delete/1")
        self.assertEqual(response.status_code, 302)

        page = self.client.get("/")
        self.assertNotIn(b"Asha", page.data)

    # Additional validation tests

    def test_add_student_with_empty_fields(self):
        response = self.client.post(
            "/add",
            data={"name": "", "course": ""}
        )

        self.assertEqual(response.status_code, 200)

        page = self.client.get("/")
        self.assertNotIn(b"Asha", page.data)

    def test_add_student_with_whitespace_fields(self):
        self.client.post(
            "/add",
            data={"name": "   ", "course": "   "}
        )

        page = self.client.get("/")
        self.assertNotIn(b"Computer Science", page.data)

    def test_edit_nonexistent_student(self):
        response = self.client.get("/edit/999")
        self.assertEqual(response.status_code, 404)

    def test_delete_using_get_method_not_allowed(self):
        response = self.client.get("/delete/1")
        self.assertEqual(response.status_code, 405)

    def test_edit_student_with_empty_fields(self):
        self.client.post(
            "/add",
            data={"name": "Asha", "course": "CS"}
        )

        response = self.client.post(
            "/edit/1",
            data={"name": "", "course": ""}
        )

        self.assertEqual(response.status_code, 200)

        page = self.client.get("/")
        self.assertIn(b"Asha", page.data)
        self.assertIn(b"CS", page.data)

    def test_database_persistence_across_requests(self):
        self.client.post(
            "/add",
            data={"name": "Rahul", "course": "Information Technology"}
        )

        # Make another independent request
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Rahul", response.data)
        self.assertIn(b"Information Technology", response.data)


if __name__ == "__main__":
    unittest.main()
