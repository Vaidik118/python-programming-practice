# 19_mini_projects/01_quiz_game.py

questions = [
    {
        "question": "1. Which keyword defines a function in Python?",
        "options": ["A. func", "B. define", "C. def", "D. function"],
        "answer": "C"
    },
    {
        "question": "2. Which data type stores key-value pairs?",
        "options": ["A. List", "B. Tuple", "C. Set", "D. Dictionary"],
        "answer": "D"
    },
    {
        "question": "3. What is the output of 2 ** 3?",
        "options": ["A. 6", "B. 8", "C. 9", "D. 5"],
        "answer": "B"
    },
    {
        "question": "4. Which keyword is used for exception handling?",
        "options": ["A. catch", "B. error", "C. try", "D. check"],
        "answer": "C"
    },
    {
        "question": "5. Which library is commonly used for DataFrames?",
        "options": ["A. NumPy", "B. Pandas", "C. Matplotlib", "D. Random"],
        "answer": "B"
    }
]


def run_quiz():
    score = 0
    total = len(questions)

    print("=" * 40)
    print("       PYTHON QUIZ GAME")
    print("=" * 40)
    print("Choose A, B, C, or D.\n")

    for question in questions:
        print(question["question"])

        for option in question["options"]:
            print(option)

        while True:
            answer = input("Your answer: ").strip().upper()

            if answer in ("A", "B", "C", "D"):
                break

            print("Invalid choice! Enter A, B, C, or D.")

        if answer == question["answer"]:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! Correct answer: {question['answer']}\n")

    percentage = (score / total) * 100

    print("=" * 40)
    print("             QUIZ RESULT")
    print("=" * 40)
    print(f"Total questions : {total}")
    print(f"Correct answers : {score}")
    print(f"Wrong answers   : {total - score}")
    print(f"Final score     : {percentage:.2f}%")

    if percentage >= 80:
        print("Excellent performance!")
    elif percentage >= 60:
        print("Good job! Keep practicing.")
    else:
        print("Keep learning and try again!")

    print("=" * 40)


if __name__ == "__main__":
    run_quiz()