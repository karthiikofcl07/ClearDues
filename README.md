# ClearDues — Integrated Full-Stack Release

This release keeps the original ClearDues landing page and login page, and replaces the iframe-only Stitch prototypes with responsive, API-connected workspace pages.

## Included
- Next.js 14 / React / TypeScript frontend
- FastAPI backend with SQLite local development database
- Same-origin Next.js `/api/*` proxy to FastAPI `/api/v1/*`
- JWT login and organisation-scoped API requests
- Dashboard metrics and invoice listing
- Buyer listing and create-buyer workflow
- Invoice listing and create-invoice workflow
- Evidence document upload and evidence-presence checks
- Exception listing and backend resolve endpoint
- Payments and communications read endpoints
- Responsive mobile sidebar, animated KPI counters, page entrance transitions, hover states and reduced-motion support
- Synthetic demo owner and starter business data created on first backend startup when `SEED_DEMO=true`

## Requirements
- Windows 10/11
- Python 3.11 or 3.12
- Node.js 20 LTS
- VS Code (recommended)
- Docker is not required

## Windows installation (recommended clean setup)

1. Extract the ZIP to a stable folder, for example `E:\ClearDues`. Do not run it from inside the ZIP.
2. Install Python 3.11 or 3.12 and Node.js 20 LTS. Ensure both are added to PATH, then restart VS Code.
3. Open the extracted `ClearDues_Complete_Integrated` folder in VS Code.
4. Open a **Command Prompt** terminal at the folder containing `backend`, `frontend`, and this README.
5. Run the installer: `setup_windows.bat`

The installer creates a fresh backend virtual environment, installs the pinned Python requirements, creates local environment files if missing, and installs frontend dependencies. The first install may take several minutes depending on internet speed. Keep the terminal open until it reports success. It does not require Docker.

If installation fails, keep the terminal open and share the final error output. Do not repeatedly delete npm or pip caches; that usually makes subsequent installs slower.

## Run ClearDues

After setup, open two VS Code terminals or use the included batch files:

- Run `start_backend_windows.bat` (backend at `http://127.0.0.1:8000`).
- Run `start_frontend_windows.bat` (frontend usually at `http://localhost:3000`; use the exact URL printed by Next.js).

Useful pages: `/` landing page, `/login`, `/dashboard`, backend health `http://127.0.0.1:8000/health`, and API docs `http://127.0.0.1:8000/docs`.

## Local demo login
The backend creates this demo account on first startup when `SEED_DEMO=true`:

- Email: `owner@cleardues.local`
- Password: `ClearDuesDemo!2026`

Login accepts the `.local` demo domain. The password is still checked against the stored password hash. Change the demo password and `SECRET_KEY` before any deployment or use with real business data.

## Demo dataset
On first startup the backend seeds a small starter organisation with buyers, invoices and an open exception. To add the larger synthetic dataset, run this from the project root after the backend has started once:

```bat
set PYTHONPATH=backend
backend\.venv\Scripts\python.exe backend\seed_demo_dataset.py
```

The seed script is repeatable and skips invoice numbers already present. It creates synthetic sample records, not real customer information.

## Database and file storage
- SQLite database: `cleardues.db` in the project root when the backend is launched from the project root.
- Uploaded documents: `backend/uploads` or the configured `UPLOAD_DIR` location depending on your `.env` value. Back up both database and upload directory.
- To retain an existing database, stop the backend and copy your previous `cleardues.db` into the new project root before starting the backend.
- Never move a project after creating its `.venv`; if moved, delete `backend\.venv` and recreate it at the new path.

## Important functional scope
- The frontend workspace pages use live API data when authenticated; they do not silently substitute hardcoded financial values.
- Evidence checks currently check whether configured document types are attached. They do not read document contents, establish authenticity, or determine legal sufficiency.
- The upload card currently submits the selected file as a purchase order. Delivery proof can be added by extending the document-type selector.
- Payment creation/allocation APIs exist in the backend; this UI release currently exposes payment records read-only.
- Communications are recorded manually; no email or WhatsApp delivery integration is included.
- This is a development release, not production-hardened financial software. Before production, add malware scanning, secure object storage, rate limiting, stronger audit controls, backups, secret management, HTTPS, and security review.

## Troubleshooting
- If `pip` reports a launcher path error, use `python -m pip` and recreate `backend\.venv` if the folder was moved.
- If `next` is not recognized, run `npm install` inside `frontend`.
- If the frontend reports backend unreachable, ensure Terminal 1 is still running and `frontend\.env.local` contains `CLEARDUES_BACKEND_URL=http://127.0.0.1:8000`.
- If login returns 401, confirm the demo seed is enabled and the demo account exists. If login returns 422 for `.local`, ensure the backend has been updated with `LoginIn.email: str` in `backend/app/schemas/core.py`.


## Expanded workspace release

- Evidence engine now shows per-invoice document presence, missing document types, readiness percentage and evidence-check history.
- Exceptions supports creating cases and resolving open cases.
- Communications supports logging inbound/outbound email, phone, WhatsApp or manual notes. These are records only; no messages are sent automatically.
- Payments supports recording receipts. Payment allocation remains available through the API and should be reviewed before financial use.
- Admin panel provides organisation-scoped operational metrics for owner/admin memberships; it is not a global platform super-admin console.
- Dashboard and reports include animated metrics and charts. Demo data is synthetic and labelled as such.

Run the expanded dataset after the backend has created the demo owner:

```bat
cd /d D:\ClearDues_New\ClearDues_Release\backend
.venv\Scripts\python.exe -m seed_demo_dataset
```


## ClearDues workspace enhancement pack

This release keeps the original marketing landing page (`frontend/src/app/page.tsx`), login page (`frontend/src/app/login/page.tsx`) and existing application header/topbar intact. The operational workspace pages have been enhanced using the uploaded Stitch design system and screen references.

### Enhanced operational areas
- **Evidence engine:** per-invoice document slots for purchase order and delivery proof, upload flow, evidence readiness percentage, missing-document indicators and manual evidence-check action.
- **Exceptions:** priority/status metrics, searchable case queue, create exception and resolve actions.
- **Communications:** searchable activity timeline and manual inbound/outbound communication logging. This records communications; it does not send email, SMS or WhatsApp messages.
- **Payments:** payment register, receipt creation and payment-to-invoice allocation with backend validation.
- **Dashboard/reports:** animated counters, receivables ageing, evidence status visualisation and invoice balance charts.
- **Admin panel:** organisation-scoped metrics available to owner/admin memberships. This is not a global SaaS super-admin console or user provisioning system.
- **Mobile:** responsive metric grids, cards, evidence upload slots, tables with horizontal overflow and existing mobile sidebar.

### Populate demo insights
Start the backend once so the demo owner and organisation are created. Then open a separate terminal:

```bat
cd /d D:\ClearDues_Release\backend
.venv\Scripts\python.exe -m seed_demo_dataset
```

The script is repeatable and adds synthetic invoices, buyer records, payment receipts, communication logs and exception cases without duplicating invoice numbers or receipt references. Synthetic demo records are not real customer transactions.

### Demo account
- Email: `owner@cleardues.local`
- Password: `ClearDuesDemo!2026`

### Important product boundaries
- Evidence readiness checks currently check the presence of configured document types; they do not inspect file contents, establish authenticity or determine legal sufficiency.
- Communication records are manual logs, not outbound integrations.
- Payment allocations update invoice paid balances and should be verified against actual remittance records before operational financial use.
- The admin page is scoped to the selected organisation and current owner/admin role.
