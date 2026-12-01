from src.student_manager import StudentManager


def main():
    manager = StudentManager()

    while True:
        print("\\n===== STUDENT GRADE MANAGEMENT =====")
        print("1. Add student")
        print("2. View all students")
        print("3. Search for a student")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            name = input("Student name: ").strip()
            marks = []
            for number in range(1, 4):
                while True:
                    try:
                        mark = float(input(f"Subject {number} mark (0-100): "))
                        if 0 <= mark <= 100:
                            marks.append(mark)
                            break
                        print("Mark must be between 0 and 100.")
                    except ValueError:
                        print("Please enter a valid number.")

            try:
                manager.add_student(name, marks)
                print(f"{name} added successfully.")
            except ValueError as error:
                print(error)

        elif choice == "2":
            students = manager.list_students()
            if not students:
                print("No students have been added yet.")
            else:
                print("\\nName                    Average     Grade")
                print("-" * 45)
                for student in students:
                    print(
                        f"{student['name']:<24}"
                        f"{student['average']:>7.2f}"
                        f"{student['grade']:>10}"
                    )

        elif choice == "3":
            name = input("Student name to search: ").strip()
            student = manager.get_student(name)
            if student is None:
                print("Student not found.")
            else:
                print(f"Name: {student['name']}")
                print(f"Marks: {student['marks']}")
                print(f"Average: {student['average']:.2f}")
                print(f"Grade: {student['grade']}")

        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
