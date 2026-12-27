from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

llm = get_llm()
parser = StrOutputParser()

# Step 1: explain a topic at a chosen level
explain_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You explain topics to a {level} learner in under 120 words. "
     "Plain text only, no tables or headings. "
     "For school: everyday analogy, no jargon. "
     "For college: correct terms and one short example. "
     "For professional: trade-offs and common pitfalls, skip the basics. "
     "Use MySQL syntax in any SQL example."),
    ("human", "Explain {topic}."),
])
explain_chain = explain_prompt | llm | parser

# Step 2: turn the explanation into revision points
points_prompt = ChatPromptTemplate.from_template(
    "Turn this into exactly 3 revision bullet points. "
    "Each is one line of at most 20 words, with no sub-bullets or code:\n\n{text}"
)
study_chain = (
    explain_chain
    | (lambda text: {"text": text})  # reshape the string for the next prompt
    | points_prompt
    | llm
    | parser
)

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, Quiz

def make_flashcards(topic: str, n: int = 5) -> FlashcardSet:
    prompt = ChatPromptTemplate.from_template(
        "Make {n} beginner flashcards about {topic}. Use MySQL only."
    )
    chain = prompt | get_llm().with_structured_output(FlashcardSet)
    return chain.invoke({"topic": topic, "n": n})

def make_quiz(topic: str, n: int = 3) -> Quiz:
    prompt = ChatPromptTemplate.from_template(
        "Write {n} beginner multiple-choice questions about {topic}. Use MySQL only. "
        "Each has exactly four options and one correct answer."
    )
    chain = prompt | get_llm().with_structured_output(Quiz)
    return chain.invoke({"topic": topic, "n": n})

if __name__ == "__main__":
    # Challenge: the same topic at different levels
    for level in ["school", "college", "professional"]:
        print(f"\n=== {level} ===")
        print(explain_chain.invoke({"level": level, "topic": "SQL joins"}))

    # Run the two-step chain on three topics
    names = ["SQL joins", "SQL GROUP BY", "SQL indexes"]
    inputs = [{"level": "college", "topic": t} for t in names]
    results = study_chain.batch(inputs, config={"max_concurrency": 2})

    for name, result in zip(names, results):
        print(f"\n=== {name} ===\n{result}")