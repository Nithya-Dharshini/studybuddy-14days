# StudyBuddy
StudyBuddy is an AI study assistant that I'm building over 14 days to help me learn SQL for data roles. By the end of the challenge, it should explain SQL concepts at my level, turn them into revision points, flashcards and quiz questions, and remember our conversation. It will answer questions from my own SQL notes and documents, show the source page, and say "I don't know" when the notes don't cover the question. I'll start with simple LLM workflows and a web app, then add retrieval-augmented generation (RAG) and agents built with n8n.


## Run it

```bash
pip install -r requirements.txt
cp .env.example .env   # then add your Groq key
streamlit run app.py
```

**StudyBuddy v0.1:** a Streamlit app that chats about SQL, turns a topic into revision points and makes flashcards.

![StudyBuddy v0.1](daily/day07.png)