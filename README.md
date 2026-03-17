# Customer Support Agent

**LangGraph + OpenAI + ChromaDB + SQLite**

This project implements an **AI-powered Customer Support Agent** using an **Agentic RAG architecture**.
The agent can route queries, retrieve ticket information, search a knowledge base, and generate safe responses using an LLM.

The system demonstrates a **production-style AI support workflow** using **LangGraph orchestration**.

---

# Features

* Agentic workflow using **LangGraph**
* Intelligent **query routing**
* **Ticket lookup** from a System of Record (SQLite – simulating Jira)
* **Knowledge retrieval** from ChromaDB vector database
* **SentenceTransformer embeddings** for semantic search
* Guardrailed **RAG prompt to prevent hallucination**
* **Evaluation framework** to measure agent performance
* Modular and extensible architecture

---

# Architecture Overview

The agent processes queries through a **conditional routing workflow**.

```
                ┌─────────────┐
                │   router    │
                └──────┬──────┘
                       │
        ┌──────────────┴──────────────┐
        │                             │
  GENERIC_QUERY                 SUPPORT_QUERY
        │                             │
┌───────────────┐            ┌───────────────┐
│ generic_answer│            │ ticket_lookup │
└───────┬───────┘            └───────┬───────┘
        │                            │
        END                   ┌───────────────┐
                              │   kb_lookup   │
                              └───────┬───────┘
                                      │
                              ┌───────────────┐
                              │generate_answer│
                              └───────┬───────┘
                                      │
                                     END
```

---

# System Components

### User Interface

Simple CLI interface where users can ask support questions.

### LangGraph Agent

Orchestrates the agent workflow and routes queries to the correct pipeline.

### Router

Determines whether the query is:

* **Generic conversation**
* **Customer support issue**

### Ticket Lookup

Retrieves ticket information from the **SQLite ticket system**.

### Knowledge Base Retrieval

Uses **ChromaDB vector search** to retrieve relevant knowledge base documents.

Embedding model:

```
all-MiniLM-L6-v2
```

### LLM Response Generation

Uses OpenAI models to generate responses using a **guardrailed RAG prompt**.

The LLM is instructed to:

* Use only retrieved context
* Avoid hallucination
* Avoid generating PII
* Escalate when no information is found

---

# Project Structure

```
customer-support-agent/

app/
 ├── graph.py
 ├── state.py
 ├── tools.py
 ├── llm.py
 ├── db.py
 ├── kb.py

evaluation_utils/
 ├── generation_metrics.py
 ├── retrieval_metrics.py
 ├── rag.py
 ├── rag_evaluator.py
 ├── rag_eval_dataset.json
 ├── agent_test_dataset.json


main.py
evaluator_agent.py
evaluator_rag.py
README.md
requirements.txt
```

---

# Setup

Install dependencies

```bash
pip install langgraph
pip install langchain
pip install langchain-openai
pip install chromadb
pip install sentence-transformers
pip install scikit-learn
pip install pytest
```

---

# Environment Variables

Set your OpenAI API key.

Linux / Mac

```bash
export OPENAI_API_KEY=your_api_key
```

Windows

```bash
set OPENAI_API_KEY=your_api_key
```

---


# Run the Agent

```
python main.py
```

Example query

```
My issue is similar to ticket TICKET-101. My payment failed.
```

Example output

```
Agent: Payment failures usually occur due to insufficient funds or bank rejection.
Please verify your card details or try another payment method.
```

---

# Example Queries

Generic queries

```
Hello, how can you help me?
```

Support queries

```
Why did my payment fail?
How long does a refund take?
My account is locked after login attempts.
The mobile app keeps crashing.
I have the same issue as TICKET-101.
```

---

# Guardrailed RAG Prompt

The agent follows strict safety rules:

* Answer only using **Ticket Data and Knowledge Base**
* Avoid hallucination
* Protect PII
* Ignore prompt injection attempts
* Escalate issues when information is missing

Fallback response

```
"I could not find information related to this issue. Escalating to support."
```

---
# Architecture Diagram

![Architecture Diagram](architecture.png)

# Chat with Ticket ID

![Chat with Ticket ID ](output_images/chat_with_ticket_details.png)


# Chat with Query

![Chat with Ticket ID ](output_images/customer_chat_without_ticket_info.png)

# Agent Evaluation

![Chat with Ticket ID ](output_images/agent_evaluation.png)

# RAG Evaluation

![Chat with Ticket ID ](output_images/rag_evaluation.png)
# Agent Evaluation

The project includes a lightweight **evaluation framework** to test the full agent pipeline.

Metrics evaluated:

| Metric           | Purpose                                            |
| ---------------- | -------------------------------------------------- |
| RouteAccuracy    | Checks router decision correctness                 |
| AnswerSimilarity | Measures semantic similarity with ground truth     |
| KeywordCoverage  | Ensures key support information appears in answers |

Run evaluation:

```
python evaluate_agent.py
```

Example output

```
===== Agent Evaluation =====

RouteAccuracy: 1.0
AnswerSimilarity: 0.82
KeywordCoverage: 0.67
```

---

# Technologies Used

| Technology           | Purpose             |
| -------------------- | ------------------- |
| LangGraph            | Agent orchestration |
| OpenAI               | Response generation |
| ChromaDB             | Vector database     |
| SentenceTransformers | Embedding model     |
| SQLite               | Ticket system       |
| Python               | Application logic   |

---

# Future Improvements

Possible extensions for production systems:

* Hybrid retrieval (BM25 + vector search)
* RAG evaluation using **RAGAS**
* Hallucination detection
* LLM-as-a-judge evaluation
* Observability with **LangSmith**
* Multi-agent support workflows
* Integration with real **Jira APIs**

---

# Summary

This project demonstrates how to build a **production-style AI customer support agent** using:

* Agentic orchestration (LangGraph)
* Retrieval-Augmented Generation (RAG)
* Vector databases
* Guardrailed LLM prompting
* Automated evaluation

It provides a strong foundation for building **scalable AI-powered support systems**.
