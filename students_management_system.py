students = {}


def add_student():
    student_id = input("Enter student ID: ")

    for student in students:
        if student["id"] == student_id:
            print("That ID already exists.")
            return

    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    course = input("Enter course: ")
    marks = float(input("Enter marks: "))

    new_student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course,
        "marks": marks
    }

    students.append(new_student)
    print("Student added.")


def view_students():
    if len(students) == 0:
        print("There are no students to show.")
    else:
        for student in students:
            print(
                "ID:", student["id"],
                "Name:", student["name"],
                "Age:", student["age"],
                "Course:", student["course"],
                "Marks:", student["marks"]
            )


def search_student():
    student_id = input("Enter the student ID to search for: ")

    for student in students:
        if student["id"] == student_id:
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])
            print("Marks:", student["marks"])
            return

    print("Student not found.")


def update_student():
    student_id = input("Enter the student ID to update: ")

    for student in students:
        if student["id"] == student_id:
            student["name"] = input("Enter the new name: ")
            student["age"] = int(input("Enter the new age: "))
            student["course"] = input("Enter the new course: ")
            student["marks"] = float(input("Enter the new marks: "))
            print("Student updated.")
            return

    print("Student not found.")


def delete_student():
    student_id = input("Enter the student ID to delete: ")

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            print("Student deleted.")
            return

    print("Student not found.")


while True:
    print("\nStudent Management System")
    print("1. Add student")
    print("2. View students")
    print("3. Search for a student")
    print("4. Update a student")
    print("5. Delete a student")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")