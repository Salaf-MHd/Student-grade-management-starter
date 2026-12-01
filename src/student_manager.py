"""Core logic for the Student Grade Management application."""


class StudentManager: 
    #  Manages student records , marks and academic performances.
    
    """Store student marks and calculate averages and letter grades."""

    def __init__(self):
        self._students = {}

    @staticmethod
    def calculate_grade(average):
        """Convert an average mark into a letter grade."""
        if not 0 <= average <= 100:
            raise ValueError("Average must be between 0 and 100.")

        if average >= 90:
            return "A"
        if average >= 80:
            return "B"
        if average >= 70:
            return "C"
        if average >= 60:
            return "D"
        return "F"

    def add_student(self, name, marks):
        """Add a student with exactly three marks between 0 and 100."""
        name = name.strip()
        if not name:
            raise ValueError("Student name cannot be empty.")
        if name in self._students:
            raise ValueError("That student already exists.")
        if len(marks) != 3:
            raise ValueError("Enter exactly three subject marks.")
        if any(not isinstance(mark, (int, float)) or not 0 <= mark <= 100
               for mark in marks):
            raise ValueError("Every mark must be a number between 0 and 100.")

        self._students[name] = [float(mark) for mark in marks]

    def get_student(self, name):
        """Return one student's result, or None when not found."""
        marks = self._students.get(name.strip())
        if marks is None:
            return None
        average = sum(marks) / len(marks)
        return {
            "name": name.strip(),
            "marks": marks.copy(),
            "average": average,
            "grade": self.calculate_grade(average),
        }

    def list_students(self):
        """Return all student results, sorted by student name."""
        results = [self.get_student(name) for name in sorted(self._students)]
        return results
