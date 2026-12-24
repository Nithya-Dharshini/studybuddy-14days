from pydantic import BaseModel, Field

class Flashcard(BaseModel):
    question: str = Field(description="A short question")
    answer: str = Field(description="A one-line answer")

class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]

class QuizQuestion(BaseModel):
    question: str = Field(description="A clear multiple-choice question")
    options: list[str] = Field(description="Exactly four different options")
    correct_index: int = Field(description="Index of the correct option, 0 to 3")

class Quiz(BaseModel):
    topic: str
    questions: list[QuizQuestion]

def is_valid(q: QuizQuestion) -> bool:
    return len(set(q.options)) == 4 and len(q.options) == 4 and 0 <= q.correct_index <= 3