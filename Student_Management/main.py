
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


         
# print("="*100)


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

# # #2 view employee:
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
# # #4 delete employee:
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
# #     #5 main funcation:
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

# print("="*100)

# books =[]
# #1 add book:
# def add_book():
#     print("\n---add book---")

#     book_id = int(input("enter book id:"))
#     book_name = input("enter book name:")
#     author_name = input("enter author name:")
#     price = float(input("enter price:"))
#     Number_of_copies = int(input("enter number copies:"))
#     book_detail = input("enter book detail:")

#     book = {
#         "book_id" : book_id,
#         "book_name" : book_name,
#         "author_name" : author_name,
#         "price" : price,
#         "Number_of_copies" : Number_of_copies,
#         "book_detail" : book_detail
#     }
#     books.append(book)   
#     print("books added syuccessfully")    
# #2 view books:
# def view_books():
#     print("\n---view book---")
#     if books:
#         for book in books:
#             print(book)
#     else:
#         print("No book available")
# #3 search book:
# def search_book():
#     print("\n---search book---")

#     search_book_id = int(input("enter book id:"))

#     found = False
#     for book in books:
#         if book["book_id"] == search_book_id:
#             print("books available")
#             print(book)
#             found = True
#             break
#     if not found:
#         print("No book available")
# #4 delete book:
# def delete_book():
#     print("\n---delete book---")
    
#     delete_book_id = int(input("enter book id:"))
    
#     found = False
#     for book in books:
#         if book["book_id"] == delete_book_id:
#             books.remove(book)
#             print("book available")
#             found = True
#             break
#     if not found:
#         print("No book available")
# #5 update book:
# def update_book():
#     print("\n---update book---")
#     update_book_id = int(input("enter book id:"))
#     found = False
#     for book in books:
#         if book["book_id"] == update_book_id:
#             print("book available")
#             print(book)
#             new_price = float(input("enter new price:"))
#             new_copies = int(input("Enter new number of copies: "))
#             book["price"] = new_price
#             book["Number_of_copies"] = new_copies

#             print("book updated successfully")
#             found = True
#             break
#         if not found:
#             print("book not available")
# #6 exit
# def main():
#     while True:
#         print("\n---Library Management System---")
#         print("1.add book")
#         print("2.view book")
#         print("3.search book")
#         print("4.delete book")
#         print("5. Update Book")
#         print("6.exit")

#         choice = input("enter your choice:")
#         if choice == "1":
#             add_book()
#         elif choice == "2":
#             view_books()
#         elif choice == "3":
#             search_book()
#         elif choice == "4":
#             delete_book()
#         elif choice == "5":
#             update_book()
#         elif choice == "6":
#             print("Thank you for using our application!")
#             break
#         else:
#             print("Invalid choice")
# main()

# print("="*100)

# products = [
#     {"id":101,"name" : "laptop","price": 50000,"stock" : 5},
#     {"id":102,"name" : "mouse", "price": 500,"stock" : 20,},
#     {"id":103,"name": "keyboard","price":1200,"stock":10},
#     {"id":104,"name":"monitor","price":12000,"stock":8}
# ]
    
# cart =[]

# #1.view availablr producats

# def view_products():
#     print("\n--- available product---")
#     for product in products:
#         print(
#             f"id : {product['id']} | "
#             f"name : {product['name']} | "
#             f"price : Rs.{product['price']} | "
#             f"stock : {product['stock']} | "
#         )
# # 2 . add product to cart
# def add_to_cart():
#     print("\n--- add to cart---")

#     try :
#         product_id = int(input("enter product id : "))
#         quantity = int(input("enter quantity:"))

#         if quantity <=0:
#             print("quantity must be greater than zero!")
#             return
#         for product in products:

#             if product["id"] == product_id:
#                 if quantity > product["stock"]:
#                     print("insuffucuent stock")
#                     return

#                 for item in cart:

#                     if item ["id"] == product_id:
#                         item["quantity"] += quantity
#                         product["stock"] -= quantity

#                         print("cart quantity updated")
#                         return
#                 cart.append({
#                     "id": product["id"],
#                     "name": product["name"],
#                     "price": product["price"],
#                     "quantity": quantity
#                     })
                
#                 product["stock"] -= quantity
#                 print("product added sucessfully")
#                 return
#         print("product not found")

#     except ValueError:
#         print("please enter valid numbers")
                

# # 3.view shopping cart

# def view_cart():
#     print('\n--- your shpping cart ---')

#     if not cart:
#         print("your cart is empty")
#         return
#     for item in cart:
#         total = item ["price"] * item ["quantity"]
#         print(
#             f"Name: {item['name']} | "
#             f"Price: Rs.{item['price']} | "
#             f"Quantity: {item['quantity']} | "
#             f"Total: Rs.{total}"
#         )    
# # 4. update product quanity
# def update_cart():
#     print("\n--- update cart---")

#     try:
#         product_id = int(input("enter product id:"))
#         new_quantity = int(input("enter new quantity:"))

#         if new_quantity <=0:
#             print("quantity must be greater than zero!")
#             return
#         for item in cart:
#              if item["id"] == product_id:
#                 old_quantity = item ["quantity"]
#                 difference = new_quantity - old_quantity
#                 for product in products:
#                     if product["id"] == product_id:
#                         if difference > product["stock"]:
#                             print("insuffiecient stock")
#                             return
#                         product["stock"] -= difference
#                         item["quantity"] = new_quantity

#                         print("cart updated successfully")
#                         return
#         print("product not found in cart")
#     except ValueError:
#         print("please enter valid numbers")

# #5. remove product from cart
# def remove_from_cart():
#     print("\n--- remove from cart---")

#     try:
#         product_id = int(input("enter product_id:"))
#         for item in cart:
#             if item["id"] == product_id:
#                 for product in products:
#                     if product["id"] == product_id:
#                         product["stock"] += item["quantity"]
#                         break
#                 cart.remove(item)
#                 print("product removed successfully")
#                 return
#         print("Product not found in cart!")
#     except ValueError:
#         print("please enter a vlaid product id!")
# #6. calculate bill
# def calculate_bill():
#     print("\n---bill summary---")

#     if not cart:
#         print("your cart is empty")
#         return
#     subtotal = 0
#     for item in cart:
#         subtotal += item ["price"] * item ["quantity"]
#     if subtotal >=5000:
#         discount = subtotal * 0.10
#     else:
#         discount = 0
#     final_amount = subtotal - discount

#     print("subtotal : Rs.",subtotal)
#     print("Discount: Rs.", discount)
#     print("final amount: Rs.",final_amount)

# # 7.main funcation
# def main():
#     while True:
#         print("\n===== shopping cart management system====")
#         print("1. View Products")
#         print("2. Add Product to Cart")
#         print("3. View Cart")
#         print("4. Update Cart")
#         print("5. Remove Product")
#         print("6. Calculate Bill")
#         print("7. Exit")

#         choice = input("enter your choice:")

#         if choice == "1":
#             view_products()
#         elif choice== "2":
#             add_to_cart()
#         elif choice == "3":
#             view_cart()
#         elif choice == "4":
#             update_cart()
#         elif choice== "5":
#             remove_from_cart()
#         elif choice == "6":
#             calculate_bill()
#         elif choice == "7":
#             print("Thankyou for shooping")
#             break
#         else:
#             print("invlaid choice")
# main()
# print("="*100)

# products = [
#     {"id": 101, "name": "Laptop", "price": 50000, "stock": 5},
#     {"id": 102, "name": "Mouse", "price": 500, "stock": 20},
#     {"id": 103, "name": "Keyboard", "price": 1200, "stock": 10}
# ]

# cart = []

# #1.view products
# def view_products():
#     print("\n--- view product---")
#     for product in products:
#         print(
#             f"id : {product['id']} |"
#             f"name : {product['name']} |"
#             f"price :Rs. {product['price']} |"
#             f"stock : {product['stock']} |"
#         )
# #view_products()
# #2. add to cart:
# def add_to_cart():
#     print("\n--- add to cart ---")

#     try:
#         product_id = int (input("enter product id:"))
#         quantity = int(input("enter quantity:"))

#         if quantity <=0:
#             print("quantity must be greater than zero!")
#             return
#         for product in products:
#             if product["id"] == product_id:
#                 print("product found!")
#                 if quantity > product["stock"]:
#                     print("insufficient stock!")
#                     return
#                 for item in cart:
#                     if item["id"] == product_id:
#                         item["quantity"] += quantity
#                         product["stock"] -= quantity
#                         print("cart quantity updated!")
#                         return
#                 cart.append({
#                     "id" : product['id'],
#                     "name" :product['name'],
#                     "price" :product['price'],
#                     "quantity" : quantity

#                 })
#                 product["stock"] -= quantity
#                 print("product added successfully") 
#                 return

#         print("product not found")
#     except ValueError:
#         print("please enter valid numbers")  
# #add_to_cart()
# # view cart
# def view_cart():
#     print("\n--- view cart---")

#     if not cart:
#         print("cart is empty")
#         return
#     for item in cart:
#         print(
#             f"product_id : {item['id']} |" 
#             f"product_name : {item['name']} |"
#             f"product_price : Rs.{item['price']} |"
#             f"product_quantity : {item['quantity']} |"   
#         )
# #view_cart()  
# # remove_from_cart:
# def remove_from_cart():
#     print("\n--- remove from cart---") 

#     product_id = int(input("enter product id:"))
#     for item in cart:
#         if item["id"] == product_id:
#             for product in products:
#                 if product["id"] == item["id"]:
#                     product['stock'] += item["quantity"]
#             cart.remove(item)   
#             print("product removed successfully")
#             return
#     print("product not found in cart")
# # update cart():
# def update_cart():
#     print("\n--- update cart ---")

#     try:
#         product_id = int(input("Enter product ID: "))
#         new_quantity = int(input("Enter new quantity: "))

#         if new_quantity <= 0:
#             print("Quantity must be greater than zero!")
#             return

#         for item in cart:
#             if item["id"] == product_id:

#                 difference = new_quantity - item["quantity"]

#                 for product in products:
#                     if product["id"] == item["id"]:

#                         if difference > product["stock"]:
#                             print("Insufficient stock!")
#                             return

#                         product["stock"] -= difference
#                         item["quantity"] = new_quantity

#                         print("Cart updated successfully!")
#                         return

#         print("Product not found in cart!")

#     except ValueError:
#         print("please enter valid numbers")
# # calculate_bill:
# def calculate_bill():
#     print("\n--- BILL SUMMARY ---")

#     total = 0

#     if not cart:
#         print("Your cart is empty!")
#         return

#     for item in cart:
#         amount = item["price"] * item["quantity"]
#         total += amount

#     print("Subtotal:", total)

#     if total >= 5000:
#         discount = total * 0.10
#     else:
#         discount = 0

#     final_amount = total - discount

#     print("Discount:", discount)
#     print("Final amount:", final_amount)
# # Main function
# def main():

#     while True:
#         print("\n===== SHOPPING CART MANAGEMENT SYSTEM =====")
#         print("1. View Products")
#         print("2. Add to Cart")
#         print("3. View Cart")
#         print("4. Update Cart")
#         print("5. Remove from Cart")
#         print("6. Calculate Bill")
#         print("7. Exit")

#         try:
#             choice = int(input("Enter your choice: "))

#             if choice == 1:
#                 view_products()

#             elif choice == 2:
#                 add_to_cart()

#             elif choice == 3:
#                 view_cart()

#             elif choice == 4:
#                 update_cart()

#             elif choice == 5:
#                 remove_from_cart()

#             elif choice == 6:
#                 calculate_bill()

#             elif choice == 7:
#                 print("Thank you for shopping!")
#                 break

#             else:
#                 print("Invalid choice! Please select 1 to 7.")

#         except ValueError:
#             print("Please enter a valid number!")

# # Program execution
# if __name__ == "__main__":
#     main()

# print("="*100)
# python program to creat a simple calculator

# function for operations
# user input
# print result

#step 1: creat funcation
#funcation to add two numbers 
# def add(num1,num2):
#     return num1 + num2

#funcation to sub two numbers 
# def sub(num1,num2):
#     return num1 - num2

# #funcation to multiply two numbers 
# def multiply(num1,num2):
#     return num1 * num2

# #funcation to division two numbers 
# def division(num1,num2):
#     if num2 ==0:
#         return "cannot divide by zero"
#     return num1 / num2

# #funcation to avg  two numbers 
# def avg(num1,num2):
#     return (num1 + num2)/2

# #2. take user input
# print("please select a operation:\n "\
#     "1. Addition\n"\
#     "2. substraction\n"\
#     "3. multiplication\n"\
#     "4. division\n"\
#     "5. average\n")

# select = int(input("select a operation (1-5):"))
# num1 = int(input("enter first number:"))
# num2 = int(input("enter second number:"))

# #3. print the result

# if select == 1:
#     print("sum of two numbers is: ",\
#           add(num1, num2))
# elif select == 2:
#     print("sub of two numbers is: ",\
#           sub(num1, num2))
# elif select == 3:
#     print("multiplication of two numbers is: ",\
#           multiply(num1, num2)) 
# elif select == 4:
#     print("division of two numbers is: ",\
#           division(num1, num2))  
# elif select == 5:
#     print("avg of two numbers is: ",\
#           avg(num1, num2))    
# else:
#     print("invalid operation")

# print("="*100)
# # password strength checker

# import re
# #pass strenght check conditions:
# #min 8 char, diigt,uppercser,lowercase,special char

# def check_password_Strenght(password):
#     if len(password)<8:
#         return "Weak: password must be 8 chars"
#     if not any(char.isdigit() for char in password):
#         return"Weak: password must be digit"
#     if not any (char.isupper() for char in password):
#         return "Weak: password must be upperchar"
#     if not any (char.islower() for char in password):
#             return "Weak: password must be lowerchar"
#     if not re.search(r'[!#$%^&*(){}@,]',password):
#          return "Medium: passwrod must contian a special char"

#     return "strogn:your password is secured"

# def password_checker():
#     print("welcome to the password strnght checker")
    
#     while True:
#         password = input("enter you password(or type exit to quit):")

#         if password.lower() == "exit":
#              print("thank your for using this tool")
#              break
#         print(check_password_Strenght(password))
# #run the password checker tool
# if __name__ == "__main__":
#      password_checker()


# print("="*100)
# import time

# def task():
#     print("start")
#     time.sleep(3)
#     print("stop")
# task()

# import asyncio
# async def task():
#     print("start")
#     await asyncio.sleep(3)
#     print("stop")
# asyncio.run(task())

print("="*100)


expenses = [
    { 
        "expense_id" :101,
        "category" : "Food",
        "description" : "Breakfast",
        "amount" : 100
    },
    {
        "expense_id" :102,
        "category" : "Travel",
        "description" : "Bus",
        "amount" : 50
    }
]
# 1. add_expense():
def add_expense():
    print("\n----add_expense---")
    expense_id = int(input("enter expense id:"))
    category = input("enter category name :")
    description = input("enter description:")
    amount = float(input("enter amount:"))

    expense = {
        "expense_id" : expense_id,
        "category" : category ,
        "description" : description,
        "amount" : amount
    }
    expenses.append(expense)
    print("expense added successfully")
#view_expenses()
def view_expenses():
    print("\n----view_expense---")

    if not expenses:
        print("no expenses found.")
        return
    for expense in expenses:
        print("expense id:",expense["expense_id"])
        print("category:",expense["category"])
        print("description:",expense["description"])
        print("amount:",expense["amount"])
        print("-------------------------")
# search_expense()
def search_expense():
    print("\n----search_expense---")

    expense_id = int(input("enter expense id:"))

    for expense in expenses:
        if expense["expense_id"] == expense_id:
            print("expense found")
            print("Category:", expense["category"])
            print("Description:", expense["description"])
            print("Amount:", expense["amount"])
            return
    print("expense not found ")
# delete expense()
def delete_expense():
    print("\n----delete_expense---")
    expense_id = int(input("enter expense id:"))
    for expense in expenses:
        if expense["expense_id"] == expense_id:
            expenses.remove(expense)
            print("expense deleted successfully")
            break
    else:
        print("expense not found")
# update_expense()
def update_expense():
    print("\n----update_expense---")
    expense_id = int(input("enter expense id:"))
    for expense in expenses:
        if expense["expense_id"] == expense_id:
            expense["category"] = input("Enter new category: ")
            expense["description"] = input("Enter new description: ")
            expense["amount"] = float(input("Enter new amount: "))

            print("Expense updated successfully!")
            return

    print("Expense not found.")
# calculate_total expense()
def calcualte_total_expenses():
    print("\n----calculate_total_expense---")
    if not expenses:
        print("no expenses found")
        return
    total = 0
    for expense in expenses:
        total += expense["amount"]
        print("total expenses:", total)
#category_wise_expense()
def category_wise_expenses():
    print("\n----category_wise_expense---")

    if not expenses:
        print("no expenses found")
        return
    category_totals={}
    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]
        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    for category, total in category_totals.items():
        print(category, ":", total)

#main
def main():
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Search Expense")
        print("4. Delete Expense")
        print("5. Update Expense")
        print("6. Calculate Total Expenses")
        print("7. Category Wise Expenses")
        print("8. Exit")
        
        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            search_expense()

        elif choice == "4":
            delete_expense()

        elif choice == "5":
            update_expense()

        elif choice == "6":
            calcualte_total_expenses()

        elif choice == "7":
            category_wise_expenses()

        elif choice == "8":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Try again.")
if __name__ == "__main__":
    main()


















    

