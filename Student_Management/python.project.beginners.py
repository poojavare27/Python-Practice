#Rolling dice guessing

# import random

# while True:
#     choice = input("Rolling dice? (y/n): ").lower()
#     if choice == "y":
#         dice1 = random.randint(1, 6)
#         dice2 = random.randint(1, 6)
#         print(f"({dice1}, {dice2})")
#     elif choice == "n":
#         print("thank you for playing")
#         break
#     else:
#         print("invalid option")


#Number gueesing game



# import random

# number_to_guess = random.randint(1,1000)

# while True:
#     try:
#         guess = int(input("Enter your guess number: "))
#         if guess < number_to_guess:
#             print("Too Low!")
#         elif guess > number_to_guess:
#             print("Too High!")
#         else:
#             print("Congratulation you guess number right")
#             break
#     except ValueError:
#         print("Please enter valid number!")


#rock_paper_scissor

# import random


# emojis = {'r' : '🛘', 's' : '✂️' , 'p' : '📃' }
# choices = ["r","p","s"]

# while True:
#     user_choice = input("Rock , paper , or scissors? (r/p/s):  ").lower()
#     if user_choice not in choices:
#         print("invalid choice!")
#         continue

#     computer_choice = random.choice(choices)
#     print(f"you chose {emojis[user_choice]}") 
#     print(f"computer chose {emojis[computer_choice]}")

#     if user_choice == computer_choice:
#         print("Tie!")
#     elif (
#         (user_choice == "r" and computer_choice == "s") or 
#         (user_choice == "s" and computer_choice == "p") or 
#         (user_choice == "p" and computer_choice == "r" )) :
#         print("You win")
#     else:
#         print("You lose!")

#     should_continue = input("Continue ? (y/n): ").lower()
#     if should_continue == "n":
#         print("thak you for playing with us😊")
#         break

# import random

# emojis = {'r' : '🛘', 's' : '✂️' , 'p' : '📃' }
# choices = ["r","p","s"]

# while True:
#     user_choice = input("Rock,paper,scossors? (r/p/s): ").lower()
#     if user_choice not in choices:
#         print("Invalid choice!")

#     computer_choice = random.choice(choices)
#     print(f'you chose {emojis[user_choice]}')
#     print(f'computer chose {emojis[computer_choice]}')

#     if user_choice == computer_choice:
#         print("Tie!")
#     elif (
#        (user_choice == 'r' and computer_choice == 's' or
#         user_choice == 's' and computer_choice == 'p' or
#         user_choice == 'p' and computer_choice == 'r')
#     ):
#         print("You win!")
#     else:
#         print("you lose")
#     should_continue = input("continue? (y/n): ").lower()
#     if should_continue == "n":
#         print("thankyou for playing with me ")
#         break

        
# class Quiz:
#     def __init__(self):
#         self.score = 0
#         self.questions = [
#             {"question":"what is the capital of India?",
#             "options": ["mumbai","delhi","pune","chennai"],
#             "answer":"delhi"
#             },
#             {"question": "which languae are we learning?",
#              "options":["java","c++","python","html"],
#             "answer" :"python"
#             }
#         ]
#         self.total_questions = len(self.questions)

#     def display_questions(self):
#          for question in self.questions:
#             print(question["question"])

#             for option in question["options"]:
#                 print(option)
#     def check_answer(self,user_answer,correct_answer):
#         if user_answer.lower() == correct_answer.lower():
#             print("correct answer!")
#             self.score += 1
#         else:
#             print("wrong answer!")
#     def start_quiz(self):
#         #welcome message
#         print("="*40)
#         print("-----welcome to Quiz application-----")
#         print("="*40)
#         print("your quiz is starting now!")
#         print("all the best!\n")

#         for question in self.questions:
#             print("\n",question["question"])

#             for option in question["options"]:
#                 print(option)

#             user_answer = input("enter your answer:")

#             self.check_answer(user_answer,question["answer"])
#         #final result
#         print("\n" + "="*40)
#         print("-----Quiz ended-----")
#         print("="*40)




# quiz = Quiz()
# print("Score:", quiz.score)
# print("Total_questions:", quiz.total_questions)
# print("Question:", quiz.questions)

# quiz.display_questions()
# quiz.check_answer("Delhi","Delhi")
# quiz.check_answer("Mumbai","Delhi")

# quiz.start_quiz()
# print("Final score:", quiz.score)
# print("your final score:",quiz.score)
# print("total questions:", quiz.total_questions)


# 1. Student Class

# class Student:

#     def __init__(self, student_id, name, age, course, marks):
#         self.student_id = student_id
#         self.name = name
#         self.age = age
#         self.course = course
#         self.marks = marks

#     def __str__(self):
#         return f"""
# Student ID : {self.student_id}
# Name       : {self.name}
# Age        : {self.age}
# Course     : {self.course}
# Marks      : {self.marks}
# """


# # 2. StudentManager Class

# class StudentManager:

#     def __init__(self):
#         self.students = []

#     # Add Student
#     def add_student(self, student):
#         for s in self.students:
#             if s.student_id == student.student_id:
#                 print("Student ID already exists!")
#                 return

#         self.students.append(student)
#         print("Student added successfully!")

#     # View Students
#     def view_students(self):
#         if not self.students:
#             print("No students found!")
#         else:
#             for student in self.students:
#                 print(student)

#     # Search Student
#     def search_student(self, student_id):
#         if not self.students:
#             print("No students found!")
#         else:
#             for student in self.students:
#                 if student.student_id == student_id:
#                     print("Student found!")
#                     print(student)
#                     return

#             print("Student not found!")

#     # Delete Student
#     def delete_student(self, student_id):
#         if not self.students:
#             print("No students found!")
#         else:
#             for student in self.students:
#                 if student.student_id == student_id:
#                     self.students.remove(student)
#                     print("Student deleted successfully!")
#                     return

#             print("Student not found!")

#     # Update Student
#     def update_student(self, student_id):
#         if not self.students:
#             print("No students found!")
#         else:
#             for student in self.students:
#                 if student.student_id == student_id:
#                     new_course = input("Enter new course: ")
#                     student.course = new_course
#                     print("Student updated successfully!")
#                     return

#             print("Student not found!")

#     # Calculate Average
#     def calculate_average(self):
#         if not self.students:
#             print("No students found!")
#         else:
#             total = 0

#             for student in self.students:
#                 total += student.marks

#             average = total / len(self.students)
#             print("Average marks:", average)


# # 3. Display Menu Function

# def display_menu():
#     print("\n===== STUDENT MANAGEMENT SYSTEM =====")
#     print("1. Add Student")
#     print("2. View Students")
#     print("3. Search Student")
#     print("4. Update Student")
#     print("5. Delete Student")
#     print("6. Calculate Average")
#     print("7. Exit")


# # 4. Main Function

# def main():

#     manager = StudentManager()

#     while True:

#         display_menu()

#         choice = input("Enter your choice: ")

#         if choice == "1":

#             student_id = int(input("Enter Student ID: "))
#             name = input("Enter Name: ")
#             age = int(input("Enter Age: "))
#             course = input("Enter Course: ")
#             marks = float(input("Enter Marks: "))

#             student = Student(student_id, name, age, course, marks)

#             manager.add_student(student)

#         elif choice == "2":
#             manager.view_students()

#         elif choice == "3":
#             student_id = int(input("Enter Student ID: "))
#             manager.search_student(student_id)

#         elif choice == "4":
#             student_id = int(input("Enter Student ID: "))
#             manager.update_student(student_id)

#         elif choice == "5":
#             student_id = int(input("Enter Student ID: "))
#             manager.delete_student(student_id)

#         elif choice == "6":
#             manager.calculate_average()

#         elif choice == "7":
#             print("Thank you for using Student Management System!")
#             break

#         else:
#             print("Invalid choice! Please try again.")

import json
from pathlib import Path
from typing import Optional
from pydantic import BaseModel,Field,ValidationError


#1.pydantic model
class Product(BaseModel):
    product_id : int
    product_name : str = Field(min_length =2)
    category : str
    price :float = Field(gt=0)
    quantity : int = Field(ge=0)


#2. grocery store class

class GroceryStore:

    def __init__(self):
        self.products: dict[int,Product] ={}
        self.cart : dict [int,int] = {}
        self.filename = Path("products.json")
        self.load_products()

    #3.Add product

    def add_product(self):
        try:
            product = Product(
                product_id = int(input("enter Product ID: ")),
                product_name = input("enter Product Name: "),
                category = input("enter Category: "),
                price = float(input("enter Price: ")),
                quantity = int(input("enter Quantity: "))
            )
            if product.product_id in self.products:
                print("Product ID already exists")
                return
            self.products[product.product_id]=product
            self.save_products()
            print("Product added successfully")
        except (ValueError,ValidationError) as error:
            print("Invalid product details: " , error)
    
    #4.view all products

    def view_products(self):

        if not self.products:
            print("No products avaialable")
            return

        print("\n-------Product List--------")

        for product in self.products.values():

            print(f"""
            Product ID : {product.product_id}
            Product Name : {product.product_name}
            Category : {product.category}
            Price : Rs.{product.price}
            Quantity : {product.quantity}
            -----------------------------
            """)
        
    #5. search product

    def search_product(self):
        try: 
            product_id = int(input("enter Product ID: "))
            product = self.products.get(product_id)

            if product:
                print(product)
            else:
                print("Product not found!")
        except ValueError :
            print("Please enter a valid Product ID!")
   
    # 6. update_product(self):

    def update_product(self):
        try:
            product_id = int(input("enter Prodcut ID: "))
            product = self.products.get(product_id)

            if not product:
                print("Product not found!")
                return
            new_price = float(input("enter new price: "))
            new_quantity = int(input("enter new quantity: "))

            updated_product = product.model_copy(
                update = {
                    "price" : new_price,
                    "quantity" : new_quantity
                }
            )

            #revalidate update data

            updated_product = Product.model_validate(
                updated_product.model_dump()
            )

            self.products[product_id] = updated_product
            self.save_products()
            print("Product updated successfully!")

        except (ValueError,ValidationError) as error:
            print("Invalid input: ",error)

    #7. delete product

    def delete_product(self):
        try:
            product_id = int(input("enter Prodcut ID: "))
            if product_id in self.products:
                del self.products[product_id]
                self.cart.pop(product_id,None)
                self.save_products()
                print("Product deleted successfully!")
            else:
                print("Product not found!")
        
        except ValueError:
            print("Invalid Product ID!")

    #8. add product to cart

    def add_to_cart(self):
        try:
            product_id = int(input("enter Product ID: "))
            quantity = int(input("enter quantity "))

            product = self.products.get(product_id)

            if not product:
                print("Product not found!")
                return
            if quantity <=0:
                print("Quantity must be greater than zero!")
                return
            current_cart_quantity = self.cart.get(product_id,0)
            if current_cart_quantity + quantity > product.quantity:
                print("Insufficient stock!")
                return
            self.cart[product_id] = current_cart_quantity + quantity
            print("product added to cart")
        
        except ValueError:
            print("Please enter valid values")

    # 9. View cart

    def view_cart(self):
        
        if not self.cart:
            print("your cart is empty!")
            return
        
        print("\n-----------Your Cart----------")

        total = 0

        for product_id ,quantity in self.cart.items():
            product = self.products[product_id]
            subtotal = product.price * quantity
            total += subtotal

            print(
                f"{product.product_name} |"
                f"Quantity: {quantity} | "
                f"Subtotal: Rs.{subtotal:.2f}"
            )
        print("---------------------------")
        print(f"Total Amount:Rs.{total:.2f}")

    #10.generate bill 
     
    def generate_bill(self):

        if not self.cart:
            print("Your cart is empty!")
            return
        
        print("\n----------Final Bill--------")
        
        total = 0

        for product_id, quantity in self.cart.items():
            product = self.products[product_id]
            subtotal = product.price * quantity
            total += subtotal
            print(
                f"{product.product_name}"
                f'x{quantity} = Rs. {subtotal:.2f}')
            print("------------------------------")
            print(f"grand total : Rs.{total:.2f}")

        #reduce inventory after purches
        for product_id,quantity in self.cart.items():
            self.products[product_id].quantity -= quantity
        
        self.cart.clear()
        self.save_products()
        print("Thank you for shopping")


# 11. save products to json

    def save_products(self):
        data = [
            product.model_dump()
            for product in self.products.values()
            ]
        with self.filename.open("w",encoding="utf-8") as file:
            json.dump(data,file,indent=4)

#12. load products from json

    def load_products(self):
        if not self.filename.exists():
            return
        try:
            with self.filename.open("r",encoding="utf-8") as file:
                data = json.load(file)

            for item in data:
                product = Product.model_validate(item)
                self.products[product.product_id] = product
        except (OSError, json.JSONDecodeError, ValidationError) as error:
            print("Could not load product data:", error)            

#13. main funcation

def main():
    store = GroceryStore()
    while True:

        print("""
        ================================
        GROCERY STORE MANAGEMENT SYSTEM
        ================================
        

        1. Add Product
        2. View Products
        3. Search Product
        4. Update Product
        5. Delete Product
        6. Add to Cart
        7. View Cart
        8. Generate Bill
        9. Exit

        =================================
        """)

        try:
            choice = int(input("enter your choice: "))
            
            if choice == 1:
                store.add_product()

            elif choice == 2:
                store.view_products()

            elif choice == 3:
                store.search_product()

            elif choice == 4:
                store.update_product()

            elif choice == 5:
                store.delete_product()

            elif choice == 6:
                store.add_to_cart()

            elif choice == 7:
                store.view_cart()

            elif choice == 8:
                store.generate_bill()

            elif choice == 9:
                print("Thank you! Visit again.")
                break

            else:
                print("Invalid choice! Please select 1-9.")

        except ValueError:
            print("Please enter a valid number!")


# ==========================================
# 14. PROGRAM EXECUTION
# ==========================================

if __name__ == "__main__":
    main()


















# product1 = Product(
#     product_id = 101,
#     product_name = "Rice",
#     category = "Grains",
#     price = 60,
#     quantity = 1
# )

# print(product1)
# print(product1.product_id)
# print(product1.product_name)
# print(product1.category)
# print(product1.price)
# print(product1.quantity)

# product2 = Product(
#     product_id="102",
#     product_name="Sugar",
#     category="Grocery",
#     price="45",
#     quantity="20"
# )

# print(product2)
# print(type(product2.product_id))
# print(type(product2.price))


# from pydantic import ValidationError

# class Product(BaseModel):
#     product_id : int
#     product_name : str = Field(min_lenght =2)
#     category : str
#     price :float = Field(gt=0)
#     quantity : int = Field(ge=0)

# try:
#     product3 = Product(
#     product_id="ABC",
#     product_name="Oil",
#     category="Grocery",
#     price=50,
#     quantity=10)
#     print(product1)
# except ValidationError as e:
#     print("Product validation failed")
#     print(e)





