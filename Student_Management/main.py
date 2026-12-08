
# students = []

# while True:

#     print("\n===== STUDENT MANAGEMENT SYSTEM =====")
#     print("1. Add Student")
#     print("2. View Student")
#     print("3. Search Student")
#     print("4. Delete Student")
#     print("5. Exit")

#     choice = input("Enter your choice: ")

#     # 1. ADD STUDENT
#     if choice == "1":

#         print("\n--- ADD STUDENT ---")

#         student_id = int(input("Enter Student ID: "))
#         name = input("Enter Student Name: ")
#         age = int(input("Enter Student Age: "))
#         marks = float(input("Enter Student Marks: "))

#         student = {
#             "id": student_id,
#             "name": name,
#             "age": age,
#             "marks": marks
#         }

#         students.append(student)

#         print("Student added successfully!")

#     # 2. VIEW STUDENTS
#     elif choice == "2":

#         print("\n--- VIEW STUDENTS ---")

#         if students:
#             for student in students:
#                 print(student)
#         else:
#             print("No students available")

#     # 3. SEARCH STUDENT
#     elif choice == "3":

#         print("\n--- SEARCH STUDENT ---")

#         search_id = int(input("Enter Student ID: "))

#         found = False

#         for student in students:

#             if student["id"] == search_id:
#                 print("Student found!")
#                 print(student)
#                 found = True
#                 break

#         if not found:
#             print("Student not found")

#     # 4. DELETE STUDENT
#     elif choice == "4":

#         print("\n--- DELETE STUDENT ---")

#         delete_id = int(input("Enter Student ID: "))

#         found = False

#         for student in students:

#             if student["id"] == delete_id:

#                 students.remove(student)

#                 print("Student deleted successfully!")

#                 found = True
#                 break

#         if not found:
#             print("Student not found")

#     # 5. EXIT
#     elif choice == "5":

#         print("Thank you for using our application!")
#         break

#     else:
#         print("Invalid choice!")



# employees = []

# while True:
#     print("\n=====EMPLOYEE MANAGEMENT SYSTEM=====")
#     print("1. Add employee")
#     print("2. View employees")
#     print("3. Search employee")
#     print("4. Delete employee")
#     print("5. Exit")  


#     choice = input("enyert your choice:") 


#     #1. Add employee
#     if choice == "1":

#         print("\n----Add employee----")

#         employee_ID = int(input("enter employee ID:"))
#         name =  input("enter employee name:")
#         age = int(input("enter employee age:"))
#         department = input("enter department name:")
#         salary = float(input("enter employee salary:"))


#         employee = {
#             "employee_ID" : employee_ID,
#             "employee_name" : name ,
#             "age" : age,
#             "department" : department,
#             "salary" : salary
#             }

#         employees.append(employee)

#         print("employee added successfully")

#     #2 View employees
#     elif choice == "2":
#         print("\n----View employee----")

#         if employees:
#             for employee in employees:
#                 print(employee)
#         else:
#             print("no employee available")

#     #3 Search Employee
#     elif choice == "3":
#         print("\n----Search Employee----")

#         search_id = int(input("enter employee Id:"))

#         found = False

#         for employee in employees:

#             if employee["employee_ID"] == search_id:
#                 print("employee found")
#                 print(employee) 
#                 found = True
#                 break
            
#         if not found:
#             print("employee not found")
#     #4 Delete Employee
#     elif choice == "4":
#         print("\n----Delete Employee----")

#         delete_id = int(input("enter employee ID :"))
#         found = False

#         for employee in employees:

#             if employee["employee_ID"] == delete_id:
            
#                 employees.remove(employee)
#                 print("employee deleted successfully")
#                 found = True
#                 break
#         if not found:
#             print("employee not found ")

#     #5 Exit
#     elif choice == "5":
#         print("Thank you for using our application")
#         break
#     else:
#         print("Invalid choice")


         
print("="*100)


# employees = []

# #1. Add employee
# def add_employee():

#     print("\n---add employee---")

#     employee_id = int(input("enter employee id:"))
#     name = input("enter employee name:")
#     age = int(input("enter employee age:"))
#     department = input("enter employee department:")
#     salary = float(input("enter salary:"))

#     employee={
#         "employee_id": employee_id,
#         "name" : name,
#         "age" : age,
#         "department" :department,
#         "salary": salary
#         }    
#     employees.append(employee)  
#     print("employee added successfully")    

# #2 view employee:
# def view_employees():
#     print("\n---view employee---")

#     if employees:
#         for employee in employees:
#             print(employee)
#     else:
#         print("No employees available")
# #3 search employee:
# def search_employee():

#     print("\n---seach employee---") 

#     search_id = int(input("emter employee id:"))
#     found = False

#     for employee in employees:
#         if employee["employee_id"] == search_id:
#             print("employee found")  
#             print(employee)
#             found = True
#             break
#     if not found:
#         print("employee not found")
# #4 delete employee:
# def delete_employee():
#     print("\n---delete employee---")

#     delete_id = int(input("enter employee_id:"))
#     found = False

#     for employee in employees:
#         if employee["employee_id"] == delete_id:
#             employees.remove(employee)
#             print("employee deleted successfully")
#             found = True
#             break
#     if not found:
#         print("employee not found")
#     #5 main funcation:
# def main():
#         while True:
#             print("\n----EMPLOYEE MANAGEMENT SYSTEM---")
#             print("1. Add Employee")
#             print("2. View Employees")
#             print("3. Search Employee")
#             print("4. Delete Employee")
#             print("5. Exit")

#             choice = input("enter your choice:")

#             if choice == "1":
#                 add_employee()
#             elif choice == "2":
#                 view_employees()
#             elif choice =="3":
#                 search_employee()
#             elif choice == "4":
#                 delete_employee()
#             elif choice == "5":
#                 print("thankyou for using our application!!")
#                 break
#             else:
#                 print("Invalid choice!")
# main()

print("="*100)

books =[]
#1 add book:
def add_book():
    print("\n---add book---")

    book_id = int(input("enter book id:"))
    book_name = input("enter book name:")
    author_name = input("enter author name:")
    price = float(input("enter price:"))
    Number_of_copies = int(input("enter number copies:"))
    book_detail = input("enter book detail:")

    book = {
        "book_id" : book_id,
        "book_name" : book_name,
        "author_name" : author_name,
        "price" : price,
        "Number_of_copies" : Number_of_copies,
        "book_detail" : book_detail
    }
    books.append(book)   
    print("books added syuccessfully")    
#2 view books:
def view_books():
    print("\n---view book---")
    if books:
        for book in books:
            print(book)
    else:
        print("No book available")
#3 search book:
def search_book():
    print("\n---search book---")

    search_book_id = int(input("enter book id:"))

    found = False
    for book in books:
        if book["book_id"] == search_book_id:
            print("books available")
            print(book)
            found = True
            break
    if not found:
        print("No book available")
#4 delete book:
def delete_book():
    print("\n---delete book---")
    
    delete_book_id = int(input("enter book id:"))
    
    found = False
    for book in books:
        if book["book_id"] == delete_book_id:
            books.remove(book)
            print("book available")
            found = True
            break
    if not found:
        print("No book available")
#5 update book:
def update_book():
    print("\n---update book---")
    update_book_id = int(input("enter book id:"))
    found = False
    for book in books:
        if book["book_id"] == update_book_id:
            print("book available")
            print(book)
            new_price = float(input("enter new price:"))
            new_copies = int(input("Enter new number of copies: "))
            book["price"] = new_price
            book["Number_of_Copies"] = new_copies

            print("book updated successfully")
            found = True
            break
        if not found:
            print("book not available")
#6 exit
def main():
    while True:
        print("\n---Library Management System---")
        print("1.add book")
        print("2.view book")
        print("3.search book")
        print("4.delete book")
        print("5. Update Book")
        print("6.exit")

        choice = input("enter your choice:")
        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            delete_book()
        elif choice == "5":
            update_book()
        elif choice == "6":
            print("Thank you for using our application!")
            break
        else:
            print("Invalid choice")
main()









