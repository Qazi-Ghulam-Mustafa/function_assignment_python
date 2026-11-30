# Task 9: Quiz Application
# Topics: Dictionaries, Loops & Functions
# Create quiz questions using a list of dictionaries. Write run_quiz(questions) to display each question and its
# options, accept answers, track the score, and return the final score.



questions = [
    {
        "question": "What is the capital of Pakistan?",
        "options": ["A. Karachi", "B. Lahore", "C. Islamabad", "D. Quetta"],
        "answer": "C"
    },
    {
        "question": "Which language is used for Data Science?",
        "options": ["A. Python", "B. HTML", "C. CSS", "D. Bootstrap"],
        "answer": "A"
    },
    {
        "question": "Which data type stores key-value pairs in Python?",
        "options": ["A. List", "B. Tuple", "C. Dictionary", "D. Set"],
        "answer": "C"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. def", "C. fun", "D. define"],
        "answer": "B"
    },
    {
        "question": "Which loop runs while a condition is True?",
        "options": ["A. for", "B. if", "C. while", "D. break"],
        "answer": "C"
    }
]


def run_quiz(questions):
    score = 0

    for index, question in enumerate(questions, start=1):
        print(f"\nQuestion {index}: {question['question']}")

        for option in question["options"]:
            print(option)

        user_answer = input("Enter your answer (A/B/C/D): ").strip().upper()

        if user_answer == question["answer"]:
            print("Correct Answer!")
            score += 1
        else:
            print("Wrong Answer!")
            print("Correct answer:", question["answer"])

    return score


print("===== Welcome to Python Quiz =====")

final_score = run_quiz(questions)

print("\n===== Quiz Result =====")
print("Total Questions:", len(questions))
print("Your Score:", final_score)
print("Wrong Answers:", len(questions) - final_score)
print("Percentage:", (final_score / len(questions)) * 100, "%")
