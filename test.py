from studybuddy.llm import get_llm

question = "Explain a SQL JOIN in 3 short lines."
roles = {
    "teacher": "You are a patient teacher for absolute beginners.",
    "examiner": "You are a strict examiner. Be blunt and precise.",
    "cricket friend": "You are a friend who explains everything with cricket examples.",
}

# same question with three different system messages
for name, system in roles.items():
    reply = get_llm().invoke([("system", system), ("human", question)])
    print(f"\n--- {name} ---\n{reply.content}")

# role at temperature 0 and 1
for temp in (0, 1):
    for run in (1, 2):
        reply = get_llm(temperature=temp).invoke(
            [("system", roles["cricket friend"]), ("human", question)]
        )
        print(f"\n--- temperature {temp}, run {run} ---\n{reply.content}")