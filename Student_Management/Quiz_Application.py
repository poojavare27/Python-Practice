class Quiz:
    def __init__(self):
        self.score = 0
        self.questions = [
            {"question":"what is the capital of India?",
            "options": ["mumbai","delhi","pune","chennai"],
            "answer":"delhi"
            },
            {"question": "which languae are we learning?",
             "options":["java","c++","python","html"],
            "answer" :"python"
            }
        ]
        self.total_questions = len(self.questions)

    def display_questions(self):
         for question in self.questions:
            print(question["question"])

            for option in question["options"]:
                print(option)
    def check_answer(self,user_answer,correct_answer):
        if user_answer.lower() == correct_answer.lower():
            print("correct answer!")
            self.score += 1
        else:
            print("wrong answer!")
    def start_quiz(self):
        #welcome message
        print("="*40)
        print("-----welcome to Quiz application-----")
        print("="*40)
        print("your quiz is starting now!")
        print("all the best!\n")

        for question in self.questions:
            print("\n",question["question"])

            for option in question["options"]:
                print(option)

            user_answer = input("enter your answer:")

            self.check_answer(user_answer,question["answer"])
        #final result
        print("\n" + "="*40)
        print("-----Quiz ended-----")
        print("="*40)




quiz = Quiz()
# print("Score:", quiz.score)
# print("Total_questions:", quiz.total_questions)
# print("Question:", quiz.questions)

# quiz.display_questions()
# quiz.check_answer("Delhi","Delhi")
# quiz.check_answer("Mumbai","Delhi")

quiz.start_quiz()
# print("Final score:", quiz.score)
print("your final score:",quiz.score)
print("total questions:", quiz.total_questions)