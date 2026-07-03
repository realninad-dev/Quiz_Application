import json
import random
import os

FILE_NAME = "scores.json"

questions = [
    {
        "question": "What is the capital of India?",
        "options": ["A. Mumbai", "B. Delhi", "C. Chennai", "D. Kolkata"],
        "answer": "B"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. define", "C. def", "D. fun"],
        "answer": "C"
    },
    {
        "question": "Which data type stores multiple values?",
        "options": ["A. Integer", "B. Float", "C. List", "D. Boolean"],
        "answer": "C"
    },
    {
        "question": "What does JSON stand for?",
        "options": ["A. Java Source Object Notation", "B. JavaScript Object Notation", "C. Java Standard Object Name", "D. None"],
        "answer": "B"
    },
    {
        "question": "Which loop is used to iterate over a sequence?",
        "options": ["A. if", "B. for", "C. switch", "D. case"],
        "answer": "B"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["A. //", "B. <!--", "C. #", "D. **"],
        "answer": "C"
    },
    {
        "question": "Which function is used to take user input?",
        "options": ["A. print()", "B. input()", "C. read()", "D. scan()"],
        "answer": "B"
    },
    {
        "question": "Which operator checks equality?",
        "options": ["A. =", "B. ==", "C. !=", "D. >"],
        "answer": "B"
    },
    {
        "question": "Which file format stores our quiz scores?",
        "options": ["A. TXT", "B. CSV", "C. JSON", "D. XML"],
        "answer": "C"
    },
    {
        "question": "Which function prints output?",
        "options": ["A. display()", "B. show()", "C. print()", "D. output()"],
        "answer": "C"
    }
]


def load_scores():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_scores(scores):
    with open(FILE_NAME, "w") as file:
        json.dump(scores, file, indent=4)


def start_quiz():
    player = input("\nEnter your name: ")

    selected_questions = random.sample(questions, 5)

    score = 0

    for i, q in enumerate(selected_questions, 1):

        print(f"\nQuestion {i}")
        print(q["question"])

        for option in q["options"]:
            print(option)

        answer = input("Enter your answer (A/B/C/D): ").upper()

        if answer == q["answer"]:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! Correct answer: {q['answer']}")

    percentage = (score / 5) * 100

    if percentage >= 80:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 40:
        grade = "C"
    else:
        grade = "F"

    print("\n========== RESULT ==========")
    print("Player :", player)
    print("Score :", score, "/5")
    print("Percentage :", percentage, "%")
    print("Grade :", grade)

    scores = load_scores()

    scores.append({
        "name": player,
        "score": score,
        "percentage": percentage,
        "grade": grade
    })

    save_scores(scores)

def show_previous_scores():
    scores = load_scores()

    if not scores:
        print("\nNo previous scores found.")
        return

    print("\n========== PREVIOUS SCORES ==========")

    for i, s in enumerate(scores, 1):
        print(f"{i}. {s['name']}")
        print(f"   Score      : {s['score']}/5")
        print(f"   Percentage : {s['percentage']}%")
        print(f"   Grade      : {s['grade']}")
        print("-" * 35)


def main():
    while True:

        print("\n====================================")
        print("      PYTHON QUIZ APPLICATION")
        print("====================================")
        print("1. Start Quiz")
        print("2. View Previous Scores")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            start_quiz()

        elif choice == "2":
            show_previous_scores()

        elif choice == "3":
            print("\nThank you for using Quiz Application!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice! Please enter 1, 2 or 3.")


main()