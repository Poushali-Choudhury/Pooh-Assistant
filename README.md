# POOH – Personal Agentic AI Learning Assistant

POOH is a modular offline AI assistant designed for learning, knowledge retrieval, and intelligent educational interaction. The project focuses on building a personalized AI system capable of understanding user-provided materials such as research papers, study notes, books, and technical documents, then explaining concepts in a storytelling and human-friendly manner.

The assistant is being developed as a scalable agentic AI system with modular workflows, semantic retrieval, persistent memory, and future local LLM integration.

---

# Features

## Current Features

- Multi-agent architecture
- LangGraph workflow orchestration
- PDF, TXT, and Markdown document support
- Semantic document retrieval
- Story-style educational explanations
- Persistent conversational memory
- Task management system
- Streamlit user interface
- Modular and scalable codebase
- Local/offline-first design

---

# Agentic Workflow

```text
User Input
↓
Supervisor Agent
↓
├── Tutor Agent
├── Memory Agent
├── Task Agent
↓
Retriever + Story Engine
↓
Final Response
```

---

# Current Architecture

## Supervisor Agent

Routes user queries to the appropriate workflow:

- tutoring
- memory retrieval
- task handling

## Tutor Agent

Handles educational interaction by:

- retrieving relevant document chunks
- generating story-based explanations
- simplifying technical concepts

## Memory Agent

Maintains persistent interaction history using JSON storage.

## Task Agent

Manages daily tasks including:

- task creation
- task listing
- completion tracking

## Retriever

Performs contextual search across uploaded documents using:

- TF-IDF retrieval
- semantic embeddings (in progress)

## Story Engine

Transforms retrieved technical content into:

- readable explanations
- narrative learning flow
- educational summaries

---

# Supported File Types

Currently supported:

- PDF
- TXT
- MD

Planned:

- DOCX
- EPUB
- Web articles

---

# Tech Stack

- Python
- Streamlit
- LangGraph
- Scikit-learn
- Sentence Transformers
- JSON Storage
- Git & GitHub

---

# Folder Structure

```text
POOH_assistant/
│
├── agents/
│   ├── tutor_agent.py
│   ├── supervisor_agent.py
│   ├── memory_agent.py
│   └── task_agent.py
│
├── core/
│   ├── retriever.py
│   ├── semantic_retriever.py
│   └── story_engine.py
│
├── graph/
│   ├── nodes.py
│   ├── state.py
│   └── workflow.py
│
├── data/
│   ├── materials/
│   └── memory/
│
├── app.py
├── pooh_assistant.py
└── README.md
```
