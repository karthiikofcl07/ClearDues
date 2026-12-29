# ClearDues — Stitch UI integration

This release combines the existing ClearDues full-stack project with the supplied Google Stitch screens.

## Preserved exactly
- Landing page: `frontend/src/app/page.tsx` (unchanged)
- Login page: `frontend/src/app/login/page.tsx` (unchanged)
- Existing FastAPI backend, database models, API routes, seed script, and proxy (unchanged)

## Stitch screens applied
The Stitch HTML screens are used for these workspace routes:
- `/dashboard`
- `/invoices`
- `/buyers`
- `/evidence`
- `/exceptions`

The original Stitch HTML and preview images are preserved under `frontend/public/stitch-ui/`. A small Next.js wrapper displays each screen at full viewport. Stitch navigation links work between the mirrored static screen paths.

## Important integration note
The supplied Stitch export is static HTML with sample UI data and client-side visual interactions. These five screens are currently visual prototypes; their displayed sample values and controls are not wired to live FastAPI data/actions yet. The existing backend and original API-enabled pages for communications, payments, reports and settings remain in the project. Landing and login are not replaced.

## Windows setup (no Docker)
Open this folder in VS Code. In a CMD terminal at the project root:

```bat
python -m venv backend\.venv
backend\.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install --no-cache-dir -r backend\requirements.txt
```

Start backend in terminal 1:

```bat
backend\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --app-dir backend
```

Install and start frontend in terminal 2:

```bat
cd frontend
npm install
npm run dev
```

Open http://localhost:3000. API docs: http://127.0.0.1:8000/docs.

Do not copy a virtual environment from another folder or drive. Recreate it in this extracted folder. Preserve your existing `cleardues.db` by copying it into the project root only if you intend to reuse that database.
