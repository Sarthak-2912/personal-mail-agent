# 📧 Personal AI Gmail Agent

An AI-powered Gmail assistant built with **Langflow**, **Groq LLM**, and the **Gmail API**.

The assistant can:

- 📥 Read today's emails
- 🔍 Search emails
- 📖 Read complete email threads
- 👥 Search contacts from a local employee directory
- ✍️ Draft professional emails
- 📤 Send emails after explicit confirmation
- 💬 Draft replies to existing emails
- ↩️ Send replies to existing email conversations

---

# Features

## Email Reading

- Read today's emails
- Read unread emails
- Search emails by sender, subject, or keywords
- Read complete email threads

---

## Contact Directory

Search contacts stored in the local SQLite database.

Examples:

- Find Shivani
- Show IT department contacts
- Who works in HR?

---

## Email Composition

Compose professional emails using Groq LLM.

Example:

> Draft an email to Shivani saying tomorrow is work from home.

The assistant will

1. Find the recipient
2. Generate a professional email
3. Ask for confirmation
4. Send only after confirmation

---

## Email Reply

Reply to existing email conversations.

Example:

> Reply to this email saying I acknowledge.

The assistant

1. Uses the currently opened email
2. Drafts a reply
3. Waits for confirmation
4. Sends the reply

---

# Tech Stack

- Python 3.12+
- Langflow
- Groq API
- Gmail API
- Google OAuth2
- SQLite
- SQLAlchemy
- LangChain

---

# Project Structure

```
personal-mail-agent/
│
├── auth/
├── components/
├── config/
├── database/
├── gmail/
├── services/
├── tools/
├── tests/
│
├── app.py
├── requirements.txt
├── .env
└── README.md
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/personal-mail-agent.git

cd personal-mail-agent
```

---

## Create Virtual Environment

Windows

```bash
python -m venv .venv
```

Activate

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file.

Example

```env
DATABASE_URL=sqlite:///database/database.db

SESSION_SECRET=your_secret_key

GROQ_API_KEY=your_groq_api_key

GOOGLE_CLIENT_ID=

GOOGLE_CLIENT_SECRET=

GOOGLE_REDIRECT_URI=
```

---

# Gmail API Setup

## 1 Enable Gmail API

Open Google Cloud Console.

Create a project.

Enable

- Gmail API

---

## 2 Configure OAuth

Create an OAuth Client ID.

Desktop Application

Download

```
credentials.json
```

Place it inside the project root.

---

## 3 Authenticate

Run

```bash
python login.py
```

Authenticate your Gmail account.

The OAuth credentials will be stored locally.

---

# Database

Create the SQLite database.

```bash
python database/init_db.py
```

Populate contacts.

```bash
python database/seed_contacts.py
```

---

# Running Langflow

Start Langflow

```bash
langflow run
```

Open

```
http://127.0.0.1:7860
```

Import the flow.

Authenticate Gmail.

Start chatting.

---

# Example Queries

Read Emails

```
What are today's emails?
```

```
Show unread emails.
```

```
Open emails from Groq.
```

---

Search

```
Search emails from LinkedIn.
```

```
Open today's Axis Bank email.
```

---

Contacts

```
Who is in HR?
```

```
Find Shivani.
```

---

Draft Email

```
Draft an email to Shivani saying tomorrow is work from home.
```

---

Send Email

```
Yes
```

---

Reply

```
Reply to this email saying I acknowledge.
```

---

Send Reply

```
Yes
```

---

# Security

This project never sends emails without explicit user confirmation.

OAuth credentials remain local.

Secrets are stored using environment variables.

---

# Architecture

```
User
      │
      ▼
 Langflow Agent
      │
 Groq LLM
      │
 Gmail Tools
      │
 Gmail API
```

The agent uses custom Langflow tools for

- Reading emails
- Searching emails
- Contact lookup
- Draft generation
- Email sending
- Reply drafting
- Reply sending

---

# Future Improvements

- Smart Router integration
- Multi-agent architecture
- Email summarization
- Attachment support
- CC/BCC support
- HTML email support
- Calendar integration
- Meeting scheduling
- RAG over mailbox

---

# Author

**Sarthak Bhardwaj**

Built as part of an AI Agent project during an internship at Ernst & Young (EY).