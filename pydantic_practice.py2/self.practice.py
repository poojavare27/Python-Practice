raw_records = [
    {"name": "  ram patil  ", "score": 82},
    {"name": "SHYAM JOSHI ", "score": 45},
    {"name": "  geeta rao", "score": 91},
    {"name": "arjun ", "score": 59},
]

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
passed_students=[
    {
        "name": student["name"].strip().title(),
        "score" : student["score"]
    }
    for student in raw_records
    if student["score"] >=60
    
]

# funcation

def average_score(records:list[dict]) ->float:
    try:
        total = sum(student["score"]for student in records)
        average = total/len(records)

        return average
    except ZeroDivisionError:
        return 0.0
    
print(passed_students)
print (average_score(passed_students))
print(average_score([]))