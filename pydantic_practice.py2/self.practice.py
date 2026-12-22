# raw_records = [
#     {"name": "  ram patil  ", "score": 82},
#     {"name": "SHYAM JOSHI ", "score": 45},
#     {"name": "  geeta rao", "score": 91},
#     {"name": "arjun ", "score": 59},
# ]

# # 1. list comprehension

# passed_students = [
#     {
#         "name" : student["name"].strip().title(),
#         "score" : student["score"]
#     }
#     for student in raw_records
#     if student["score"] >=60
# ]

# #2 . Average score funcation

# def average_score(records: list[dict]) -> float:
#     try:
#         total = sum(student["score"] for student in records)
#         average = total / len(records)
#         return average
#     except ZeroDivisionError:
#         return 0.0
# print(passed_students)
# print(average_score(passed_students))
# print(average_score([]))

# passed_students = []

# for student in raw_records:
#     if student["score"] >=60:
#         cleaned_name = student["name"].strip().title()

#         new_student = {
#             "name" : cleaned_name,
#             "score" : student["score"]
#         }

#         passed_students.append(new_student)

# print(passed_students)
# print(new_student)
#



#my practise basic of above
#1.list comprehension and cleaining
# passed_students=[
#     {
#         "name": student["name"].strip().title(),
#         "score" : student["score"]
#     }
#     for student in raw_records
#     if student["score"] >=60
    
# ]

# # funcation

# def average_score(records:list[dict]) ->float:
#     try:
#         total = sum(student["score"]for student in records)
#         average = total/len(records)

#         return average
#     except ZeroDivisionError:
#         return 0.0
    
# print(passed_students)
# print (average_score(passed_students))
# print(average_score([]))


# class BankAccount:
#     def __init__(self, owner: str, balance: float = 0.0):
#         self.owner = owner
#         self.balance = balance

#         if balance < 0:
#             raise ValueError("Initial balance cannot be negative")

#     def deposite(self,amount:float) ->float:
#         if amount <=0:
#             raise ValueError("Deposit amount must be positive")

#         self.balance += amount
#         return self.balance
#     def withdraw(self, amount: float) -> float:
#         if amount <=0:
#             raise ValueError("Withdrawal amount must be positive")
#         if amount > self.balance:
#             raise ValueError("Insufficient funds")

#         self.balance -= amount
#         return self.balance
#     def __str__(self) -> str:  
#         return f"BankAccount(Owner='{self.owner}',balance ={self.balance:.2f})"

# account = BankAccount("Ram",1000.0)

# account.deposite(500.0)
# account.withdraw(300.0)
# print(account)


# try:
#     account.withdraw(5000.0)
# except ValueError as e:
#     print("withdrawal Error:",e)

# try:
#     account.deposite(-100.0)
# except ValueError as e:
#     print("Deposit Error:",e)

print("-"*20)
#Q3.
class BaseProcessor:
    def __init__(self, name: str):
        self.name = name
    def process(self, text: str):
        raise NotImplementedError(
            "Subclasses must implement process()")

class TextCleaner(BaseProcessor):
    def process(self, text: str) -> str:
        return text.strip().lower()
class WOrdCounter(BaseProcessor):
    def process(self, text: str) -> int:
        cleaned_text = text.strip().lower()
        return len(cleaned_text.split())

p1 = TextCleaner("Text Cleaner")
p2 = WOrdCounter("Word Counter")

processors = [p1,p2]

sample = " hello Ai Engineers  "

for p in processors:
    print(f"{p.name}-> {p.process(sample)}")