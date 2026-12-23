import time
from studybuddy.llm import get_llm
from langchain_ollama import ChatOllama

models = {
    "Groq large": get_llm(temperature=0, model="openai/gpt-oss-120b"),
    "Groq small": get_llm(temperature=0, model="openai/gpt-oss-20b"),
    "Local": ChatOllama(model="llama3.2", temperature=0, num_predict=1024),
}

prompts = [
    "Explain a SQL JOIN to a beginner in 3 sentences.",
    "Write a MySQL query for the second highest salary in employees(name, salary).",
    "What is the difference between WHERE and HAVING? Give one example.",
]

models["Local"].invoke("hi")  # load the local model before timing

for prompt in prompts:
    for name, model in models.items():
        start = time.time()
        answer = model.invoke(prompt).content
        print(f"\n--- {name} | {time.time() - start:.1f}s | {prompt}\n{answer}")