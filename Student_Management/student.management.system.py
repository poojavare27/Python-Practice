
# 1. Student Class

class Student:

    def __init__(self, student_id, name, age, course, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def __str__(self):
        return f"""
Student ID : {self.student_id}
Name       : {self.name}
Age        : {self.age}
Course     : {self.course}
Marks      : {self.marks}
"""


# 2. StudentManager Class

class StudentManager:

    def __init__(self):
        self.students = []

    # Add Student
    def add_student(self, student):
        for s in self.students:
            if s.student_id == student.student_id:
                print("Student ID already exists!")
                return

        self.students.append(student)
        print("Student added successfully!")

    # View Students
    def view_students(self):
        if not self.students:
            print("No students found!")
        else:
            for student in self.students:
                print(student)

    # Search Student
    def search_student(self, student_id):
        if not self.students:
            print("No students found!")
        else:
            for student in self.students:
                if student.student_id == student_id:
                    print("Student found!")
                    print(student)
                    return

            print("Student not found!")

    # Delete Student
    def delete_student(self, student_id):
        if not self.students:
            print("No students found!")
        else:
            for student in self.students:
                if student.student_id == student_id:
                    self.students.remove(student)
                    print("Student deleted successfully!")
                    return

            print("Student not found!")

    # Update Student
    def update_student(self, student_id):
        if not self.students:
            print("No students found!")
        else:
            for student in self.students:
                if student.student_id == student_id:
                    new_course = input("Enter new course: ")
                    student.course = new_course
                    print("Student updated successfully!")
                    return

            print("Student not found!")

    # Calculate Average
    def calculate_average(self):
        if not self.students:
            print("No students found!")
        else:
            total = 0

            for student in self.students:
                total += student.marks

            average = total / len(self.students)
            print("Average marks:", average)


# 3. Display Menu Function

def display_menu():
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Calculate Average")
    print("7. Exit")


# 4. Main Function

def main():

    manager = StudentManager()

    while True:

        display_menu()

        choice = input("Enter your choice: ")

        if choice == "1":

            student_id = int(input("Enter Student ID: "))
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            course = input("Enter Course: ")
            marks = float(input("Enter Marks: "))

            student = Student(student_id, name, age, course, marks)

            manager.add_student(student)

        elif choice == "2":
            manager.view_students()

        elif choice == "3":
            student_id = int(input("Enter Student ID: "))
            manager.search_student(student_id)

        elif choice == "4":
            student_id = int(input("Enter Student ID: "))
            manager.update_student(student_id)

        elif choice == "5":
            student_id = int(input("Enter Student ID: "))
            manager.delete_student(student_id)

        elif choice == "6":
            manager.calculate_average()

        elif choice == "7":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


# 5. Application Starting Point

if __name__ == "__main__":
    main()





        