## GitHub Webhook Event Service

- A lightweight event-driven service built with FastAPI to receive, persist, and visualize GitHub webhook events.
- The system exposes a local API securely via ngrok, enabling real-time webhook integration during development.
- This project demonstrates core concepts of event-driven architecture, API design, and DevOps tooling.

## 📌 Overview

### Modern systems rely on webhooks to react to external events.
- This service acts as an event ingestion layer that:

- receives GitHub webhook events

- extracts relevant commit metadata

- persists event data

- exposes a simple UI for visualization

## 🧩 System Architecture
```GitHub Repository
        │
        │ Webhook Event (Push / Commit)
        ▼
Public Endpoint (ngrok)
        │
        ▼
FastAPI Webhook Service
        │
        ├── Event Parsing & Validation
        ├── Persistent Storage (JSON)
        └── Web UI Rendering (HTML)
```

## 🛠️ Technology Stack
1. Backend API	 -> FastAPI (Python)
2. Webhook Source -> GitHub Webhooks
3. Tunneling -> ngrok
4.Storage ->	JSON (extensible to DB)
5. Frontend ->	HTML + Jinja2
6. Runtime	Uvicorn

## 📂 Project Structure
```github-webhook-event-service/
│
├── templates/
│   └── index.html          # UI for event visualization
│
├── app.py                   # FastAPI webhook handler
├── web_hook.json            # Persistent event store
├── requirements.txt
└── README.md 
```

## ⚙️ Installation & Setup
1️⃣ Clone Repository

-  ``git clone https://github.com/<your-username>/github-webhook-event-service.git ``

-  `` cd github-webhook-event-service ``

2️⃣ Install Dependencies

- ``pip install fastapi uvicorn python-dateutil``

3️⃣ Start FastAPI Server

 - ``uvicorn app:app --reload``

### Service runs at: ``http://localhost:8000``

4️⃣ Expose Local Server Using ngrok

1. Authenticate ngrok:

   ``ngrok config add-authtoken <YOUR_TOKEN> ``


2. Create tunnel:

   ``ngrok http 8000``


3. Example public URL:

   ``https://xxxxxx.ngrok-free.app``

5️⃣ Configure GitHub Webhook

  #### GitHub Repository → Settings → Webhooks → Add webhook

1. Payload URL:

   ``https://xxxxxx.ngrok-free.app/github-webhook``


2. Content type:

   ``application/json``


3. Events:

- Push events ✅

## 📥 Event Data Model

### Extracted fields from webhook payload:
```
{
  "repository_name": "example-repo",
  "owner": "example-user",
  "commit_message": "Refactor API layer",
  "time": timestamp
}
```
## 🖥️ Web Interface

- The UI displays persisted webhook events in real time:

  ``http://localhost:8000``

## 🧠 Key Concepts Demonstrated

 - Event-driven architecture

- Webhook-based integration

- API gateway pattern (via ngrok)

- Data persistence

- Local-to-public tunneling

- Backend + frontend integration

- DevOps workflow simulation
