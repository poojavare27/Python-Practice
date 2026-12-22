# from pydantic import BaseModel

# class User(BaseModel):
#     name : str
#     age : int
#     email: str

# user = User(
#     name = "Pooja",
#     age = "27",
#     email = "pooja@example.com"
# )

# print(user)
# print(type(user.age))

# print("="*100)

# # from pydantic import BaseModel

# # class User(BaseModel):
# #     name : str
# #     age : int

# # user = User(
# #     name = "Pooja",
# #     age = "hello"
# # )
# # print(user)
# # print(type(user.age))
# print("="*100)


# # Type hint

# name: str = "pooja"
# age: int = 27
# salary: float = 25000.20
# is_active: bool = True

# print(name,age,salary,is_active)

# print("="*100)

# #type hints in pydantic

# from pydantic import BaseModel

# class Student(BaseModel):
#     name : str
#     age : int
#     marks: float
#     is_passed :bool

# student = Student(
#     name = " Pooja",
#     age = "27",
#     marks= "25.2",
#     is_passed = 1
# )
# print(student)

# print("="*100)

# #List type hint

# class Student(BaseModel):
#     subjects: list[str]

# student = Student(subjects= ["python","sql","pydantic"])
# print(student.subjects)

# print("="*100)

# #Dictionary type hint

# class Student(BaseModel):
#     details : dict[str,int]

# student = Student(details={"age":27,"marks":90,})
# print(student.details)

# print("="*60)

# #details with str and int 

# class Student(BaseModel):
#     details : dict[str,int|str]

# student = Student(details={"age":27,"marks":90,"city":"pune"})
# print(student.details)

# print("="*60)

# #detail with any measn any dattype we can use in detail
# from pydantic import BaseModel
# from typing import Any

# class Student(BaseModel):
#     details : dict[str,Any]

# student = Student(details={"name":"pooja","marks":90,"salary":25.2,"is_passed": True})
# print(student.details)

# print("="*100)

# # optional and nullable fields

# from pydantic import BaseModel
# class Student(BaseModel):
#     name : str
#     age : int | None = None 

# student = Student(name="pooja")
# print(student.age)

# print("="*100)

# #Literal in pydantic

# from typing import Literal
# from pydantic import BaseModel

# class Employee(BaseModel):
#     role:Literal["developer","analyst","manager"]

# employee = Employee(role="analyst")

# print(employee)

# print("="*60)

# #Literal with different data types
# #Literal is not limited to strings. 
# #You can use integers, booleans, and other supported literal values.


# from typing import Literal
# from pydantic import BaseModel

# class Product(BaseModel):
#     rating:Literal[1,2,3,4,5]

# product = Product(rating=2)
# print(product.rating)

# print("="*60)

# class Account(BaseModel):
#     status:Literal[True,False]

# account = Account(status=True)

# print(account.status)

# print("="*60)

# #Literal in multiple values

# from typing import Literal
# from pydantic import BaseModel

# class Account(BaseModel):
#     status: Literal["active","inactive","pending"]

# account1=Account(status= "active")
# account2=Account(status= "inactive")
# account3=Account(status= "pending")


# print(account1.status)
# print(account2.status)
# print(account3.status)

# print("="*60)

# #Literal in multiple datatypes

# from pydantic import BaseModel
# from typing import Literal

# class Student(BaseModel):
#     result: Literal["Pass", "Fail", 1, 0, True, False, 10.2 , 13.2]

# student1 = Student(result="Pass")
# student2 = Student(result=1)
# student3 = Student(result=True)
# student4 = Student(result=10.2)

# print(student1.result)
# print(student2.result)
# print(student3.result)
# print(student4.result)

# print("="*60)

# #Literal in multiple fields

# from typing import Literal
# from pydantic import BaseModel

# class Order(BaseModel):
#     order_id: int
#     customer_name: str
#     status: Literal ["pending","shipped","delivered"]

# order = Order(order_id=101,customer_name="pooja",status="shipped")


# print(order)

# print("="*60)
# #Literal with default values

# class Order(BaseModel):
#     status: Literal["pending", "shipped", "delivered"] = "pending"
# order = Order()

# print(order.status)

# print("="*100)

# #Handling errors using try-except

# from pydantic import BaseModel,ValidationError

# class Student(BaseModel):
#     name : str
#     marks: int
# try:
#     student = Student(name="pooja",marks="abc")
#     print(student)
# except ValidationError as error:
#     print("Invalid student data")
#     print(error)

# print("="*100)

# #strict validation

# from pydantic import BaseModel,ValidationError
# from pydantic import BaseModel, ConfigDict

# class Student(BaseModel):
#     age : int
# student = Student(age = "27")
# print(student.age)


# from pydantic import BaseModel, ConfigDict

# class Student(BaseModel):
#     model_config = ConfigDict(strcit = True)
#     age : int 

# student=Student(age = "27")
# print(student.age)

# #Required Fields

# # class Employee(BaseModel):
# #     name: str
# #     age: int
# # employee = Employee(name="Pooja")

# print("="*100)

# #default value 
# class Employee(BaseModel):
#     name: str
#     age: int = 37

# employee = Employee(name="Pooja")

# print(employee.age)

# #nullable field
# #A nullable field means that the field can contain None.

# class Employee(BaseModel):
#     name: str
#     age: int | None

# employee = Employee(name="pooja",age = 23)

# print(employee.name)
# print(employee.age)

# from pydantic import BaseModel

# class Employee(BaseModel):
#     name: str
#     age: int | None = None


# employee = Employee(name="Pooja", age=23)

# print(employee.name)
# print(employee.age)



# print("=" * 100)

# from pydantic import BaseModel


# class Student(BaseModel):
#     name: str
#     age: int


# student = Student(name="pooja", age=27)

# print(student)


# # print("=" * 100)

# # from pydantic import BaseModel


# # class Student(BaseModel):
# #     name: str
# #     age: int


# # student = Student(name="pooja")

# # print(student)

# print("=" * 100)

# from pydantic import BaseModel


# class Student(BaseModel):
#     name: str | None
#     age: int


# student = Student(name= None, age=27)

# print(student)


# # print("=" * 100)

# # from pydantic import BaseModel


# # class Student(BaseModel):
# #     name: str 
# #     age: int 


# # student = Student(name= None, age= None)

# # print(student)


# print("=" * 100)

# from pydantic import BaseModel


# class Student(BaseModel):
#     name: str 
#     age: int = 27


# student = Student(name= "pooja")

# print(student)


# # class Student(BaseModel):
# #     name:str
# #     email:str | None = None

# # student1 = Student(name="pooja")

# # student2 = Student(name="pooja",email= None)
# # student3 = Student(
# #     name="Pooja",
# #     email="pooja@example.com"
# # )

# # print("=" * 100)

# # from pydantic import BaseModel

# # class Student(BaseModel):
# #     age: int = "hello"
# #     name: str 

# # student = Student(name= "pooja")

# # print(student)

# # print("=" * 100)

# # from pydantic import BaseModel

# # class Student(BaseModel):
# #     age: int 
# #     name: str 

# # student = Student(name= "pooja",age = 27)

# # print(student)


# # print("=" * 100)

# # from pydantic import BaseModel,Field

# # class Student(BaseModel):
# #     age: int = Field(
# #         default="hello",
# #         validate_default= True)
# #     name: str 

# # student = Student(name= "pooja",)

# # print(student)

# # print("=" * 100)

# # from pydantic import BaseModel, ConfigDict

# # class Student(BaseModel):
# #     model_config = ConfigDict(
# #         validate_default= True
# #     )
# #     age: int = "27"
# #     name: str
# #     student = Student(name= "pooja")
# #     print(student)


# print("=" * 100)




# from datetime import datetime
# from pydantic import BaseModel, Field

# class Record(BaseModel):
#     created_at: datetime = Field(
#         default_factory=datetime.now
#     )

# record = Record()

# print(record.created_at)
# print(type(record.created_at))

# #  Field ---- numerical constrain 

# # class Student(BaseModel):
# #     age: int = Field(
# #         ge=18,
# #         le=60,
# #         description= "student age"
# #     )

# print("=" * 100)

# from typing import Literal
# from pydantic import BaseModel

# class User(BaseModel):
#     role: Literal["admin","user","guest"]


# user = User(role = "admin")

# print(user)

# print("=" * 100)

# from enum import Enum

# class Role(Enum):
#     ADMIN = "admin"
#     USER = "user"
#     GUEST = "guest"

# role = Role("admin")

# print("Role:", role)
# print("Name:", role.name)
# print("Value:", role.value)

# print("=" * 100)

# #Nested models and complex data
# from pydantic import BaseModel

# class Address(BaseModel):
#     city : str
#     country : str

# class Student(BaseModel):
#     name : str
#     address: Address

# student = Student(
#     name = "pooja",
#     address = {
#         "city" : "pune",
#         "country" : "India"
#     }
# )

# print(student.address.city)

# print("=" * 100)

# #List of nested models

# from pydantic import BaseModel,Field


# class Subject(BaseModel):
#     name: str
#     marks : int = Field(ge=0,le=200)

# class Student(BaseModel):
#     name : str
#     subjects : list[Subject]

# student = Student(
#     name = "pooja",
#     subjects = [
#         Subject(name = "python"  , marks =  90),
#         Subject(name = "SQL"  , marks =  100),
#         Subject(name = "paydantic"  , marks =  101)
#     ]
# )

# print(student)

# print("=" * 100)

# from pydantic import BaseModel,Field


# class Subject(BaseModel):
#     name: str
#     marks : int = Field(ge=0,le=200)

# class Student(BaseModel):
#     name : str
#     subjects : list[Subject]

# student = Student(
#     name = "pooja",
#     subjects = [
#         Subject(name = "python"  , marks =  90),
#         Subject(name = "SQL"  , marks =  100),
#         Subject(name = "paydantic"  , marks =  101)
#     ]
# )

# print(student.name)
# print(student.subjects)
# print(student.subjects[0])
# print(student.subjects[0].name)
# print(student.subjects[0].marks)



# print("=" * 100)

# from pydantic import BaseModel,Field


# class Subject(BaseModel):
#     name: str
#     marks : int = Field(ge=0,le=200)

# class Student(BaseModel):
#     name : str
#     subjects : list[Subject]

# student = Student(
#     name="Pooja",
#     subjects=[
#         {"name": "Python", "marks": 90},
#         {"name": "SQL", "marks": 85},
#         {"name": "Pydantic", "marks": 95}
#     ]
# )

# print(student)


# print("=" * 100)

# from pydantic import BaseModel, field_validator


# class User(BaseModel):
#     username: str

#     @field_validator("username")
#     @classmethod
#     def validate_username(cls, value):
#         if not value.islower():
#             raise ValueError(
#                 "Username must be lowercase"
#             )

#         return value

#     print("=" * 200)

# ##Q1.
# raw_records = [
#     {"name": "  ram patil  ", "score": 82},
#     {"name": "SHYAM JOSHI ", "score": 45},
#     {"name": "  geeta rao", "score": 91},
#     {"name": "arjun ", "score": 59},
# ]
# passed_students= [
#     {
#         "name":student["name"].strip().title(),
#         "score":student["score"]
#     }
#     for student in raw_records

#     if student["score"] >=60
# ]

# def average_scrore(records : list[dict]) -> float:
#     try:
#         total = sum(student["score"] for student in records)
#         average  = total / len(records)
#         return average

#     except ZeroDivisionError:
#         return 0.0

# print(passed_students)
# print(average_scrore(passed_students))
# print(average_scrore([]))


# #Q4....
# from enum import StrEnum
# from typing import Literal

# class Loglevel(StrEnum):
#     INFO = "info"
#     WARNING = "warning"
#     ERROR = "error"

# def format_metric(
#         name:str,
#         value: int|float,
#         unit : str |None = None
# )-> str:

#     if unit is None:
#         return f"{name} = {value}"
#     else:
#         return f"{name} = {value} {unit}"

#     def log_alert(
#             message:str,
#             priority :Literal ["low", "medium", "high"],
#             level : Loglevel = Loglevel.INFO
#     )-> str:

#              return f"[{level}] [{priority.upper()}] {message}"

#     def count_labels(labels:list[str]) -> dict [str, int]:

#         frequency = {}
#         for label in labels:
#             frequency[label] = frequency.get(label, 0) +1

#             return frequency

#         print(format_metric("accuracy", 0.94))
# print(format_metric("latency", 120, "ms"))
# print(log_alert("Server is running slowly", "high", Loglevel.WARNING))
# print(count_labels(["Python", "SQL", "Python", "Java", "SQL", "Python"]))

# print(format_metric("accuracy", "not_a_number"))
# print(log_alert("System issue", "critical"))


# #Q2..


# class BankAccount:

    
#     def __init__(self, owner: str, balance: float = 0.0):

#         if balance < 0:
#             raise ValueError("Initial balance cannot be negative")

#         self.owner = owner
#         self.balance = balance

    
#     def deposit(self, amount: float) -> float:

#         if amount <= 0:
#             raise ValueError("Deposit amount must be positive")

#         self.balance += amount

#         return self.balance

    
#     def withdraw(self, amount: float) -> float:

#         if amount <= 0:
#             raise ValueError("Withdrawal amount must be positive")

#         if amount > self.balance:
#             raise ValueError("Insufficient funds")

#         self.balance -= amount

#         return self.balance

    
#     def __str__(self) -> str:

#         return f"BankAccount(owner='{self.owner}', balance={self.balance:.2f})"

# account = BankAccount("Ram", 1000.0)
# account.deposit(500.0)
# account.withdraw(300.0)
# print(account)

# try:
#     account.withdraw(5000.0)

# except ValueError as e:
#     print("Withdrawal Error:", e)


# try:
#     account.deposit(-100.0)

# except ValueError as e:
#     print("Deposit Error:", e)



# #Q3...

# class BaseProcessor:

#     def __init__(self, name: str):
#         self.name = name

#     def process(self, text: str):
#         raise NotImplementedError("Subclasses must implement process()")


# class TextCleaner(BaseProcessor):

#     def process(self, text: str) -> str:

#         return text.strip().lower()


# class WordCounter(BaseProcessor):

#     def process(self, text: str) -> int:

#         cleaned_text = text.strip().lower()

#         return len(cleaned_text.split())



# cleaner = TextCleaner("Text Cleaner")
# counter = WordCounter("Word Counter")

# processors = [cleaner, counter]
# sample = "   Hello AI Engineers   "
# for p in processors:

#     print(f"{p.name} -> {p.process(sample)}")



# #Q5.....

# from pydantic import BaseModel, ValidationError


# class Product(BaseModel):

#     product_id: int
#     name: str
#     price: float
#     in_stock: bool


# product_data = {
#     "product_id": "50",
#     "name": "Mechanical Keyboard",
#     "price": "199.99",
#     "in_stock": "yes"
# }

# product = Product.model_validate(product_data)

# print("VALID PRODUCT:")
# print(product)


# print("\nATTRIBUTE TYPES:")

# print(type(product.product_id))
# print(type(product.name))
# print(type(product.price))
# print(type(product.in_stock))




# broken_data = {
#     "product_id": 12.7,
#     "name": 101,
#     "in_stock": "yes"
# }


# print("\nVALIDATION ERRORS:")

# try:

#     product = Product.model_validate(broken_data)

# except ValidationError as e:

#     print("Total Errors:", e.error_count())

#     for err in e.errors():

#         print("Location:", err["loc"])
#         print("Error Type:", err["type"])
#         print("Message:", err["msg"])
#         print("--------------------")



# #Q6......


# from pydantic import BaseModel, Field, ValidationError
# from uuid import UUID, uuid4
# from datetime import datetime, timezone


# class ExperimentLog(BaseModel):

#     run_id: UUID = Field(default_factory=uuid4)

#     created_at: datetime = Field(
#         default_factory=lambda: datetime.now(timezone.utc)
#     )

#     experiment_name: str

#     parent_run_id: str | None

#     learning_rate: float = 0.001

#     notes: str | None = None

#     tags: list[str] = Field(default_factory=list)




# log1 = ExperimentLog(
#     experiment_name="baseline_v1",
#     parent_run_id=None
# )

# log2 = ExperimentLog(
#     experiment_name="tuned_v2",
#     parent_run_id="run-001",
#     notes="Best run"
# )




# print("LOG 1:")
# print(log1)

# print("\nLOG 2:")
# print(log2)




# assert log1.run_id != log2.run_id

# print("\nUUIDs are different:", log1.run_id != log2.run_id)




# assert log1.tags is not log2.tags

# print("Tags lists are independent:", log1.tags is not log2.tags)



# print("\nLOG 1 Fields Set:")
# print(log1.model_fields_set)

# print("\nLOG 2 Fields Set:")
# print(log2.model_fields_set)




# print("\nTEST 1: Missing parent_run_id")

# try:

#     invalid_log = ExperimentLog(
#         experiment_name="test_experiment"
#     )

# except ValidationError as e:

#     print("Validation Error:")
#     print(e)



# print("\nTEST 2: learning_rate=None")

# try:

#     invalid_log = ExperimentLog(
#         experiment_name="test_experiment",
#         parent_run_id=None,
#         learning_rate=None
#     )

# except ValidationError as e:

#     print("Validation Error:")
#     print(e)



# #Q7.......


# from pydantic import BaseModel, Field, ValidationError

# class MLTrainingConfig(BaseModel):

#     epochs: int = Field(ge=1, le=500)

#     batch_size: int = Field(
#         gt=0,
#         le=256,
#         multiple_of=8,
#         default=32
#     )

#     learning_rate: float = Field(
#         gt=0.0,
#         lt=1.0,
#         allow_inf_nan=False
#     )

#     dropout: float = Field(
#         ge=0.0,
#         le=0.5,
#         allow_inf_nan=False,
#         default=0.1
#     )

# print("VALID CONFIGURATION")

# config = MLTrainingConfig(
#     epochs=1,
#     learning_rate=0.001,
#     dropout=0.0
# )

# print(config)



# print("\nTEST 1: Invalid Epochs")

# try:
#     MLTrainingConfig(
#         epochs=0,
#         learning_rate=0.001
#     )

# except ValidationError as e:
#     print(e)




# print("\nTEST 2: Invalid Batch Size")

# try:
#     MLTrainingConfig(
#         epochs=10,
#         batch_size=15,
#         learning_rate=0.001
#     )

# except ValidationError as e:
#     print(e)



# print("\nTEST 3: Invalid Learning Rate")

# try:
#     MLTrainingConfig(
#         epochs=10,
#         learning_rate=float("nan")
#     )

# except ValidationError as e:
#     print(e)



# print("\nTEST 4: Invalid Dropout")

# try:
#     MLTrainingConfig(
#         epochs=10,
#         learning_rate=0.001,
#         dropout=float("inf")
#     )

# except ValidationError as e:
#     print(e)


# #Q8........

# from typing import Annotated
# from pydantic import BaseModel, Field, StringConstraints, ValidationError

# CleanName = Annotated[
#     str,
#     StringConstraints(
#         strip_whitespace=True,
#         min_length=2
#     )
# ]

# CourseCode = Annotated[
#     str,
#     StringConstraints(
#         strip_whitespace=True,
#         to_upper=True,
#         pattern=r"^[A-Z]{2,4}-\d{3}$"
#     )
# ]


# Probability = Annotated[
#     float,
#     Field(
#         ge=0.0,
#         le=1.0,
#         allow_inf_nan=False
#     )
# ]




# class EvalSubmission(BaseModel):

#     student_name: CleanName

#     course_code: CourseCode

#     scores: list[Probability] = Field(
#         min_length=1,
#         max_length=5
#     )

#     embedding: list[float] = Field(
#         min_length=3,
#         max_length=3,
#         repr=False
#     )




# submission = EvalSubmission(
#     student_name="  ram patil  ",
#     course_code="  ml-204 ",
#     scores=[0.85, 0.92],
#     embedding=[0.1, -0.4, 0.7]
# )

# print("VALID SUBMISSION:")
# print(submission)



# print("\nCOURSE CODE CHECK:")
# print(submission.course_code == "ML-204")



# print("\nEMBEDDING CHECK:")
# print(submission.embedding)


# print("\nTEST 1: INVALID STUDENT NAME")

# try:

#     EvalSubmission(
#         student_name="   ",
#         course_code="AI-101",
#         scores=[0.85],
#         embedding=[0.1, 0.2, 0.3]
#     )

# except ValidationError as e:

#     print(e)


# print("\nTEST 2: INVALID SCORE")

# try:

#     EvalSubmission(
#         student_name="Ram Patil",
#         course_code="AI-101",
#         scores=[0.8, 1.25],
#         embedding=[0.1, 0.2, 0.3]
#     )

# except ValidationError as e:

#     for err in e.errors():

#         print("Location:", err["loc"])
#         print("Type:", err["type"])
#         print("Message:", err["msg"])


# #Q9..........


# from pydantic import (
#     BaseModel,
#     PastDate,
#     AwareDatetime,
#     ValidationError
# )

# from uuid import UUID
# from enum import StrEnum
# from typing import Literal


# class Department(StrEnum):

#     CS = "Computer Science"
#     AI = "Artificial Intelligence"
#     DS = "Data Science"



# class StudentEnrollment(BaseModel):

#     enrollment_id: UUID

#     student_name: str

#     dob: PastDate

#     department: Department

#     study_mode: Literal["online", "offline", "hybrid"]

#     enrolled_at: AwareDatetime


# student_data = {
#     "enrollment_id": "d15782d9-3d8f-4624-a88b-c8e836569df8",
#     "student_name": "Ram Patil",
#     "dob": "2001-08-15",
#     "department": "Artificial Intelligence",
#     "study_mode": "hybrid",
#     "enrolled_at": "2026-12-05T10:30:00+05:30"
# }


# enrollment = StudentEnrollment.model_validate(student_data)

# print("VALID STUDENT ENROLLMENT:")
# print(enrollment)


# print("\nATTRIBUTE TYPES:")

# print(type(enrollment.enrollment_id))

# print(type(enrollment.dob))



# print("\nDEPARTMENT CHECK:")

# print(enrollment.department == "Artificial Intelligence")


# broken_data = {
#     "enrollment_id": "d15782d9-3d8f-4624-a88b-c8e836569df8",
#     "student_name": "Ram Patil",
#     "dob": "2099-01-01",
#     "department": "Artificial Intelligence",
#     "study_mode": "weekend",
#     "enrolled_at": "2026-12-05T10:30:00"
# }


# print("\nVALIDATION ERRORS:")

# try:

#     StudentEnrollment.model_validate(broken_data)

# except ValidationError as e:

#     print("Total Errors:", e.error_count())

#     for err in e.errors():

#         print("\nLocation:", err["loc"])
#         print("Type:", err["type"])
#         print("Message:", err["msg"])


# #Q10..........


# from pydantic import (
#     BaseModel,
#     SecretStr,
#     HttpUrl,
#     ByteSize,
#     Json,
#     ValidationError
# )



# # #validate default value

# # # from pydantic import BaseModel , Field

# # # class Student(BaseModel):
# # #     age : int = Field(
# # #         default= "hello",
# # #         validate_default = True
# # #     )
# # # student = Student()


# # print("=="*50)
# # # from pydantic import BaseModel , ConfigDict

# # # class Student(BaseModel):
# # #     model_config = ConfigDict(
# # #         strict = True,
# # #         validate_default = True
# # #     )

# # #     age : int = 27

# # # student = Student()

# # # print(student)
# # # print(student.age)
# # # print(type(student.age))

# # print("=="*50)


# # from datetime import datetime
# # from pydantic import BaseModel, Field

# # class Record(BaseModel):
# #     created_at : datetime = Field(
# #         default_factory = datetime.now
# #     )

# # record = Record()

# # print(record)

# # print("=="*50)

# # from pydantic import BaseModel, Field

# # class Student(BaseModel):
# #     details: dict[str, str] = Field(
# #         default_factory=dict
# #     )

# # student1 = Student()

# # print("Student 1:")
# # print(student1)

# # student2 = Student(
# #     details = {

# # Answer: default provides a predefined value, whereas default_factory calls a function to generate a default value whenever a new model instance needs one.

# # Revision complete
# # Remember this simple formula:        "name": "pooja",
# #         "city":"pune"
# #     }
# # )

# # print("n\Student 2:")
# # print(student2)
# # print("n\Student Name:", student2.details["name"])
# # student2.details["course"] = "Data Science"
# # print(student2)


# print("=="*50)

# # from pydantic import BaseModel

# # class Address(BaseModel):
# #     city : str
# #     country : str

# # class Student(BaseModel):
# #     name: str
# #     address: Address

# # student = Student(
# #     name = "pooja",
# #     address = {
# #         "city":"pune",
# #         "country": "India"
# #     }
# # )

# # print(student.address.city)
# # print(student)
# # print(student.name)

# # from pydantic import BaseModel, field_validator

# # class Student(BaseModel):

# #     name: str
# #     age: int

# #     @field_validator("age")
# #     @classmethod
# #     def validate_age(cls, value):

# #         if value < 18:
# #             raise ValueError("Age must be 18 or above")

# #         return value


# # student = Student(name="Pooja", age=5)

# # print(student)

# # field validator

# from pydantic import BaseModel,field_validator

# class Student(BaseModel):
#     age : int

#     @field_validator("age")
#     @classmethod
#     def validate_age(cls,value):
#         if value < 18:
#             raise ValueError("age must be 18 or above")

#         return value

# student = Student( age = 25)
# print(student)

# print("=="*100)

# from pydantic import BaseModel,field_validator

# class Student(BaseModel):
#     age : int

#     @field_validator("age", mode="after")
#     @classmethod
#     def validate_age(cls, value):
#         if value < 18:
#             raise ValueError("Invalid age")
#         return value

# student = Student( age = 15)
# print(student)

# print("=="*100)

# from pydantic import BaseModel,field_validator

# class Student(BaseModel):
#     age : int

#     @field_validator("age", mode="before")
#     @classmethod
#     def validate_age(cls, value):
#         return value.strip()

# student = Student( age = 15)
# print(student)

# from pydantic import BaseModel, field_validator

# class Student(BaseModel):

#     age: int

#     @field_validator("age")
#     @classmethod
#     def validate_age(cls, value):
#         if value < 18:
#             raise ValueError("Age must be 18 or above")

#         return value
# print("Program executed successfully!")

# from pydantic import BaseModel, field_validator

# class Student(BaseModel):

#     name: str
#     age: int

#     @field_validator("age")
#     @classmethod
#     def validate_age(cls, value):

#         if value < 18:
#             raise ValueError("Age must be 18 or above")

#         return value


# student = Student(name="Pooja", age=15)

# print(student)

# print("="*100)
# from pydantic import BaseModel,field_validator
# class Student(BaseModel):
#     age : int

#     @field_validator("age")
#     @classmethod
#     def validate_age(cls,value):
#         if value < 18 :
#             raise ValueError("Age must be 18 or above")

#         return value
# student = Student(age=35)
# print(student)

# print("="*100)

# from pydantic import BaseModel,field_validator
# class Student(BaseModel):
#     age : int

#     @field_validator("age",mode = "after")
#     @classmethod
#     def validate_age(cls, value):
#         print("validator value:",value)
#         print("data type:", type(value))

#         if value < 18:
#             raise ValueError("age must be 18 or above")

#         return value
# student = Student(age = "25")
# print(student)

#before validator

# print("="*100)

# from pydantic import BaseModel ,field_validator

# class Student(BaseModel):
#     name : str
#     @field_validator("name",mode="before")
#     @classmethod
#     def validate_name(cls,value):
#         print("before:",value)
#         return value.strip()
    
# student = Student(name= "  pooja   ")
# print(student)

# print("="*100)

#plain validator

# from pydantic import BaseModel,field_validator
# class Student(BaseModel):
#     age : int
#     @field_validator("age",mode ="plain")
#     @classmethod
#     def validate_age(cls,value):
#         print("plain value:",value)
#         return value

# student = Student(age = "pooja")

# print(student)

# print("="*100)

# from pydantic import BaseModel, field_validator
# class Student(BaseModel):
#     age : int

#     @field_validator("age", mode = "wrap")
#     @classmethod
#     def validate_age(cls,value,handler):
#         print("before validation:", value)
#         print("Original type:", type(value))
#         result = handler(value)
#         print("After validation:", result)
#         print("Validated type:", type(result))

#         return result
# student = Student(age = "25")
# print(student)
#print("="*100)

# from pydantic import BaseModel,field_validator
# class Student(BaseModel):
#     age : int
#     marks : float
#     @field_validator("age","marks")
#     @classmethod
#     def check_positive(cls,value):
#         if value <= 0:
#             raise ValueError("value must be positive")
#         return value
# student = Student(age =25 , marks = 90)
# print(student)


#print("="*100)

# from pydantic import BaseModel,field_validator,ValidationInfo
# class Student(BaseModel):
#     name : str
#     age : int
#     marks : int

#     @field_validator("marks")
#     @classmethod
#     def validate_makrs(cls,value,info:ValidationInfo):

#         age = info.data.get("age")

#         if age is not None and age < 18 and value < 35:
#             raise ValueError("marks must be at least 35")
#         return value
# student = Student(
#     name = "pooja",
#     age = 17,
#     marks = 40
# )

# print(student)

# print("="*100)

# from pydantic import BaseModel,ConfigDict,field_validator
# class Student(BaseModel):
#     model_config = ConfigDict(
#         validate_default = True
#     )

#     age : int = 15
#     @field_validator("age")
#     @classmethod
#     def validate_age(cls, value):
#         if value < 18:
#             raise ValueError("age msut be  18 or above")
#         return value
# student = Student()
# print(student)

# print("="*100)

# from pydantic import BaseModel,model_validator
# class registerUser(BaseModel):
#     password : int
#     confirm_password  : int
#     @model_validator(mode = "after")
#     def check_password(self):
#         if self.password != self.confirm_password:
#             raise ValueError(
#                 "pass do not match"
#             )
#         return self
# a = registerUser(password=123,confirm_password=123)
# print(a)

# print("="*100)

# from pydantic import BaseModel,ValidationError
# class Student(BaseModel):
#     age : int

# try:
#     student = Student(age = "hello")
# except ValidationError as error:
#     print(error.errors())


# print("="*100)

# from pydantic import BaseModel

# class Student(BaseModel):
#     name : str
#     age : int

# student = Student (name = "pooja",age = 27)

# data = student.model_dump()

# print(data)


# print("="*100)

# from pydantic import BaseModel

# class Student(BaseModel):
#     name : str
#     age : int

# student = Student (name = "pooja",age = 27)

# json_data = student.model_dump_json()

# print(json_data)

# print("="*100)

# from pydantic import BaseModel

# data = {
#     "name": "Pooja",
#     "age": 27
# }

# student = Student.model_validate(data)
# print(student)

# print("="*200)



# from pydantic import BaseModel


# class Student(BaseModel):
#     name: str
#     age: int
#     city: str


# # Step 1: Create original object
# student = Student(
#     name="Pooja",
#     age=27,
#     city="Pune"
# )

# print("Original Student:")
# print(student)


# # Step 2: Create a normal copy
# student1 = student.model_copy()

# print("\nNormal Copy:")
# print(student1)


# # Step 3: Create a copy with updated values
# student2 = student.model_copy(
#     update={"age": 28, "city": "Mumbai"}
# )

# print("\nUpdated Copy:")
# print(student2)


# # Step 4: Create a deep copy
# student3 = student.model_copy(deep=True)

# print("\nDeep Copy:")
# print(student3)


# # Step 5: Compare objects
# print("\nAre student and student1 same object?")
# print(student is student1)

# print("\nAre their values equal?")
# print(student == student1)


# # Step 6: Print original object
# print("\nOriginal Student remains unchanged:")
# print(student)

# print("-"*200)

# from pydantic import BaseModel ,ConfigDict
# class Student(BaseModel):
#     model_config = ConfigDict(
#         extra = "forbid"
#     )

#     name :str
#     age : int

# student = Student(
#     name = "pooja",
#     age =27,
#     city = "pune"
# )
# print(student)

# print("-"*100)

# from pydantic import BaseModel ,ConfigDict
# class Student(BaseModel):
#     model_config = ConfigDict(
#         strict = True
#     )

#     age : int

# student = Student(age = "27")
# print(student)

# print("-"*100)

# from pydantic import BaseModel,ConfigDict

# class Student(BaseModel):
#     model_config = ConfigDict(
#         frozen = True
#     )

#     name : str
#     age : int
# student = Student(name = "Pooja", age = 27)
# student.age = 30
# print(student)/

# from pydantic import BaseModel, ConfigDict, Field

# class Student(BaseModel):

#     model_config = ConfigDict(
#         validate_by_name=True
#     )

#     student_name: str = Field(alias="name")

# student = Student(name="Pooja")

# print(student)

# print("-"*100)

# from pydantic import BaseModel,ConfigDict,Field
# class Student(BaseModel):
#     model_config = ConfigDict(
#         validate_assignment= True
#     )

#     name : str
#     age : int = Field (ge =18 , le=60)

# student  = Student(name = "pooja", age=27)
# print(student)
# student.age = 20
# print(student)
# try:
#     student.age =15
# except Exception as error:
#     print(error.json())

# print("-"*100)

# from pydantic import BaseModel , Field

# class Student(BaseModel):
#     name: str = Field(alias = "student_name")
#     age: int = Field(alias = "student_age")
#     email: str = Field(alias = "student_email")
# student = Student(
#     student_name="pooja",
#     student_age =27,
#     student_email = "pooja@example.com"
# )
# print(student.name)
# print(student.age)
# print(student.email)

# print("-"*100)

# from pydantic import BaseModel, Field ,ConfigDict

# class Student(BaseModel):
#     model_config =ConfigDict(
#         populate_by_name= True
#     )

#     name:str = Field(alias = "student_name")

# student1 = Student(student_name="pooja")
# student2 = Student(name="rahul")

# print(student1.name)
# print(student2.name)

# print("-"*100)

# from pydantic import BaseModel,ConfigDict
# from pydantic.alias_generators import to_camel

# class Student(BaseModel):
#     model_config = ConfigDict(
#         alias_generator=to_camel,
#         populated_by_name = True
#     )

#     student_name : str
#     student_age : int
#     student_email: str
    
# student = Student(
#     studentName="Pooja",
#     studentAge=27,
#     studentEmail="pooja@example.com"
# )

# print(student)
# print(student.model_dump(by_alias=True))

# print("-"*100)


# #generic models

# from pydantic import BaseModel
# from typing import TypeVar,Generic

# T = TypeVar("T")

# class Response(BaseModel,Generic[T]):

#     success:bool
#     data : T
#     message :str

# class Student(BaseModel):

#     name: str
#     age: int


# class Employee(BaseModel):

#     name: str
#     salary: float

# class StudentList(BaseModel):

#     students: list[Student]

# student_response = Response[Student](
#     success=True,
#     data={
#         "name": "Pooja",
#         "age": 27
#     },
#     message="Student fetched successfully"
# )

# print(student_response)

# employee_response = Response[Employee](
#     success=True,
#     data={
#         "name": "Rahul",
#         "salary": 50000
#     },
#     message="Employee fetched successfully"
# )

# print(employee_response)

# response = Response[list[Student]](
#     success=True,
#     data=[
#         {"name": "Pooja", "age": 27},
#         {"name": "Rahul", "age": 25}
#     ],
#     message="Students fetched"
# )

# print(response)

# print("-"*100)

# from typing import Literal,Annotated
# from pydantic import BaseModel,Field

# class CardPayment(BaseModel):
#     payment_type : Literal["card"]
#     card_number : str
#     amount :float

# class UPIPayment(BaseModel):
#     payment_type :Literal["upi"]
#     upi_id : str
#     amount :float
    
# Payment = Annotated[
#     CardPayment | UPIPayment,
#     Field(discriminator = "payment_type")
# ]
# class Order(BaseModel):
#     order_id:int
#     payment :Payment

# order = Order(
#     order_id = 101,
#     payment ={
#     "payment_type" : "card",
#     "card_number" : "123456",
#     "amount" : 500.00
#     }
# )
# print(order)

# order = Order(
#     order_id = 102,
#     payment= {
#         "payment_type" : "upi",
#         "upi_id" : "123456585",
#         "amount" : 500
#     }
# )
# print(order)

# order = Order(
#     order_id = 103,
#     payment= {
#         "payment_type" : "cash",
#         "amount" : 500
#     }
# )
# print(order)

# print("-"*100)

# from typing import Annotated
# from pydantic import BaseModel, Field

# Username = Annotated[
#     str,
#     Field(
#         min_lenght =3,
#         max_lenght =20,
#         patteren = r"^[a-zA-Z0-9]+$"
#     )
# ]

# class User(BaseModel):

#     username : Username

# user = User(username="Pooja123")   
# print(user)

#Custom type using a reusable validator
# print("-"*40)

# from typing import Annotated
# from pydantic import AfterValidator

# def validate_positive(value : int) -> int:
#     if value <=0:
#         raise ValueError("value must be positive")
#     return value

# PositiveInt = Annotated[
#     int,
#     AfterValidator(validate_positive)
# ]

# class Product(BaseModel):
#     price : PositiveInt
#     quantity : PositiveInt
# class Employee(BaseModel):
#     age :  PositiveInt

# abc = Product(price = 456, quantity= 3)
# print(abc)
# abc= Employee(age=-2)
# print(abc)
#

#advances

# print("-"*40)

# #root model

# from pydantic import RootModel
# class Students(RootModel[list[str]]):

#     pass

# data = Students(["pooja","rahul","vikram"])
# print(data)

# print("-"*40)

# from pydantic import RootModel
# class StudentNames(RootModel[list[str]]):
#     pass
# students = StudentNames(["Pooja","priya","Neha"])

# print(students.root)

# print("-"*40)

# from pydantic import RootModel

# class StudentMarks(RootModel[dict[str,int]]):
#     pass

# marks = StudentMarks({
#     "pooja" : 85,
#     "priya" : 90,
#     "neha" : 95
# })
# print(marks.root)

# print("-"*40)

# from pydantic import BaseModel,RootModel
# class Student(BaseModel):
#     name : str
#     age : int

# class StudentList(RootModel[list[Student]]):
#     pass

# data = StudentList([
#     {"name": "Pooja", "age": 27},
#     {"name": "Priya", "age": 25},
#     {"name": "Neha", "age": 26}
# ])
# for student in data.root:
#     print(student.name,student.age)

# print("-"*40)

# from pydantic import BaseModel,computed_field

# class Student(BaseModel):
#     name : str
#     python : int
#     sql : int
#     numpy : int

#     @computed_field
#     @property
#     def total_marks(self) -> int:
#         return self.python + self.sql + self.numpy
#     @computed_field
#     @property
#     def percentage(self) -> float:
#         return self.total_marks /3

# student = Student(
#     name = "Pooja",
#     python = 80,
#     sql = 90,
#     numpy = 85
# )

# print(student.name)
# print(student.total_marks)
# print(student.percentage)

# print("-"*40)

# from pydantic import BaseModel,computed_field

# class product(BaseModel):
#     price:float
#     quantity:int
#     discount : float = 0

#     @computed_field
#     @property

#     def total_price(self) -> float:

#         return(self.price * self.quantity)
    
#     @computed_field
#     @property

#     def final_price(self) ->float:
#         return self.total_price - self.discount

# product1 = product(
#         price =1000,
#         quantity =3,
#         discount =200
#     )

# print(product1.total_price)
# print(product1.final_price)
# print(product1.model_dump())

# print("-"*40)

# from pydantic import BaseModel
# class product(BaseModel):
#     name :str
#     price : float
#     quantity : int
# print(product.model_json_schema())



# from pydantic import BaseModel, Field

# class Product(BaseModel):
#     name: str = Field(description="Product name")
#     price: float = Field(gt=0, description="Product price")
#     quantity: int = Field(default=1, ge=1)

# print(Product.model_json_schema())







#-------- 16-12-2026--------------
# print("-"*100)

# from typing import Annotated
# from pydantic import BaseModel,Field, ValidationError
# class Employee(BaseModel):
#     name : Annotated[str,Field(min_length=3)]
#     age: Annotated[int ,Field(ge=18)]
#     salary: Annotated[float,Field(gt=0)]
# try:
#     emp = Employee(
#     name = 'Po',
#     age = 15,
#     salary =5000
# )
#     print(emp)
# except ValidationError:
#     print("Invalid values , values mustbe in the given range")

# print("-"*100)


# from typing import Annotated
# from pydantic import BaseModel, Field, ValidationError

# AdultAge = Annotated[int, Field(ge=18)]


# class Employee(BaseModel):
#     name: str
#     age: AdultAge


# class Customer(BaseModel):
#     name: str
#     age: AdultAge


# # Employee Input
# while True:
#     try:
#         emp_name = input("Enter Employee name: ")
#         emp_age = int(input("Enter Employee age: "))

#         emp = Employee(name=emp_name, age=emp_age)

#         break

#     except ValidationError as e:
#         print("Employee Validation Error:")
#         print(e)

#     except ValueError:
#         print("Please enter age as a valid number!")


# # Customer Input
# while True:
#     try:
#         cust_name = input("\nEnter Customer name: ")
#         cust_age = int(input("Enter Customer age: "))

#         cust = Customer(name=cust_name, age=cust_age)

#         break

#     except ValidationError as e:
#         print("Customer Validation Error:")
#         print(e)

#     except ValueError:
#         print("Please enter age as a valid number!")


# # Display Details
# print("\n========== Employee Details ==========")
# print(emp)

# print("\n========== Customer Details ==========")
# print(cust)



#---------------------------17-12-2026-------------------------
#type coercion

# print("-"*100)

# from pydantic import BaseModel

# class Employee(BaseModel):
#     age : int
# emp = Employee(age="25")
# print(emp.age)
# print(type(emp.age))
    

# print("-"*100)

# from pydantic import BaseModel,ConfigDict,ValidationError

# class Employee(BaseModel):
#         model_config = ConfigDict(strict = True)
#         age : int
# try:
#     emp = Employee(age = "25")
#     print(emp.age)
#     print(type(emp.age))

# except ValidationError as e:
#     print("age should be in int")

# print("-"*100)

# from pydantic import BaseModel , Field

# class product(BaseModel):
#     price : float = Field(strict=True)
#     quantity : int

# p1 = product(price = 100.5 , quantity = "5")
# print(p1)

# print("-"*100)

# from typing import Annotated
# from pydantic import BaseModel,Field

# class student(BaseModel):
#     age : Annotated[int , Field(strict = True)]
# s1 = student(age = 20)
# print(s1)

# print("-"*100)

# from pydantic import BaseModel ,EmailStr

# class User(BaseModel):
#     name : str
#     email :EmailStr
# user = User(
#     name = "pooja",
#     email = "pooja@gmail.com"
# )

# print(user.email)



# from pydantic import BaseModel, EmailStr, ValidationError

# class User(BaseModel):
#     name: str
#     email: EmailStr

# try:
#     user = User(
#         name="Pooja",
#         email="poojagmail.com"
#     )
#     print(user.email)

# except ValidationError as e:
#     print(e)

# print("-"*100)

# from pydantic import BaseModel ,HttpUrl

# class website(BaseModel):
#     url : HttpUrl

# site = website(url ="https://www.google.com")
# print(site.url)

# print("-"*100)

# from pydantic import BaseModel, SecretStr

# class User(BaseModel):
#     username :str
#     password : SecretStr

# user = User(
#     username = "pooja",
#     password = "mypassword123"
# )
# print(user.password)
# print(user.password.get_secret_value())

# print("-"*100)

# from pydantic import BaseModel
# from uuid import UUID,uuid4

# class Employee(BaseModel):
#     employee_id : UUID
#     name : str

# emp = Employee(
#     employee_id = uuid4(),
#     name = "pooja"
# )

# print(emp.employee_id)

# print("-"*100)

# from pydantic import BaseModel,PositiveInt,NegativeInt
# class numbers(BaseModel):
#     age : PositiveInt
#     temp : NegativeInt
# data = numbers(age =25 ,temp = -5)
# print(data)

# print("-"*100)

# from pydantic import BaseModel
# from pydantic import IPvAnyAddress

# class Server(BaseModel):
#     ip_address : IPvAnyAddress

# server = Server(ip_address = "192.168.1.999")
# print(server.ip_address)


#









#from this revisoon of session 1 to session 8 of adity sir lecture
#===============================================================================================================
#this is normal python code 
# print("="*20)

# class Student:
#     def __init__(self,name:str,age: int,gpa:float):
#         self.name = name
#         self.age = age
#         self.gpa = gpa
# s= Student(name = 99 ,age = "Twenty", gpa = False)

# print(s.name, s.age, s.gpa)

#this is pydantic code
# print("="*20)
# from pydantic import BaseModel

# class Student(BaseModel):
#     name : str
#     age : int
#     gpa:float

# s = Student(name="Ram", age=21, gpa=2.9)
# print(s)

# print("="*20)

# # Type coercion

# raw_data1 = {
#     "name" : "sham",
#     "age"  :  "21",
#     "gpa"   : "21.5"
# }
# s3 = Student(**raw_data1)

# print(s3)
# print(type(s3.name))
# print(type(s3.age))
# print(type(s3.gpa))

# print("="*20)

# from pydantic import BaseModel

# class Student(BaseModel):
#     name : str
#     age : int
#     gpa : float

# sturegiinfo = {
#     "name" :"Ram",
#     "age" : "21",
#     "gpa"  : "3.8"
# }

# s = Student(**sturegiinfo)
# print(s)
# print(type(s.name))
# print(type(s.age))
# print(type(s.gpa))


#Topic 2: Required, Non-nullable, Nullable and Optional Fields

# print("="*20)

# #1. Required and Non-nullable


# from pydantic import BaseModel

# class Product(BaseModel):
#     product_id : int
#     name : str

# product = Product(product_id= 101 , name = "pooja")

# print(product)
# print(product.name)
# print(product.product_id)

# #what happend if we dont proivide value

# value = {
#     "product_id" : 50,
#     "name" : None
# }

# product = Product(**value) 


#1.Required and Nullable

# print("="*20)

# from pydantic import BaseModel

# class Product(BaseModel):
#     name : str | None
#     product_id : int

# value = {
#     "name" :  None, # here we can also put name 
#     "product_id": 50
# }

# p = Product(**value)
# print(p)

# # here name is required hence eroro happen

# from pydantic import BaseModel

# class Product(BaseModel):
#     name : str | None
#     product_id : int

# value = {
    
#     "product_id": 50
# }

# p = Product(**value)
# print(p)


#2.Optional and Non-nullable

# print("="*20)

# from pydantic import BaseModel

# class Product(BaseModel):
#     name : str  = "Ram"
#     product_id : int

# value = {
    
#     "product_id" : 50
# }

# p = Product(**value)
# print(p) # Valid! Because Pydantic uses the default value.

# # if value is none

# from pydantic import BaseModel

# class Product(BaseModel):
#     name : str  = "Ram"
#     product_id : int

# value = {
#     "name" : None,
#     "product_id" : 50
# }

# p = Product(**value)
# print(p) #erorr -- Why? Because the field accepts strings, not None.

# 3.Optional and Nullable

# from pydantic import BaseModel

# class Product(BaseModel):
#     product_id : int
#     name : str | None = None

# #if i not provided value of name

# value1 = {
#     "product_id" : 50
# } 
# p1 = Product(**value1)
# print(p1)# here default value will used

# # if i put str value

# value2 = {
#     "product_id" : 50,
#     "name" : "pooja"}

# p2 = Product(**value2)
# print(p2)#real str value putting

# #if i value provided None
# value3 = {
#     "product_id" : 50,
#     "name" : None
# }

# p3 = Product(**value3)
# print(p3)#using None as a value it is non nullable hence not error

# print("="*20)

# from pydantic import BaseModel

# class Student(BaseModel):
#     name: str
#     email: str
#     middle_name: str | None = None
#     phone: str | None = None

# My_value = {
#     "name" : "pooja",
#     "email" : "pooja@gmail.com"
# }

# MV = Student(**My_value)
# print(MV)

# print("="*20)

#Topic 3: Default Values, default_factory and validate_default
#1. Default values are not validated automatically

#normal validation here deafult value not validatiing
# from pydantic import BaseModel
# class Product(BaseModel):
#     product_id : int = "abc"

# p = Product()
# print(p)

#with the deafult validatore
# from pydantic import BaseModel,ValidationError,Field

# class ValidateVal(BaseModel):
#     product_id : int = Field(
#         default = "xyz",
#         validate_default=True
#     )
# try:
#     p = ValidateVal()
#     print(p)
# except ValidationError as e:
#     print(e.errors()[0]["msg"])


# print("="*20)

#default_factory?
#We want every student to have their own separate subjects list.
#For this purpose, Pydantic provides default_factory.

# from pydantic import BaseModel,Field
# class Student(BaseModel):
#     name :str
#     subjects : list[str] = Field(default_factory=list)

# s1 = Student(name = "Ram")
# s2 = Student(name = "sham")

# s1.subjects.append("pyhton")
# print(s1.subjects)
# print(s2.subjects)

# here i try with dict same like above code 
# from pydantic import BaseModel,Field
# class employee(BaseModel):
#     name : str
#     working_hours : dict[str,float]= Field(default_factory=dict)

# c1 = employee(name= "pooja")
# c2= employee(name = "rahul")

# c2.working_hours.update({"monday":8.5,"tuseday": 5.30})

# print(c1.working_hours)
# print(c2.working_hours)

#4. Dynamic default values – UUID and datetime

# from datetime import datetime, UTC
# from uuid import UUID, uuid4
# from pydantic import BaseModel, Field

# class Request(BaseModel):
#     request_id: UUID = Field(default_factory=uuid4)

#     created_at: datetime = Field(
#         default_factory=lambda: datetime.now(UTC)
#     )

# r1 = Request()
# r2 = Request()

# print(r1)
# print(r2)

# print(r1.request_id == r2.request_id)
# print(r1.created_at == r2.created_at)

#Dynamic default based on another field

# from pydantic import BaseModel, Field

# class ModelData(BaseModel):
#     model_name : str
#     version :int = 1

#     attribute_val : str= Field(
#         default_factory=lambda data:
#         f"{data["model_name"]}:{data["version"]}"
#     )

# a = ModelData(model_name = "gpt")

# print(a)

# from pydantic import BaseModel,Field
# from uuid import UUID ,uuid4

# class ExperimentRun(BaseModel):
#     experiment_name :str
#     run_id :UUID =Field(default_factory=uuid4)
#     learning_rate :float = 0.001
#     metrics :dict[str,float] = Field(default_factory=dict)

# run1 = ExperimentRun(experiment_name = "model Training")
# run2 = ExperimentRun(experiment_name="model testing")

# print(run1)
# print(run2)
# print(run1.run_id != run2.run_id)

# from pydantic import BaseModel,Field
# from uuid import UUID,uuid4

# class ModelDeployment(BaseModel):
#     model_name :str 
#     deployment_id :UUID =Field(default_factory=uuid4)
#     tags : list[str] = Field(default_factory=list)
#     config :dict [str,str] = Field(default_factory=dict)
#     accuracy :float =Field(
#         default = 0.95,
#         validate_default=True
#     )

# m1 = ModelDeployment(model_name="model training")
# m2 = ModelDeployment(model_name="model_testing")

# print(m1)
# print(m2)
# print(m1.deployment_id == m2.deployment_id)

# m2.tags.append("python")
# print("m1 tags :",m1.tags)
# print("m2 tags :",m2.tags)

# m1.config["frammework"] = "pydantic"
# print("m1 config :",m1.config)
# print("m2 config :",m2.config)


#Topic 4: Numeric Constraints in Pydantic

# from decimal import Decimal
# from pydantic import BaseModel,Field,ValidationError

# class TrainingPydantic(BaseModel):
#     id : int = Field (gt=0,le=1000)
#     batch_size :int = Field(gt =0,multiple_of=8)
#     learning_rate :float = Field(gt=0.0,lt=1.0,allow_inf_nan=False)
#     budget_used :Decimal = Field(gt=0,max_digits=8,decimal_places=2)
# try:
#     t=TrainingPydantic(
#     id =10,
#     batch_size =32,
#     learning_rate=0.01,
#     budget_used =Decimal("150.50")
#     )   
# except ValidationError as e:
#     print("Total errors:", e.error_count())

#     for err in e.errors():
#         print(err["loc"], "-->", err["msg"])
# print(t)


# from decimal import Decimal
# from pydantic import BaseModel,Field,ValidationError

# class Employee(BaseModel):
#     employee_id : int = Field(gt=0,lt=500)
#     salary : float = Field(gt=10000)
#     experience : int = Field(ge=0)

# try:
#     e = Employee(employee_id = 203,
#     salary = 55000.0,experience = 0
#     )
# except ValidationError as e:
#     print("total error:", e.error_count())
#     for err in e.errors():
#         print(err["loc"],"->",err["msg"])
# print(e)


#Topic 5: String Constraints in Pydantic


# from typing import Annotated
# from pydantic import BaseModel,StringConstraints

# cleanName = Annotated[
#     str,
#     StringConstraints(strip_whitespace=True,
#     min_length=5,
#     max_length=10,
#     to_upper=True
#     )
# ]

# class Student(BaseModel):
#     name : cleanName

# s = Student (name = " pooja ")
# print(s)


# from typing import Annotated
# from pydantic import BaseModel,StringConstraints

# RollNumberVal = Annotated[
#     str,
#     StringConstraints(
#         strip_whitespace=True,
#         to_upper=True,
#         pattern=r"^[A-Za-z]{2,5}-\d{3}$"
#     )
# ]
# class BWTClass(BaseModel):
#     roll_no: RollNumberVal

# r= BWTClass(roll_no= "ab-123")
# print(r)


# from typing import Annotated
# from pydantic import BaseModel,ValidationError,StringConstraints

# student_name = Annotated[
#     str,
#     StringConstraints(
#         strip_whitespace=True,
#         min_length= 1
#     )
# ]

# Roll_number =Annotated[
#     str,
#     StringConstraints(
#         min_length=2,
#         max_length=6,
#         pattern= "^[A-Za-z]{2,5}-\d{3}$",
#         to_upper=True
#     )
# ]

# class BWTClass(BaseModel):
#     name : student_name
#     roll_no : Roll_number

# b1 = BWTClass(name = "    swamii      ",roll_no="po-123" )

# print(b1)

#Topic 6: List Constraints in Pydantic

#List in Pydantic

# from pydantic import BaseModel

# probabilities = [0.5,"0.8",0.9]
# class Prediction(BaseModel):
#     probabilities : list[float]

# p = Prediction(probabilities=probabilities)
# print(p)

#First probabilities = Where to put the data (model field).
#Second probabilities = What data to put (Python list)
#  First probabilities → Field name inside your Pydantic model.
# Second probabilities → Python list variable containing your values..



#2. What is PositiveInt?

# from pydantic import BaseModel , PositiveInt

# class Student(BaseModel):
#     student_id : PositiveInt

# s = Student(student_id= 101)
# print(s)

# #3. What is Annotated with Field?

# from typing import Annotated
# from pydantic import Field,BaseModel,PositiveInt,ValidationError

# ProbVal = Annotated[
#     float,
#     Field(ge=0.0,le=1.0,allow_inf_nan=False)
# ]
# class NewClass(BaseModel):
#     request_id: PositiveInt

#     class_prob: list[ProbVal] = Field(
#         min_length=2,
#         max_length=10
#     )
#     embedding : list[ProbVal] = Field(
#         min_length =3,
#         max_length= 6,
#         repr = False
#     )

# n = NewClass(
#     request_id =101,
#     class_prob = [0.5,0.8]
#     embedding = [0.12,0.44,0.44]
# )

# print(n)
# print(n.embedding)






























#=========================today22-12-2026=======================
#Strict Mode (strict=True)
#Strict mode tells Pydantic not to convert one data type into another automatically.
#strict=True means Pydantic will not allow automatic type conversion, even if the value is compatible with the expected type.

# from pydantic import BaseModel,ConfigDict

# class Student(BaseModel):
#     model_config = ConfigDict(strict =True)
#     name : str
#     age : int

# s1 = Student(name = "25",age = 25)
# print(s1)

# print("-"*20)
# #Frozen Fields (frozen=True)
# #A frozen field cannot be modified after the object is created.

# from pydantic import BaseModel,Field

# class Product(BaseModel):
#     product_id : int
#     name: str = Field(frozen=True)


# p1 = Product(product_id= 101,name="pooja")

# p1.name="rahul" # this is invalid coz already object created and we cant change value on name coz its  frozen

# print(p1.name)

# print("-"*20)


# from pydantic import BaseModel,Field,ConfigDict,ValidationError
# class MLConfig(BaseModel):
#     model_config = ConfigDict(strict= True)
#     model_name : str 
#     epochs : int 
#     learning_rate : float
#     model_id : int = Field(frozen = True)
# ml=MLConfig(
#     model_name="Neural Network",
#     epochs=10,
#     learning_rate=0.01,
#     model_id=101
# )
# print(ml)

# #for strict validation
# try:
#     ml2 = MLConfig(
#     model_name="Random Forest",
#     epochs="10",
#     learning_rate=0.02,
#     model_id=102
# )
# except ValidationError as e:
#     print(e)
#     print("Error count:",e.error_count())
#     for err in e.errors():
#         print(err["loc"],"-->",err["msg"])


#frozen field test
# try:
#     ml.model_id = 200
#     print(ml)
# except ValidationError as e:
#     print(e)
#     print("Error count:",e.error_count())
#     for err in e.errors():
#         print(err["loc"],"-->",err["msg"])

#Topic 9: Model-level Frozen and Exclude Fields

#model-level frozen=True

# from pydantic import BaseModel ,ConfigDict,ValidationError

# class Product(BaseModel):
#     model_config = ConfigDict(frozen = True)

#     product_id : int
#     name : str
#     price :float

# p1 = Product(
#     product_id=101,
#     name="Laptop",
#     price=50000)
# print(p1)

# try:
#     p1.price=45000
#     print(p1)
# except ValidationError as e:
#     print(e)
#     print("error count:", e.error_count())
#     for err in e.errors():
#         print(err["loc"],"->",["msg"])

#2. Exclude Fields

#Sometimes we want to store a field in our model but don't want to include it in the serialized output.

# print("-"*20)


# from pydantic import BaseModel,Field
# class User(BaseModel):
#     username : str
#     password : str = Field(exclude=True)
#     email: str

# user = User(
#     username = "pooja",
#     password = "secret123",
#     email = "pooja@gmail.com"
# )

# print(user)
# print(user.password)
# print(user.model_dump_json())
# print(user.model_dump())

### most imp ########=
# 1. frozen=True → Prevent modification.
#2. exclude=True → Prevent inclusion in serialized output.


# from pydantic import BaseModel,Field,ConfigDict,ValidationError

# class Product(BaseModel):
#     model_config = ConfigDict(strict=True)
#     product_id : int = Field(frozen=True)
#     name : str
#     price : float= Field(exclude=True)

# p = Product(
#     product_id = 101,
#     name = "bottel",
#     price = 520 
# )
# print(p)
# print(p.product_id)
# print(p.model_dump())
# try:
#     p.product_id =102
# except ValidationError as e:
#     print(e)
#     print("Error count:", e.error_count())
#     for err in e.errors():
#         print(err["loc"],"->",err["msg"])


#Topic 10: Literal and Enum in Pydantic

#literal - allows only the exact values specified in the type annotation


# print("-"*20)

# from typing import Literal
# from pydantic import BaseModel

# class order(BaseModel):
#     order_id : int
#     status :Literal["pending","completed","cancelled"]

# o1 = order(order_id=101,status="pending")

# print(o1)

# o2= order(order_id=102,status="processing")
# #here processing we not mentioned hence error cum up for o2

# print("-"*20)

# from typing import Literal
# from pydantic import BaseModel,ValidationError
# class ordermanagement(BaseModel):
#     order_id : int
#     customer_name : str
#     status : Literal['pending','shipped','delivered']

# o1= ordermanagement(
#     order_id =101,
#     customer_name ="rahul",
#     status ='shipped')

# print(o1)
# try:
#     o2=ordermanagement(status='cancelled')
#     print(o2)
# except ValidationError as e:
#     print(e)


# print("-"*20)

#Enum-Enum stands for Enumeration It is used to define a collection of named constant values

# from enum import Enum
# from pydantic import BaseModel

# class OrderStatus(str,Enum):
#     PENDING = "pending"
#     COMPLETED = "completed"
#     CANCELLED = "cancelled"

# class Order(BaseModel):
#     order_id : int
#     status : OrderStatus

# o1 = Order(order_id = 101,status="pending")
# print(o1)
# print(o1.status)
# print(o1.status.value)

# print("-"*20)

# from enum import Enum
# from pydantic import BaseModel

# class Department(str,Enum):
#     IT = "it"
#     HR = "hr"
#     FINANCE = "finance"
#     MARKETING = "marketing"

# class EmployeeStatus(str,Enum):
#     ACTIVE = "active"
#     INACTIVE = "inactive"
#     ON_LEAVE = "on_leave"

# class Employee(BaseModel):
#     employee_id: int
#     name: str
#     department: Department
#     status: EmployeeStatus 

# e1= Employee(
#     employee_id = 101,
#     name = "rahul",
#     department = "it",
#     status= "active"
# )

# print(e1)
# print(e1.department.value)
# print(e1.status.value)

# e2 = Employee(
#     employee_id=102,
#     name="Priya",
#     department="Sales", #here sales is not in department hecne creating error
#     status="active"
# )
# print(e2)

#Topic 11: UUID, Date, PastDate and AwareDatetime

#1. UUID
#Full form: Universally Unique Identifier.
#UUID generates a unique identifier for an object or record.
# print("-"*20)
# from uuid import uuid4
# from pydantic import BaseModel,Field

# class User(BaseModel):
#     user_id : str = Field (default_factory = lambda :str(uuid4()))
#     name: str

# u1 = User(name="pooja")
# u2 = User(name = "ram")

# print(u1)
# print(u2)
# print(u1.user_id == u2.user_id)

# #here in str type pydantic also provides a dedicate UUId type
# from uuid import UUID, uuid4
# from pydantic import BaseModel

# class User(BaseModel):
#     user_id: UUID = Field(default_factory=uuid4)
#     name: str

# u3 = User(name="pooja")
# print(u3)


# print("-"*20)

#Date==The date type stores a calendar date: year, month and day.

# from datetime import date
# from pydantic import BaseModel

# class Employee(BaseModel):
#     name:str
#     joining_date : date

# e1 = Employee(
#     name = "Pooja",
#     joining_date= "2026-12-22"
#     #Pydantic converts a valid date string into a Python date object.
# )

# print(e1)
# print(type(e1.joining_date)) 

# print("-"*20)

# PastDate-PastDate ensures that the supplied date is in the past.

# from pydantic import BaseModel ,PastDate

# class Employee(BaseModel):
#     name :str
#     date_of_birth : PastDate

# e1 = Employee(
#     name = "Pooja",
#     date_of_birth = "1999-04-20"
# )
# print(e1)
#here if your provide future date then it will pydantic raises a validationError

# print("-"*20)

#4. AwareDatetime

#Naive datetime: Does not contain timezone information.
#Aware datetime: Contains timezone information.


# from datetime import datetime,timezone
# from pydantic import BaseModel,AwareDatetime

# class Event(BaseModel):
#     event_name : str
#     event_time : AwareDatetime
# e1 = Event(
#     event_name = "python workshop",
#     event_time=datetime.now(timezone.utc)
# )
#If you provide a datetime without timezone information, validation fails.

# print(e1)

# print("-"*20)
# from uuid import UUID,uuid4
# from pydantic import BaseModel,Field,PastDate

# class Employee(BaseModel):
#     employee_id : UUID = Field(default_factory=uuid4)
#     name : str 
#     date_of_birth : PastDate

# e1 = Employee(name= "pooja",date_of_birth= "1999-02-20")
# e2 = Employee(name= "rahul",date_of_birth= "1998-02-20")

# print(e1)
# print(e2)
# print(e1.employee_id == e2.employee_id)


# print("-"*20)

# from uuid import UUID,uuid4
# from datetime import datetime ,timezone
# from pydantic import BaseModel,AwareDatetime,Field

# class Event(BaseModel):
#     event_id : int = Field(default_factory = lambda :int(uuid4()))
#     event_name : str
#     event_time : AwareDatetime

# e1 = Event(
#     event_name = "pyhton workshop",
#     event_time= datetime.now(timezone.utc)
#     )

# print(e1)
# print(e1.event_time)

# print("-"*20)

#Topic 12: Special Types in Pydantic

#SecretStr - is used to store sensitive information such as password ans API
#key.its value is masked when displayed

# from pydantic import BaseModel,SecretStr

# class User(BaseModel):
#     username : str
#     password : SecretStr
    
# u1 = User(
#     username ="pooja",
#     password= "mypassword123"
# )

# print(u1)
# print(u1.password)
# print(u1.password.get_secret_value())

#SecretStr hides the actual value in normal representations.
#.get_secret_value() retrieves the original value.
# print("-"*20)
#2.EmailStr
#EmailStr validates whether an input follows a valid emial address format

# from pydantic import BaseModel,EmailStr

# class User(BaseModel):
#     name: str
#     email: EmailStr

# u1 = User(
#     name= "pooja",
#     email = "pooja@gmail.com"
# )
# here this give idea email format right or not
# print(u1)
# print("-"*20)
#3.HttpUrl
#HttpUrl validates an HTTP or HTTPS URL.

# from pydantic import BaseModel,HttpUrl
# class Website(BaseModel):
#     name:str
#     url: HttpUrl
# w1 = Website(
#     name = "chatgpt",
#     url = "https://chatgpt.com/c/6b28ae10-d53c-83ee-af84-8ea77f87b65c")

#here website url right format or not chekicng this
# print(w1)
# print("-"*20)
#4.FilePath

#FilePath checks that the given path points to an existing file.

# from pydantic import BaseModel,FilePath

# class Document(BaseModel):
#     filename : FilePath

# d1 = Document(
#     filename = num.py
# )

# print(d1)

# print("-"*20)

#5. ByteSize
#ByteSize validates and represents data sizes in bytes.

# from pydantic import BaseModel, ByteSize

# class FileInfo(BaseModel):
#     file_size: ByteSize

# f1 = FileInfo(file_size="10 MB")

# print(f1)
# print(f1.file_size)
# print(f1.file_size.human_readable())
#here file size bytes in kb,mb,gb to handle byteisize used

# print("-"*20)
#6.json
#json validated json input and converts it into python object

# from pydantic import BaseModel,Json

# class Student(BaseModel):
#     details : Json[dict]

# s1 = Student(
#     details='{"name":"pooja","age":27}'
# )

# print(s1)
# print(type(s1.details))
# print(s1.details["name"])

#here json string convert python object for validating purpuse hence we used json

# print("-"*20)

# Topic 13: model_validate() and model_validate_json()

#1.model_validate()-model_validate() validates Python objects, commonly dictionaries, and converts them into Pydantic model instances.


# from pydantic import BaseModel

# class Student(BaseModel):
#     name :str
#     age: int
#     marks: float

# data = {
#     "name" : "pooja",
#     "age" : 27,
#     "marks" : 85.5
# }

# student = Student.model_validate(data)

# print(student)
# print(type(student))

# print("-"*20)

# from pydantic import BaseModel,ValidationError
# class Product(BaseModel):
#     product_id : int
#     product_name : str
#     price : float
#     quantity : int

# data = {
#     "product_id" : 102,
#     "product_name" : "pooja",
#     "price": 45000,
#     "quantity" : 3
# }

# p = Product.model_validate(data)
# print(p)
# print(type(p))

# data2 = {
#     "product_id": 103,
#     "product_name": "Mouse",
#     "quantity": 5
# }

# try:
#     p2 = Product.model_validate(data2)
#     print(p2)

# except ValidationError as e:
#     print(e)

# print("-"*20)
#2. model_validate_json()-validates JSON data directly and creates a Pydantic model instance.

# from pydantic import BaseModel

# class Student(BaseModel):
#     name : str
#     age : int
#     marks :float

# json_data = """
# {"name" : "pooja",
# "age" : 27,
# "marks" : 85.5}"""

# student = Student.model_validate_json(json_data)

# print(student)
# print(type(student))

print("-"*20)

#Topic 14: Serialization in Pydantic
#Serialization.-Serialization means converting a Pydantic model object into a format such as a Python dictionary or JSON string so that the data can be stored or transmitted.



