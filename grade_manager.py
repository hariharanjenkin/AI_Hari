# grade_manager.py

students = []  # Each student is stored as a dictionary.


def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    return "E"


def add_student():
    name = input("Student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    try:
        mark = float(input("Mark (0–100): "))
    except ValueError:
        print("Please enter a number for the mark.")
        return

    if not 0 <= mark <= 100:
        print("Mark must be between 0 and 100.")
        return

    students.append({
        "name": name,
        "mark": mark,
        "grade": get_grade(mark),
    })
    print(f"Added {name}.")


def show_results():
    if not students:
        print("No students have been added yet.")
        return

    print(f"\n{'Name':<20} {'Mark':>6} {'Grade':>6}")
    print("-" * 34)

    for student in students:
        print(
            f"{student['name']:<20} "
            f"{student['mark']:>6g} "
            f"{student['grade']:>6}"
        )

    marks = [student["mark"] for student in students]
    print("-" * 34)
    print(
        f"Average: {sum(marks) / len(marks):.1f}  "
        f"Highest: {max(marks):g}  "
        f"Lowest: {min(marks):g}"
    )


def main():
    while True:
        print("\nStudent Grade Manager")
        print("1. Add student")
        print("2. Show results")
        print("3. Quit")

        choice = input("Choose 1, 2, or 3: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            show_results()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Please choose 1, 2, or 3.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")