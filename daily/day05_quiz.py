from studybuddy.chains import make_flashcards, make_quiz
from studybuddy.schemas import is_valid

topic = "SQL joins"

for card in make_flashcards(topic).cards:
    print("Q:", card.question)
    print("A:", card.answer, "\n")

questions = [q for q in make_quiz(topic).questions if is_valid(q)]
score = 0

for q in questions:
    print("\n" + q.question)
    for number, option in enumerate(q.options, start=1):
        print(f"  {number}. {option}")

    choice = input("Your answer (1-4): ").strip()
    while choice not in {"1", "2", "3", "4"}:
        choice = input("Please type 1, 2, 3 or 4: ").strip()

    if int(choice) - 1 == q.correct_index:
        score += 1
        print("Correct!")
    else:
        print("Wrong. Answer:", q.options[q.correct_index])

print(f"\nScore: {score}/{len(questions)}")