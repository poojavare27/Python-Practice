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

print("="*100)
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

print("="*100)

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

print("="*100)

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

print("="*100)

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

print("="*100)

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

print("-"*100)

from typing import Annotated
from pydantic import BaseModel, Field

Username = Annotated[
    str,
    Field(
        min_lenght =3,
        max_lenght =20,
        patteren = r"^[a-zA-Z0-9]+$"
    )
]

class User(BaseModel):

    username : Username

user = User(username="Pooja123")   
print(user)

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

print("-"*40)

from pydantic import BaseModel
class product(BaseModel):
    name :str
    price : float
    quantity : int
print(product.model_json_schema())



from pydantic import BaseModel, Field

class Product(BaseModel):
    name: str = Field(description="Product name")
    price: float = Field(gt=0, description="Product price")
    quantity: int = Field(default=1, ge=1)

print(Product.model_json_schema())