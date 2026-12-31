import streamlit as st

from studybuddy.chains import study_chain, make_flashcards, summarise_docs
from studybuddy.chat import chat
from studybuddy.loaders import load_all
from studybuddy.rag import rag_chain, page_label

st.set_page_config(page_title="StudyBuddy", page_icon="📚")
st.title("📑 StudyBuddy")

# 1. Things to remember between reruns
defaults = {"history": [], "messages": [], "view": "chat",
            "notes": "", "cards": None, "summary": "", "rag": None}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# 2. Sidebar
with st.sidebar:
    st.header("Study tools")
    topic = st.text_input("Topic", placeholder="SQL joins").strip()
    level = st.selectbox("Level", ["school", "college", "professional"], index=1)
    explain = st.button("Explain")
    flash = st.button("Flashcards")
    summarise = st.button("Summarise my notes")
    if st.button("Ask my notes"):
        st.session_state.view = "ask"
    if st.button("Back to chat"):
        st.session_state.view = "chat"

if (explain or flash) and not topic:
    st.sidebar.warning("Type a topic first.")
elif explain:
    try:
        with st.spinner("Explaining..."):
            st.session_state.notes = study_chain.invoke(
                {"topic": topic, "level": level})
        st.session_state.view = "explain"
    except Exception as e:
        st.error(f"Could not explain: {e}")
elif flash:
    try:
        with st.spinner("Making flashcards..."):
            st.session_state.cards = make_flashcards(topic)
        st.session_state.view = "cards"
    except Exception as e:
        st.error(f"Could not make flashcards: {e}")
elif summarise:
    try:
        with st.spinner("Reading your notes... this can take a few minutes."):
            st.session_state.summary = summarise_docs(load_all("data"))
        st.session_state.view = "summary"
    except Exception as e:
        st.error(f"Could not summarise: {e}")

# 3. Main area
if st.session_state.view == "explain":
    st.subheader("Revision points")
    st.markdown(st.session_state.notes)

elif st.session_state.view == "cards":
    deck = st.session_state.cards
    st.subheader(f"Flashcards: {deck.topic}")
    for i, card in enumerate(deck.cards, start=1):
        with st.expander(f"{i}. {card.question}"):
            st.write(card.answer)

elif st.session_state.view == "summary":
    st.subheader("Summary of my notes")
    st.markdown(st.session_state.summary)

elif st.session_state.view == "ask":
    st.subheader("Ask my notes")
    with st.form("ask_form"):
        question = st.text_input("Your question")
        submitted = st.form_submit_button("Ask")

    if submitted and question.strip():
        st.session_state.rag = None
        try:
            with st.spinner("Searching your notes..."):
                st.session_state.rag = rag_chain.invoke(question.strip())
        except Exception as e:
            st.error(f"Could not answer: {e}")

    result = st.session_state.rag
    if result:
        st.markdown(f"**Q:** {result['question']}")
        st.markdown(result["answer"])
        if "know from these notes" not in result["answer"]:
            with st.expander("Sources (passages given to the model)"):
                for d in result["docs"]:
                    st.markdown(f"**{d.metadata.get('source')}, page {page_label(d)}**")
                    st.text(d.page_content)

else:
    for m in st.session_state.messages:
        st.chat_message(m["role"]).write(m["content"])

    if prompt := st.chat_input("Ask me anything you are studying"):
        st.chat_message("user").write(prompt)
        try:
            reply, st.session_state.history = chat(
                st.session_state.history, prompt, keep=10)
            st.chat_message("assistant").write(reply)
            st.session_state.messages += [
                {"role": "user", "content": prompt},
                {"role": "assistant", "content": reply},
            ]
        except Exception as e:
            st.error(f"Could not reply: {e}")