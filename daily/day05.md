# Day 5: Structured Output (Flashcards and Quizzes)

## Goal
Make the model return clean, checked data instead of free text, so StudyBuddy can create flashcards and run a scored quiz on **SQL joins**.

## What has been done till now
| Day | Work |
|---|---|
| 1 | Set up the `studybuddy-14days` project and chose SQL as the topic |
| 2 | Created a virtual environment, made the first LLM call with LangChain and Groq, added `get_llm()` |
| 3 | Explored open and closed models, added the `LLM_PROVIDER` switch |
| 4 | Built `explain_chain` and `study_chain` with prompt templates and tried `.batch()` |

## What are we doing today
- Describing the shape of the data with Pydantic models
- Using `with_structured_output()` to get Python objects back
- Adding `make_flashcards(topic)` and `make_quiz(topic)`
- Running a quiz in the terminal that keeps score

## Key ideas
- **Free text is hard for code to use.** Code cannot reliably find where a question ends and an answer begins.
- **Pydantic models** define fixed fields, and each field description guides the model.
- **Structured output** returns an object, such as `card.question`, instead of a block of text.
- **Validation matters.** A field can have the right type and still hold a wrong value.

## What I did and why

```mermaid
flowchart LR
    A[Topic: SQL joins] --> B[Prompt template]
    B --> C[LLM with structured output]
    C --> D[Pydantic object]
    D --> E{Valid question?}
    E -- Yes --> F[Terminal quiz and score]
    E -- No --> G[Skip it]
```

Flashcards are printed straight from the Pydantic object. The validity check applies to quiz questions.

### 1. Defined the data shapes (`studybuddy/schemas.py`)
**Why:** so every flashcard and question has the same fields.

```python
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
```

### 2. Added the chain functions (`studybuddy/chains.py`)
**Why:** functions can be reused later, for example in the web app.

```python
def make_flashcards(topic: str, n: int = 5) -> FlashcardSet:
    prompt = ChatPromptTemplate.from_template(
        "Make {n} beginner flashcards about {topic}."
    )
    chain = prompt | get_llm().with_structured_output(FlashcardSet)
    return chain.invoke({"topic": topic, "n": n})

def make_quiz(topic: str, n: int = 3) -> Quiz:
    prompt = ChatPromptTemplate.from_template(
        "Write {n} beginner multiple-choice questions about {topic}. "
        "Each has exactly four options and one correct answer."
    )
    chain = prompt | get_llm().with_structured_output(Quiz)
    return chain.invoke({"topic": topic, "n": n})
```

### 3. Built the terminal quiz (`daily/day05_quiz.py`)
**Why:** to check the data really works in code. Only valid questions are asked, and each correct answer adds one point.

```python
questions = [q for q in make_quiz("SQL joins").questions if is_valid(q)]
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
```

Run from the project root:

```bash
python -m daily.day05_quiz
```

## Findings and conclusions
- The quiz ran three times, each with 5 flashcards and 3 questions, and scoring worked.
- The marked correct option was right in all 9 quiz questions.
- Questions repeated across runs. INNER JOIN came up every time.
- Some wording was muddled. "Non-matching left rows are NULL" for RIGHT JOIN is inaccurate: unmatched left rows are dropped, and unmatched right rows get NULL in the left columns.
- The model mentioned FULL OUTER JOIN without saying that MySQL does not support it.

**Conclusion:** structured output makes model replies usable in code, but the content still needs checking.

## What I learnt
- How to describe data with Pydantic models
- How `with_structured_output()` connects to the prompt templates from Day 4
- Why checking values in code is needed
- A correct format does not guarantee a complete or correct answer