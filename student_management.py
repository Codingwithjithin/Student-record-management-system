def add_student(students):
    roll = input("Enter roll number: ").strip()
    if roll in students:
        print("ERROR : Roll number already exists.")
        return
    name = input("Enter student name: ").strip()
    if not name:
        print("Error: Name cannot be empty.")
        return
    students[roll] = name
    print("Student added successfully.")
def view_students(students):
    if not students:
        print("No student records found.")
        return
    print("\nStudent Records")
    print("-" * 30)
    for roll, name in students.items():
        print(f"Roll Number: {roll} | Name: {name}")
def delete_student(students):
    roll = input("Enter roll number to delete: ").strip()
    if roll not in students:
        print("Error: Student not found.")
        return
    del students[roll]
    print("Student deleted successfully.")
def student_management_system():
    students = {}

    while True:
        print("\nStudent Record Management System")
        print("1. Add Student")
        print("2. View Students")
        print("3. Delete Student")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            delete_student(students)
        elif choice == "4":
            print("Exiting application.")
            break
        else:
            print("Invalid choice. Please select a valid option.")


if __name__ == "__main__":
    student_management_system()
