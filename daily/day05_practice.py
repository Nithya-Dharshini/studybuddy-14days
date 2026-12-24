from pydantic import BaseModel, Field
from studybuddy.llm import get_llm

class Flashcard(BaseModel):
    question: str = Field(description="A short question")
    answer: str = Field(description="A one-line answer")

class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]

card_maker = get_llm().with_structured_output(FlashcardSet)
result = card_maker.invoke("Make 5 beginner flashcards about SQL joins.")

for card in result.cards:
    print("Q:", card.question)
    print("A:", card.answer, "\n")