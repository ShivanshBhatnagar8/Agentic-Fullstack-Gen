# Agentic AI Full-Stack App Generator (Terminal-Based)

This project is a **terminal-based Python Agentic AI** tool that automatically scaffolds a **full-stack application** using:

- **Backend:** Node.js (Express)
- **Frontend:** React
- **AI Agent:** Creates boilerplate code and project structure

You interact with it entirely through the **command line / terminal**.

---

## Features

- Terminal-based AI agent – runs directly in your terminal.
- Generates backend (Node.js + Express) and frontend (React) apps.
- Creates routes, components, and APIs automatically.
- Keeps backend and frontend separated for easy deployment.
- Supports `.env` configuration for secrets and API keys.

---

## Requirements

- [Python 3.10+](https://www.python.org/)
- [Node.js 18+](https://nodejs.org/)
- [npm](https://docs.npmjs.com/) or [yarn](https://yarnpkg.com/)

---

## Setup

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd <your-repo-folder>
```

### 2. Create & Activate Virtual Environment

```bash
python -m venv .venv

# On Linux/Mac
source .venv/bin/activate

# On Windows (PowerShell)
.venv\Scripts\activate
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```ini
# Required for AI agent
OPENAI_API_KEY=your_openai_api_key_here

```

⚠️ **Never commit `.env`** – it contains sensitive information.

### 5. Run the AI Agent (Terminal-Based)

```bash
python main.py
```

The program will:

1. Read your `.env` file.
2. Ask questions in the terminal (project name, stack, features).
3. Generate the full-stack app (backend + frontend) in a new folder.

---

## Running the Generated App

### Backend (Node.js / Express)

```bash
cd backend
npm install
npm start
```

Runs at: **http://localhost:5000**

### Frontend (React)

```bash
cd frontend
npm install
npm run dev   # (for Vite)
```

Runs at: **http://localhost:5173** (Vite).

---

## Project Structure (after generation)

```
project-root/
│── main.py
│── requirements.txt
│── .venv/
│── .gitignore
│── README.md
│── .env
│── generated-app/
    ├── backend/   # Node.js API
    └── frontend/  # React app
```

---

## Cleaning Up

To remove generated apps:

```bash
rm -rf backend frontend
```

---

## Example requirements.txt

```
openai
python-dotenv
requests
```

Install with:

```bash
pip install -r requirements.txt
```

---

## Notes

- This is a **terminal-based tool** – no GUI, everything happens in CLI.
- Always activate `.venv` before running `main.py`.
- `.env` file is **mandatory** for setting your API key.
- Each generated Node.js app manages its own `node_modules`.
