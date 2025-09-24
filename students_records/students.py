class Student:
    def __init__(self, roll_no: int, name: str, marks: int):  # Corrected __init__ method
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def show_student(self):
        print(f"Roll No: {self.roll_no}, Name: {self.name}, Marks: {self.marks}")

    def update_marks(self, new_marks: int):
        self.marks = new_marks
        print(f"Marks updated successfully for {self.name}.")


# ==============================
students = []
# ==============================

while True:
    print("\n--- Student Management Menu ---")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Delete a Student")
    print("4. Update Marks of a Student")
    print("5. Search Student by Name")
    print("6. Exit")

    choice = input("Choose an option (1-6): ")

    if choice == "1":
        roll_no = int(input("Enter Roll Number: "))
        name = input("Enter Student Name: ")
        marks = int(input("Enter Marks: "))
        student = Student(roll_no, name, marks)
        students.append(student)
        print("Student added successfully.")

    elif choice == "2":
        if not students:
            print("No student records found.")
        else:
            print("\n--- Student Records ---")
            for s in students:
                s.show_student()

    elif choice == "3":
        roll_no = int(input("Enter Roll Number to delete: "))
        for s in students:
            if s.roll_no == roll_no:
                students.remove(s)
                print("Student deleted successfully.")
                break
        else:
            print("Student not found.")

    elif choice == "4":
        roll_no = int(input("Enter Roll Number to update marks: "))
        for s in students:
            if s.roll_no == roll_no:
                new_marks = int(input("Enter new marks: "))
                s.update_marks(new_marks)
                break
        else:
            print("Student not found.")

    elif choice == "5":
        search_name = input("Enter Student Name to search: ")
        found = False
        for s in students:
            if s.name.lower() == search_name.lower():
                s.show_student()
                found = True
        if not found:
            print("Student not found.")

    elif choice == "6":
        print("Exiting Student Management System. Goodbye!")
        break

    else:
        print("Invalid choice. Please select a valid option.")
