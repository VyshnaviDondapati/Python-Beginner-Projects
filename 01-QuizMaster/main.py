import json
import random
from pathlib import Path


def load_questions():
    # Look beside main.py, even if the terminal is in another folder.
    path = Path(__file__).with_name("questions.json")
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def validate_questions(bank):
    # Check the data before the player starts a quiz.
    if not isinstance(bank, dict):
        raise ValueError("The question bank must be a JSON object.")

    for subject in ("Python", "SQL", "Web Development"):
        levels = bank.get(subject)
        if not isinstance(levels, dict):
            raise ValueError(f"Check the subject named {subject}.")

        for level in ("Easy", "Medium", "Hard"):
            questions = levels.get(level)
            if not isinstance(questions, list) or not questions:
                raise ValueError(f"Add questions for {subject} - {level}.")

            for number, q in enumerate(questions, start=1):
                location = f"{subject} - {level}, question {number}"
                if not isinstance(q, dict) or not isinstance(q.get("question"), str) or not q["question"].strip():
                    raise ValueError(f"{location}: missing question text.")

                options = q.get("options")
                if not isinstance(options, dict) or set(options) != {"A", "B", "C", "D"}:
                    raise ValueError(f"{location}: use the four options A, B, C and D.")
                for letter, text in options.items():
                    if not isinstance(text, str) or not text.strip():
                        raise ValueError(f"{location}: check option {letter}.")
                if q.get("answer") not in ("A", "B", "C", "D"):
                    raise ValueError(f"{location}: the answer must be A, B, C or D.")


def welcome():
    print("=" * 40)
    print("WELCOME TO QUIZMASTER".center(40))
    print("=" * 40)


def get_player_name():
    while True:
        name = input("\nEnter your name: ").strip()
        if name:
            return name
        print("Name cannot be empty. Please try again.")


def select_subject():
    subjects = {"1": "Python", "2": "SQL", "3": "Web Development"}

    print("\n" + "=" * 40)
    print("SELECT A SUBJECT".center(40))
    print("=" * 40)

    for key, value in subjects.items():
        print(f"{key}. {value}")

    while True:
        choice = input("\nEnter your choice (1-3): ").strip()
        if choice in subjects:
            return subjects[choice]
        print("Invalid choice! Please enter 1, 2 or 3.")


def select_difficulty():
    levels = {"1": "Easy", "2": "Medium", "3": "Hard"}

    print("\nSELECT DIFFICULTY")
    for key, level in levels.items():
        print(f"{key}. {level}")

    while True:
        choice = input("Enter your choice (1-3): ").strip()
        if choice in levels:
            return levels[choice]
        print("Invalid difficulty. Please enter 1, 2 or 3.")


def get_answer(q):
    while True:
        user_answer = input("\nEnter your answer (A/B/C/D): ").strip().upper()
        if user_answer in q["options"]:
            return user_answer
        print("Invalid input! Please enter A, B, C or D.")


def run_quiz(questions):
    score = 0

    for number, q in enumerate(questions, start=1):
        print("\n" + "-" * 40)
        print(f"Question {number} of {len(questions)}")
        print("-" * 40)
        print(q["question"])
        print()

        for key, value in q["options"].items():
            print(f"{key}. {value}")

        user_answer = get_answer(q)
        correct_option = q["answer"]

        if user_answer == correct_option:
            score += 1
            print("Correct Answer!")
        else:
            print("Incorrect Answer!")
            correct_text = q["options"][correct_option]
            print(f"Correct Answer: {correct_option}. {correct_text}")

        print(f"Current Score: {score}/{number}")

    # Return the score only after all questions are finished.
    return score


def get_performance(percentage):
    if percentage >= 90:
        return "Outstanding", "Amazing work! Keep it up!"
    elif percentage >= 80:
        return "Excellent", "Great job! You are doing very well."
    elif percentage >= 70:
        return "Very Good", "Well done! Keep practicing."
    elif percentage >= 60:
        return "Good", "Good effort! You can improve further."
    elif percentage >= 50:
        return "Average", "Practice more to strengthen your concepts."
    else:
        return "Needs Improvement", "Revise the fundamentals and try again."


def display_results(name, selected_subject, difficulty, score, total_questions):
    incorrect_answers = total_questions - score
    percentage = (score / total_questions) * 100 if total_questions else 0
    performance, feedback = get_performance(percentage)

    print("\n" + "=" * 40)
    print("QUIZ RESULTS".center(40))
    print("=" * 40)
    print(f"Player Name       : {name}")
    print(f"Subject           : {selected_subject}")
    print(f"Difficulty        : {difficulty}")
    print(f"Total Questions   : {total_questions}")
    print(f"Correct Answers   : {score}")
    print(f"Incorrect Answers : {incorrect_answers}")
    print(f"Final Score       : {score}/{total_questions}")
    print(f"Percentage        : {percentage:.2f}%")
    print(f"Performance       : {performance}")
    print(f"Feedback          : {feedback}")
    print("=" * 40)


# Step 14 - Save scores and show history
from datetime import datetime
from time import perf_counter

SCORES_FILE = Path(__file__).with_name("scores.json")


def load_scores():
    if not SCORES_FILE.exists():
        return []

    with SCORES_FILE.open("r", encoding="utf-8") as file:
        scores = json.load(file)

    if not isinstance(scores, list):
        raise ValueError("Expected a list of scores.")

    for row in scores:
        if not isinstance(row, dict):
            raise ValueError("Invalid score entry.")
        for key in ("name", "subject", "difficulty", "date"):
            if not isinstance(row.get(key), str):
                raise ValueError(f"Check the field {key}.")
        for key in ("score", "total", "seconds"):
            if type(row.get(key)) is not int or row[key] < 0:
                raise ValueError(f"Check the field {key}.")
        if row["total"] == 0 or row["score"] > row["total"]:
            raise ValueError("Invalid score or total.")

    return scores


def save_score(result):
    scores = load_scores()
    scores.append(result)

    # Replace the old file only after the new one is written.
    temp = SCORES_FILE.with_suffix(".tmp")
    with temp.open("w", encoding="utf-8") as file:
        json.dump(scores, file, indent=4)
    temp.replace(SCORES_FILE)


def format_time(seconds):
    minutes, seconds = divmod(seconds, 60)
    return f"{minutes:02d}:{seconds:02d}"


def show_history(scores, name):
    print(f"\nQUIZ HISTORY - {name}")
    found = False

    for row in reversed(scores):
        if row["name"].casefold() == name.casefold():
            found = True
            print(f"{row['date']} | {row['subject']} | {row['difficulty']} | "
                  f"{row['score']}/{row['total']} | {format_time(row['seconds'])}")

    if not found:
        print("No saved attempts yet.")


def ranking_key(row):
    # Highest percentage first, then shortest time.
    return (-row["score"] / row["total"], row["seconds"])


def show_leaderboard(scores, subject, difficulty):
    print(f"\nLEADERBOARD - {subject} - {difficulty}")
    players = set()

    for row in sorted(scores, key=ranking_key):
        if row["subject"] != subject or row["difficulty"] != difficulty:
            continue

        player = row["name"].casefold()
        if player in players:
            continue

        players.add(player)
        print(f"{len(players)}. {row['name']} | "
              f"{row['score']}/{row['total']} | {format_time(row['seconds'])}")

        if len(players) == 10:
            break

    if not players:
        print("No saved scores for this quiz yet.")


def replay_menu(name, subject, difficulty):
    while True:
        print("\nWHAT'S NEXT?")
        print("1. Play again")
        print("2. Change subject")
        print("3. Change difficulty")
        print("4. Exit quiz")
        print("5. View leaderboard")
        print("6. View my history")

        choice = input("Enter your choice (1-6): ").strip()

        if choice in ("1", "2", "3", "4"):
            return choice

        if choice not in ("5", "6"):
            print("Please enter a number from 1 to 6.")
            continue

        try:
            scores = load_scores()
            if choice == "5":
                show_leaderboard(scores, subject, difficulty)
            else:
                show_history(scores, name)
        except (OSError, ValueError) as error:
            print(f"Cannot read scores.json: {error}")


def main():
    try:
        question_bank = load_questions()
        validate_questions(question_bank)
    except (OSError, ValueError) as error:
        print(f"Check questions.json: {error}")
        return

    welcome()
    name = get_player_name()
    print(f"\nHello, {name}!")
    subject = select_subject()
    difficulty = select_difficulty()

    while True:
        pool = question_bank[subject][difficulty]
        questions = random.sample(pool, len(pool))
        total = len(questions)

        print(f"\n{subject} - {difficulty} | {total} questions")
        print("Timer started. There is no time limit.")

        # Step 15 - Time only the quiz, not the menus.
        start = perf_counter()
        score = run_quiz(questions)
        seconds = round(perf_counter() - start)

        display_results(name, subject, difficulty, score, total)
        print(f"Time taken (mm:ss): {format_time(seconds)}")

        result = {
            "name": name,
            "subject": subject,
            "difficulty": difficulty,
            "score": score,
            "total": total,
            "seconds": seconds,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        try:
            save_score(result)
            print("Score saved!")
        except (OSError, ValueError) as error:
            print(f"Score not saved. Check scores.json: {error}")

        choice = replay_menu(name, subject, difficulty)

        if choice == "1":
            continue
        elif choice == "2":
            subject = select_subject()
            difficulty = select_difficulty()
        elif choice == "3":
            difficulty = select_difficulty()
        else:
            print(f"\nThanks for playing, {name}!")
            break


if __name__ == "__main__":
    main()
