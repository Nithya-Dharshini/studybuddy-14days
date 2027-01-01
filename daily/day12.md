# Day 12: Introduction to n8n

## Goal
Build my first n8n workflow: fetch a Wikipedia summary, keep the fields I need, and turn the text into 3 StudyBuddy revision bullets.

## What has been done till now
- **Days 1 to 3:** set up the project and called open and closed models.
- **Days 4 to 7:** built chains, structured output, chat memory and a Streamlit app (v0.1).
- **Days 8 to 11:** built RAG over my SQL notes: load, split, embed, store, retrieve and answer with sources.

## What we are doing today
Rebuilding a simple prompt chain visually in n8n, running locally on my Mac (Node v24.13.0, n8n 2.50.24).

## Key ideas
- **n8n** is a workflow tool where each step is a node and the lines between nodes carry data.
- **Triggers** start a workflow (Manual, Schedule, Webhook, Chat). **Action nodes** do the work after it starts.
- **JSON items:** nodes pass along a list of items, and each item holds JSON fields. My workflow carried 1 item.
- **Expressions** such as `{{ $json.title }}` read a field from the incoming item.
- **Credentials** store API keys in n8n, separately from the node settings.
- **Root nodes and sub-nodes:** the Basic LLM Chain is a root node, and the Groq Chat Model plugs into it as a sub-node.
- **Other essential nodes** (not used today): IF / Switch for branching, Merge for joining branches and Code for custom logic.

| In Python (Days 4 to 11) | In n8n |
|---|---|
| Chain, agent, vector store | Root nodes |
| Model, memory, tools, embeddings | Sub-nodes |

## What I did and why

```mermaid
flowchart LR
    A[Manual Trigger] --> B[HTTP Request]
    B --> C[Edit Fields]
    C --> D[Basic LLM Chain]
    E[Groq Chat Model] -. model .-> D
```

![n8n workflow with successful runs](day12.png)

| Node | What I set | Why |
|---|---|---|
| Manual Trigger | Default | Run on demand while testing |
| HTTP Request | GET the Join (SQL) summary | Fetch the source text |
| Edit Fields | Kept `title` and `extract` | Send the model only what it needs |
| Basic LLM Chain | StudyBuddy prompt | Turn the text into revision bullets |
| Groq Chat Model | `openai/gpt-oss-120b` | Same model as my Python code |

URL:

```
https://en.wikipedia.org/api/rest_v1/page/summary/Join_(SQL)
```

Edit Fields expressions:

```
title   = {{ $json.title }}
extract = {{ $json.extract.slice(0, 800) }}
```

Prompt:

```
You are StudyBuddy, a study assistant for SQL (MySQL).
Turn the text below into exactly 3 short bullet points for revision.
Use only the information in the text.

Title: {{ $json.title }}
Text: {{ $json.extract }}
```

Workflow file: [`n8n/day12-intro-workflow.json`](../n8n/day12-intro-workflow.json)

## Problems I hit
- **Edit Fields returned `null`:** it was not connected to HTTP Request. A green tick only meant the node ran, not that it had data.
- **npm warnings on first run:** n8n still installed and started.
- **Node version:** the task sheet said 18+, but current n8n needs 20.19 to 24.x.

## Findings and conclusions
The model returned 3 bullets:

- A JOIN clause combines columns from one or more tables into a new table, matching rows on common fields.
- It mirrors the join operation in relational algebra, stitching together records with matching fields.
- Common JOIN types are INNER, LEFT OUTER, RIGHT OUTER, FULL OUTER, and CROSS (among others).

Checking them:
- "Matching rows on common fields" does not apply to CROSS JOIN, which pairs every row with every row.
- MySQL has no FULL OUTER JOIN. The bullet lists it because the prompt limits the model to the Wikipedia text.

**Conclusion:** n8n makes the data flow easy to see and debug. Python gives more control and is easier to review line by line.

## What I learnt
- Connections decide what data a node can read.
- Checking each node's input and output is the quickest way to debug.
- A grounded prompt still needs its output checked.

Source text: Wikipedia, "Join (SQL)".