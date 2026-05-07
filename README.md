# AURA — Luxury Fashion E-Commerce Ecosystem

> *Quiet luxury on the outside. Engineered system on the inside.*


--- 

## Overview

AURA is a full-stack luxury fashion e-commerce platform built and deployed on **Google Cloud Platform**. It features an AI-powered Concierge (via **Google Vertex AI / Gemini**), a real **Cloud SQL MySQL** database, and a clean multi-page storefront — all containerized with Docker and served via Cloud Run.

This project was built as part of the **Build with AI Agent Builder Camp** by **Google × GeeksForGeeks**, exploring how AI-assisted development (vibe coding) can produce production-grade systems when paired with strong architectural thinking.

---

## Live Project:
"https://aura-web-1010029525811.us-central1.run.app"



---

## Features

- **AI Concierge** — Natural language interface powered by `gemini-1.5-flash` via Vertex AI. Handles product recommendations, queries, and cart tasks through conversation.
- **Product Catalog** — 12 curated luxury items stored in and served from a real database.
- **Persistent Shopping Cart** — State-aware cart across the browsing session.
- **Multi-Page Brand Storytelling** — Dedicated pages for brand identity, collections, and checkout flow.
- **Cloud-Native Architecture** — Fully containerized, deployed on GCP Cloud Run with Cloud SQL backend.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | Vanilla JavaScript, HTML/CSS |
| Database | Cloud SQL (MySQL) via SQLAlchemy + PyMySQL |
| AI / LLM | Google Vertex AI — `gemini-1.5-flash` |
| Containerization | Docker |
| Cloud Platform | Google Cloud Run, Vertex AI API, GCloud SDK |
| ORM | SQLAlchemy |

---

## Project Structure

```
aura-web/
├── backend/
│   ├── main.py              # FastAPI app, routes, startup seeding
│   ├── database.py          # SQLAlchemy engine + session (MySQL / SQLite fallback)
│   ├── models.py            # ProductDB model
│   ├── agent_logic.py       # AI Concierge — Vertex AI (Gemini) integration
│   ├── seed_data.py         # 12 luxury products seeded on startup
│   └── requirements.txt     # Python dependencies
├── frontend/
│   ├── index.html           # Homepage
│   ├── collection.html      # Product catalog page
│   ├── about.html           # Brand story page
│   └── assets/              # CSS, JS, images
├── Dockerfile               # Container configuration
├── .gitignore               # Python, env, DB ignores
└── README.md
```

---

## AI Concierge — How It Works

The Concierge is powered by **Gemini 1.5 Flash** via Google's Vertex AI API. It receives a strict system prompt that instructs it to behave as a high-end luxury fashion advisor. When a user sends a natural language message, the request is routed through `agent_logic.py`, which calls the Vertex AI endpoint and returns a contextual, brand-aligned response.

This replaces the earlier keyword-matching logic with a true LLM collaborator capable of understanding intent, recommending products, and handling multi-turn conversation.

---

## Database Setup

The app uses a **dual-database strategy**:

- **Local development** — defaults to SQLite (no setup needed, file-based)
- **Production (Cloud Run)** — connects to **Cloud SQL MySQL** via the `DATABASE_URL` environment variable

On startup, `main.py` calls the seeding script which checks if the products table is empty and populates it with 12 luxury items if so.



## Running Locally

```bash
# Clone the repo
git clone https://github.com/your-username/aura-web.git
cd aura-web

# Install dependencies
cd backend
pip install -r requirements.txt

# Run the FastAPI server (SQLite used by default)
uvicorn main:app --reload
```

Then open `frontend/index.html` in your browser or serve it with any static server.

---

## Deployment (GCP)

```bash
# Authenticate
gcloud auth login
gcloud config set project YOUR_PROJECT_ID

# Enable required APIs
gcloud services enable run.googleapis.com
gcloud services enable aiplatform.googleapis.com
gcloud services enable sqladmin.googleapis.com

# Build and push Docker image
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/aura-web

# Deploy to Cloud Run
gcloud run deploy aura-web \
  --image gcr.io/YOUR_PROJECT_ID/aura-web \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars DATABASE_URL=YOUR_CLOUD_SQL_URL,GCP_PROJECT_ID=YOUR_PROJECT_ID
```

---

## Key Learnings

- **The prompt is the code.** A senior-level prompt in Agent Builder mode functions as a Technical Requirement Document (TRD) — specifying state management, API contracts, and system behavior. The AI executes the architecture, but the developer's judgment defines it.
- **CLI over Console.** The GCloud SDK is the real power interface for GCP. Authentication, service enablement, deployments — everything is faster and more reproducible in the terminal.
- **Dual-DB pattern.** Using SQLite locally and Cloud SQL in production dramatically simplifies the developer experience without sacrificing production robustness.



## License

MIT License — feel free to fork, build, and extend.