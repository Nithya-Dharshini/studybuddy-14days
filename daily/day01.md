# Day 1

## What is an AI agent?
An AI agent is a program that takes input, thinks and acts to complete  task in autonomous way using tools, memory and knowledge. A chatbot mainly just replies to what we ask.

## AI, ML, DL and GenAI circles
![AI, ML, DL and GenAI circles](circles.png)

- **AI** is the biggest circle: machines doing tasks that seem to need intelligence. Examples: Deep Blue, a noughts and crosses computer opponent.
- **ML** is inside AI: the machine learns patterns from data. Examples: Naive Bayes spam filter, house price regression.
- **DL** is inside ML: it uses neural networks with many layers. Examples: Face ID, speech recognition.
- **GenAI** is inside DL: it creates new content. Examples: ChatGPT, Gemini.

## Same question twice
I asked Claude: "Explain the difference between WHERE and HAVING in SQL, with an example"

Both times the main idea was the same: WHERE filters rows before grouping, and HAVING filters groups after aggregation.

What changed was the wording, layout, example data and results. The first answer also mentioned that some databases allow non-aggregate conditions in HAVING. So the answers were not identical, but I didn't find any contradiction.

## Hallucination I found
I asked Meta AI: "How many cities, municipalities, town panchayats and revenue taluks are there in Madurai district as of December 2026? List their names and classify them under the correct administrative category."

**What it said:** It gave ranges instead of exact numbers (3 to 4 municipalities, 10 to 11 taluks, roughly 9 to 12 town panchayats). It suggested Thiruparankundram might be a municipality and added Vilacheri as a possible town panchayat. It also mentioned government handbooks without any edition or page.

**What is actually true:**
- 1 corporation: Madurai
- 3 municipalities: Melur, Thirumangalam, Usilampatti
- 9 town panchayats: A. Vallalapatti, Alanganallur, Elumalai, Palamedu, Paravai, Peraiyur, Sholavandan, T. Kallupatti, Vadipatti
- 11 taluks: Madurai North, Madurai West, Madurai East, Madurai South, Thirupparankundram, Vadipatti, Melur, Usilampatti, Thirumangalam, Peraiyur, Kalligudi

Source: https://madurai.nic.in/district-profile/

**What I learned:** Hedging does not fix hallucination. Ranges like “3 to 4” and “roughly 9 to 12”, plus one invented name and two invented uncertainties, make a wrong list look cautious. A real answer needs exact counts, exact names, and a checkable official source.