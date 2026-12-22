# Day 2: Set Up and First LLM Call

## Objective
Set up a clean Python workspace, connect to an LLM through LangChain, and see how system messages and temperature change its answers.

## What I built
- `studybuddy/llm.py`: a `get_llm()` function that returns the chat model (`openai/gpt-oss-120b` on Groq)
- `test.py`: a script to compare roles and temperatures
- `.env.example`, `.gitignore` and `requirements.txt`

## Steps I followed
1. Created and activated a virtual environment (`.venv`)
2. Installed `langchain`, `langchain-groq` and `python-dotenv`
3. Created a Groq API key and stored it in `.env`
4. Checked that Git ignores `.env`
5. Wrote `get_llm()` and made my first LLM call
6. Ran `test.py` to compare the answers

## What test.py does
It asks the same question every time: "Explain a SQL JOIN in 3 short lines."

### Roles
A role is set by the system message, which tells the model how to behave. I used three to see how the answer changes when the question stays the same.

| Role | Instruction | What I noticed |
|---|---|---|
| Teacher | Patient, for absolute beginners | Simple explanation of the join types |
| Examiner | Strict, blunt and precise | Short, with technical terms |
| Cricket friend | Cricket examples | Used squads and batting partnerships |

### Temperature
Temperature controls how much the model varies its word choices.

- **0:** picks the most likely words, so answers are steady
- **1:** allows more variety, so answers can differ between runs

I ran the cricket friend twice at each setting, to compare runs with the same setting.

## Conclusions
- The system message changed the tone and style of the answer.
- At temperature 0, both runs were identical.
- At temperature 1, the wording and the joins covered changed.
- I would use a low temperature for consistent revision notes and a higher one for fresh examples.
- This was a small test, so identical answers at temperature 0 are not guaranteed every time.