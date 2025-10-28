import unittest
from gradebook import service

def empty_store():
    return {"students": [], "courses": [], "enrollments": []}

class ServiceTests(unittest.TestCase):
    def test_add_student(self):
        data = empty_store()
        sid1 = service.add_student(data, "Tringa Desku")
        sid2 = service.add_student(data, "Adea Berisha")
        self.assertEqual(sid1, 1)
        self.assertEqual(sid2, 2)
        self.assertEqual(len(data["students"]), 2)
        self.assertEqual(data["students"][0]["name"], "Tringa Desku")

    def test_add_grade_and_compute_average(self):
        data = empty_store()
        sid = service.add_student(data, "Tringa")
        service.add_course(data, "CS123", "Python")
        service.enroll(data, sid, "CS123")
        service.add_grade(data, sid, "CS123", 70)
        service.add_grade(data, sid, "CS123", 90)
        avg = service.compute_average(data, sid, "CS123")
        self.assertAlmostEqual(avg, 80.0)

    def test_add_grade_without_enrollment_raises(self):
        data = empty_store()
        sid = service.add_student(data, "Tringa")
        service.add_course(data, "CS123", "Python")
        with self.assertRaises(ValueError):
            service.add_grade(data, sid, "CS123", 95)

if __name__ == "__main__":
    unittest.main()