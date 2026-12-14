import unittest
from pathlib import Path

from analytics import Student, letter_grade, load_students, pass_rate, top_students

DATA = Path(__file__).parent / "data" / "students.csv"


class GradeTests(unittest.TestCase):
    def test_grade_boundaries(self):
        self.assertEqual(letter_grade(90), "A+")
        self.assertEqual(letter_grade(89.99), "A")
        self.assertEqual(letter_grade(50), "D")
        self.assertEqual(letter_grade(49.9), "F")


class StudentTests(unittest.TestCase):
    def test_total_average_grade(self):
        s = Student("1", "Test", {"Math": 90, "Physics": 80, "Programming": 70,
                                  "DBMS": 60, "English": 50})
        self.assertEqual(s.total, 350)
        self.assertAlmostEqual(s.average, 70)
        self.assertEqual(s.grade, "B")


class DataTests(unittest.TestCase):
    def test_loads_sample_file(self):
        self.assertEqual(len(load_students(DATA)), 10)

    def test_top_students_are_sorted(self):
        top = top_students(load_students(DATA), 3)
        self.assertEqual(len(top), 3)
        self.assertGreaterEqual(top[0].average, top[1].average)

    def test_pass_rate_in_range(self):
        self.assertTrue(0 <= pass_rate(load_students(DATA)) <= 100)


if __name__ == "__main__":
    unittest.main()
