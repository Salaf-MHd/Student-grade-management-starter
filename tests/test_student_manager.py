import unittest

from src.student_manager import StudentManager


class TestStudentManager(unittest.TestCase):
    def setUp(self):
        self.manager = StudentManager()

    def test_add_and_get_student(self):
        self.manager.add_student("Amina", [90, 80, 100])
        result = self.manager.get_student("Amina")
        self.assertEqual(result["average"], 90)
        self.assertEqual(result["grade"], "A")

    def test_grade_boundaries(self):
        self.assertEqual(self.manager.calculate_grade(89.9), "B")
        self.assertEqual(self.manager.calculate_grade(79.9), "C")
        self.assertEqual(self.manager.calculate_grade(69.9), "D")
        self.assertEqual(self.manager.calculate_grade(59.9), "F")

    def test_reject_empty_name(self):
        with self.assertRaises(ValueError):
            self.manager.add_student("   ", [70, 80, 90])

    def test_reject_duplicate_student(self):
        self.manager.add_student("Amina", [70, 80, 90])
        with self.assertRaises(ValueError):
            self.manager.add_student("Amina", [60, 70, 80])

    def test_reject_invalid_marks(self):
        with self.assertRaises(ValueError):
            self.manager.add_student("Ravi", [70, 101, 90])

    def test_list_students_sorted(self):
        self.manager.add_student("Zara", [70, 70, 70])
        self.manager.add_student("Amina", [80, 80, 80])
        self.assertEqual(
            [student["name"] for student in self.manager.list_students()],
            ["Amina", "Zara"],
        )


if __name__ == "__main__":
    unittest.main()
