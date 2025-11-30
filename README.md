# Typify: AI-Powered Personality Engine & Social Graph (Lite)

**Live production site:** [typifyai.com](https://typifyai.com/)  
**Status:** Active Production (~100 Discord Servers, ~1,000+ Users)

This repository is a **Lite / Public** version of the Typify codebase.  
The full production implementation (~7–8k LOC) is kept private to protect proprietary logic and user data.

---

## Overview

Typify is a Discord bot and Web Dashboard that leverages Large Language Models (LLMs) and psychometrics to analyze user communication patterns. It generates deep psychological profiles (e.g., MBTI, OCEAN, Enneagram) and uses a **custom vector-based matching algorithm** to connect users based on psychological compatibility.

This repository demonstrates:
- **Architecture:** Class-based Discord Cogs structure and Flask integration.
- **Matching Logic:** The mathematical shape of a vector similarity algorithm (cosine similarity + weights).
- **Analysis Pipeline:** The skeleton of an LLM-based profiling workflow.

Sensitive details (full prompts, specific weights, data pipelines, and user data) are deliberately **redacted**.

---

## Scalability & Privileged Intents

The production bot is currently capped at around 100 servers due to Discord's **Privileged Gateway Intent** requirements (specifically the Message Content Intent required for passive analysis).

I am currently managing the formal verification process with Discord to expand capacity, as organic demand has reached the unverified limit.

---

## Key Features (Production)

### 1. "Connect" Algorithm (Vector Matching)

A proprietary matching system that:
1. Ingests user personality metrics (OCEAN, HEXACO, IQ estimates, etc.).
2. Vectorizes profiles into high-dimensional space using NumPy.
3. Calculates **Cosine Similarity** and applies **Z-Score Normalization** to rank potential matches.
4. Applies weighted biases based on psychological compatibility theory and safety constraints.

This Lite repo includes a simplified version that illustrates the **shape** of the algorithm without exposing the full proprietary implementation.

### 2. Dynamic Analysis Engine

- **Passive:** Scrapes message history to detect linguistic patterns.
- **Active:** Runs an interactive questionnaire via Discord threads.
- **Hybrid:** Combines both data streams for higher-confidence profiles.

In this Lite repo, only the **skeleton** is shown; proprietary prompting and scoring logic are hidden.

---

## Tech Stack

- **Language:** Python 3.9+
- **Discord:** `discord.py` (hybrid command tree)
- **Web:** Flask (Authlib for OAuth2)
- **AI/NLP:** OpenAI API (GPT-4 family), NLTK, SciPy/NumPy
- **Database:** MySQL (connection pooling)
- **Async (production):** Celery + Redis
- **Infra:** Linux hosting (systemd/Gunicorn for web, separate bot process)

---

## Quick Start (Lite Repo)
```bash
git clone https://github.com/<your-username>/typify-ai-lite.git
cd typify-ai-lite
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # then edit .env with your own values
```

### Run the Discord bot
```bash
python -m bot.main
```

### Run the web dashboard (demo)
```bash
cd web
python app.py
```

---

## Notes

* This repository is intentionally **sanitized**.
* It demonstrates how the production system is structured without exposing:
  * real prompts
  * real weights
  * real DB schema
  * tokens or credentials
* The full private codebase is available for discussion / screen-sharing in interview contexts.