import random

users = {}


def login():
    username = input("Enter your username: ").strip().lower()

    if username in users:
        print(
            f"Welcom back, {username}! Your high-score is {users[username]}.")
    else:
        print(F"New user created: {username}")
        users[username] = 0
    return username


def generate_question():
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    op = random.choice(['+', '-', '*', '/', '**'])

    if op == '+':
        answer = a + b
    elif op == '-':
        answer = a - b
    elif op == '*':
        answer = a * b
    elif op == '/':
        answer = a / b
    else:
        answer = a ** b

    return f"What is {a} {op} {b}? ", answer


def play_quiz():
    score = 0
    total = 3  # number of questions per round

    for i in range(total):
        question, correct_answer = generate_question()
        user_answer = float(input(question))

        if user_answer == correct_answer:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong. The correct answer was {correct_answer}.")

    print(f"\nQuiz complete. You scored {score}/{total}.")
    return score


while True:
    username = login()
    score = play_quiz()

    if score > users[username]:
        print(f"New high-score for {username}!")
        users[username] = score
    else:
        print(f"No new high-score. Your best is still {users[username]}.")

    again = input("Play again? (Y/N): ").strip().lower()
    if again != 'y':
        print("\nFinal Scores:")
        for user, high_score in users.items():
            print(f"{user} : {high_score}")
        print("\nThanks for playing!")
        break
