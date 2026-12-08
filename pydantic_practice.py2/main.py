# #validate default value

# # from pydantic import BaseModel , Field

# # class Student(BaseModel):
# #     age : int = Field(
# #         default= "hello",
# #         validate_default = True
# #     )
# # student = Student()


# print("=="*50)
# # from pydantic import BaseModel , ConfigDict

# # class Student(BaseModel):
# #     model_config = ConfigDict(
# #         strict = True,
# #         validate_default = True
# #     )

# #     age : int = 27

# # student = Student()

# # print(student)
# # print(student.age)
# # print(type(student.age))

# print("=="*50)


# from datetime import datetime
# from pydantic import BaseModel, Field

# class Record(BaseModel):
#     created_at : datetime = Field(
#         default_factory = datetime.now
#     )

# record = Record()

# print(record)

# print("=="*50)

# from pydantic import BaseModel, Field

# class Student(BaseModel):
#     details: dict[str, str] = Field(
#         default_factory=dict
#     )

# student1 = Student()

# print("Student 1:")
# print(student1)

# student2 = Student(
#     details = {

# Answer: default provides a predefined value, whereas default_factory calls a function to generate a default value whenever a new model instance needs one.

# Revision complete
# Remember this simple formula:        "name": "pooja",
#         "city":"pune"
#     }
# )

# print("n\Student 2:")
# print(student2)
# print("n\Student Name:", student2.details["name"])
# student2.details["course"] = "Data Science"
# print(student2)


print("=="*50)

# from pydantic import BaseModel

# class Address(BaseModel):
#     city : str
#     country : str

# class Student(BaseModel):
#     name: str
#     address: Address

# student = Student(
#     name = "pooja",
#     address = {
#         "city":"pune",
#         "country": "India"
#     }
# )

# print(student.address.city)
# print(student)
# print(student.name)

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


# student = Student(name="Pooja", age=5)

# print(student)

# field validator

from pydantic import BaseModel,field_validator

class Student(BaseModel):
    age : int

    @field_validator("age")
    @classmethod
    def validate_age(cls,value):
        if value < 18:
            raise ValueError("age must be 18 or above")

        return value

student = Student( age = 25)
print(student)

print("=="*100)

from pydantic import BaseModel,field_validator

class Student(BaseModel):
    age : int

    @field_validator("age", mode="after")
    @classmethod
    def validate_age(cls, value):
        if value < 18:
            raise ValueError("Invalid age")
        return value

student = Student( age = 15)
print(student)

print("=="*100)

from pydantic import BaseModel,field_validator

class Student(BaseModel):
    age : int

    @field_validator("age", mode="before")
    @classmethod
    def validate_age(cls, value):
        return value.strip()

student = Student( age = 15)
print(student)