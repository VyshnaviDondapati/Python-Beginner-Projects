# QuizMaster

Practice Python, SQL and web development in the terminal. Choose a subject and a difficulty level, answer ten randomized multiple-choice questions, and review your score and elapsed time.

## Run the quiz

Use Python 3.8 or later. The project uses only the standard library. Open a terminal in the folder containing `main.py` and `questions.json`, then run

```bash
python main.py
```

Enter a player name, select a subject, then choose Easy, Medium or Hard. Answer with A, B, C or D. Lowercase letters work too. Invalid answers prompt you to try again.

## How scoring works

- Each correct answer earns one point. A wrong answer shows the correct option.
- The stopwatch starts when the quiz begins. There is no time limit.
- After each round, use 1 to replay, 2 to change subject, 3 to change difficulty or 4 to exit.
- Choose 5 to see the top ten players for the current subject and difficulty. Each player gets one entry. Higher percentages rank first, with shorter times breaking ties.
- Choose 6 to review all your attempts, newest first.

## Local scores

QuizMaster creates `scores.json` beside the program after the first completed quiz. Names are case-insensitive. Players using the same name share history on that computer. Use a distinct nickname if you share the folder.

The Git ignore rules exclude saved scores and temporary score files. Keep the folder writable. If a saved file is damaged, the program reports the error and leaves the original file intact.

## Edit the question bank

The 90 questions in `questions.json` are grouped by subject and difficulty. Each group starts with ten questions. A round uses every question in the chosen group once. To keep ten questions per round, replace an existing entry with a new one following this format.

```json
{
    "question": "What does len('quiz') return?",
    "options": {"A": "3", "B": "4", "C": "5", "D": "6"},
    "answer": "B"
}
```

## Run the tests

```bash
python -m unittest -v
```

The tests use temporary storage. They cover all nine quizzes, input validation, replay, timing, history, ranking, performance ratings and protection of damaged score files.
