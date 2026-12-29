# Ask My Document: build plan

A user pastes in a text, asks a question, and AI answers using only that text.

**Stack:** Next.js + TypeScript (frontend), Python + FastAPI (backend), PostgreSQL (database), Gemini API (AI)

```
Browser  ->  Next.js (port 3000)  ->  FastAPI (port 8000)  ->  PostgreSQL (port 5433)
                                                           ->  Gemini API
```

## Rules for Claude

- I am building this to learn. Work on **one step at a time**, and stop when that step is done.
- Before writing code, explain in simple words what you will do and why.
- Keep the code small and simple. Do not add features that are not in this plan.
- After each step, tell me how to check it myself, then ask me 2 questions about the code to test my understanding.
- Never put keys or passwords in the code. They go in `.env`, which must be in `.gitignore`.
- Do not commit or push. I do that myself.

## What the app needs

**Tables**

| Table | Columns |
|---|---|
| `documents` | `id`, `title` (max 200), `content`, `created_at` |
| `questions` | `id`, `document_id` (foreign key, indexed), `question`, `answer`, `created_at` |

**API**

| Method | Path | What it does | Errors |
|---|---|---|---|
| GET | `/health` | Returns `{"status": "ok"}` | |
| POST | `/documents` | Saves a title and text (20 to 50,000 characters) | 422 invalid input |
| GET | `/documents` | Lists documents, newest first, without the full text | |
| GET | `/documents/{id}` | One document with its questions | 404 not found |
| POST | `/documents/{id}/ask` | Asks the AI, saves and returns the answer | 404, 422, 502 if the AI fails |

**Pages**

| Page | What it shows |
|---|---|
| `/` | A form to add a document, and the list of documents |
| `/documents/[id]` | The document, earlier questions and answers, and a form to ask |

---

## Step 0: Set up

Install [Python 3.12+](https://www.python.org/downloads/), [Node.js 22+](https://nodejs.org/), [Docker Desktop](https://www.docker.com/products/docker-desktop/) and Git. Get a free Gemini key from https://aistudio.google.com/apikey.

```bash
git clone https://github.com/AdeMaq/ask-my-document.git
cd ask-my-document
code .
```

Put this file in the folder as `PLAN.md`, then ask Claude:

> Read @PLAN.md and follow its rules. Do step 0 only: create a .gitignore for Python, Node.js, Next.js and .env files.

## Step 1: First API

> Do step 1 of @PLAN.md: create a FastAPI app in `backend/` with only the `/health` endpoint and a requirements.txt. Explain what each line does.

Run it on Windows (PowerShell):

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

- [ ] http://localhost:8000/health shows `{"status":"ok"}`
- [ ] http://localhost:8000/docs shows the API page
- [ ] I can explain: what a route is, and what `uvicorn` does

## Step 2: Database

> Do step 2 of @PLAN.md: add a docker-compose.yml with PostgreSQL on port 5433, the SQLAlchemy connection, and the two tables. Explain the foreign key and the index.

Start the database from the main folder with `docker compose up -d`.

- [ ] The API starts without errors and both tables exist
- [ ] I can explain: why `questions` has `document_id`, and what the index is for

## Step 3: Save and list documents

> Do step 3 of @PLAN.md: add the three document endpoints with Pydantic validation. Explain the difference between a SQLAlchemy model and a Pydantic schema.

- [ ] In `/docs` I can add, list and open a document
- [ ] A 3-character text gives 422, and an unknown id gives 404
- [ ] I can explain: what `Depends` does

## Step 4: Ask the AI

Create `backend/.env` with `GEMINI_API_KEY=your-key`.

> Do step 4 of @PLAN.md: add the ask endpoint using the Gemini API. Put the AI call in its own file. Tell the AI to answer only from the document, set a timeout, and return 502 if it fails. Check Google's current docs for the model name.

- [ ] A question about the text gets a correct answer
- [ ] A question the text does not answer gets "not in the document"
- [ ] With a wrong key I get a clear 502 error and nothing is saved
- [ ] `git status` does **not** list `.env`
- [ ] I can explain: the exact prompt sent to the AI, and why the key stays on the server

**You now have a working backend.** If time is short, stop here for tonight.

## Step 5: Next.js pages

From the main folder:

```bash
npx create-next-app@latest frontend --typescript --app
```

> Do step 5 of @PLAN.md: build the two pages. Load data in server components, use server actions for the forms, and show loading and error states. Explain which code runs on the server and which runs in the browser.

Run it with `npm run dev` inside `frontend/`.

- [ ] I can add a document and ask a question at http://localhost:3000
- [ ] The button shows "Thinking..." while waiting
- [ ] With the API stopped, I see a friendly error
- [ ] I can explain: `'use client'`, and why the page loads data on the server

## Step 6: Tests

> Do step 6 of @PLAN.md: add pytest tests with a fake AI, so they need no key. Cover a successful question, a failed AI call, invalid input and an unknown id.

- [ ] `python -m pytest` passes inside `backend/`
- [ ] I can explain: why the tests use a fake AI

## Step 7: README

> Do step 7 of @PLAN.md: write a README with what the app does, the stack, how to run it on Windows and Mac, and what is not done yet. Do not claim anything the code does not do.

- [ ] Add a screenshot
- [ ] Follow the README from the start once, to check it works

---

## After every step

Read the changed code, check it works, then save it:

```bash
git status
git add .
git commit -m "Add the health endpoint"
git push
```

Write a message that says what you did in that step.

## If something breaks

> I got this error: (paste all of it). Explain the cause in simple words first, then suggest the smallest fix.

## Interview practice

Be able to answer these without looking:

1. What happens, step by step, when a user asks a question?
2. Why two tables instead of one?
3. What happens if Gemini is slow or down?
4. How do you stop the AI from making up answers? Is it guaranteed?
5. What would you change for a 500-page document? (Search for the relevant parts first. That is RAG.)
6. What must be added before real users can use it? (Accounts and rate limiting, for example.)
