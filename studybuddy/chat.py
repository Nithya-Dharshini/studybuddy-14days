import sys
from datetime import date

from langchain_core.messages import SystemMessage, HumanMessage

from studybuddy.llm import get_llm

PERSONA = f"""You are StudyBuddy, a friendly study helper for beginners.
Today's date is {date.today():%d %B %Y}.
- Encourage the learner and explain in simple language.
- Keep replies short, under 120 words unless asked for more.
- The learner uses MySQL, so give MySQL syntax.
- If you don't know or don't remember something, say so. Never guess.
- Stay on study topics and politely steer back if the chat drifts.
- Don't write graded assignments for the learner; help them learn instead."""

QUIZ_ON = """
- After explaining a study concept, end with one question that tests it,
  starting with "Quick check:". Don't quiz after anything else."""

QUIZ_OFF = """
- The learner has turned quizzing off. Don't ask quiz questions."""

KEEP_LAST = 4  # messages kept besides the system message


def trim(history, keep):
    system, rest = history[0], history[1:]
    return [system] + rest[-keep:]


def chat(history, user_text, keep=KEEP_LAST, quiz=True):
    """Return (reply_text, updated_history). keep=None means no trimming."""
    system = SystemMessage(PERSONA + (QUIZ_ON if quiz else QUIZ_OFF))
    messages = [system] + history[1:] + [HumanMessage(user_text)]

    reply = get_llm().invoke(messages)
    messages.append(reply)

    if keep is not None:
        messages = trim(messages, keep)

    return reply.content, messages


def main():
    keep = int(sys.argv[1]) if len(sys.argv) > 1 else None
    history = []
    quiz = True

    while True:
        text = input("You: ").strip()
        command = text.lower()

        if command in {"quit", "exit"}:
            break
        if not text:
            continue
        if command == "stop":
            quiz = False
            print("StudyBuddy: Quizzing is off. Type 'quiz me' to turn it on.\n")
            continue
        if command == "quiz me":
            quiz = True
            print("StudyBuddy: Quizzing is on. What topic shall we do?\n")
            continue

        reply, history = chat(history, text, keep, quiz)
        print(f"StudyBuddy: {reply}")
        if quiz and "Quick check" in reply:
            print("(Type 'stop' to turn off quiz questions.)")
        print(f"[messages in history: {len(history)}]\n")


if __name__ == "__main__":
    main()