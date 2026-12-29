# ClearDues
### Invoice Evidence Intelligence & Receivables Management Platform

<p align="center">
  <strong>Make every invoice accountable. Make every receivable visible.</strong>
</p>

<p align="center">
  An intelligent receivables operations platform designed to help MSMEs organise invoice evidence, monitor buyer acceptance, resolve payment exceptions and gain visibility into outstanding receivables.
</p>

---

## 1. Overview

**ClearDues** is a fintech SaaS platform designed to improve receivables operations for Micro, Small and Medium Enterprises (MSMEs).

Businesses frequently experience delayed payments because of incomplete invoice documentation, unclear buyer acknowledgement, unresolved queries and poor visibility into payment status.

ClearDues brings these activities into a unified workspace.

The platform helps businesses:

- Create and manage customer invoices.
- Organise supporting invoice documentation.
- Monitor buyer acknowledgement and acceptance.
- Identify missing or incomplete evidence.
- Track invoice-related exceptions.
- Record payment transactions and allocations.
- Monitor outstanding and overdue receivables.
- Generate operational insights and reports.

ClearDues focuses on **invoice evidence readiness, buyer acceptance visibility and structured exception resolution**.

It complements existing accounting and ERP systems rather than replacing them.

---

## 2. Problem Statement

MSMEs often manage their receivables through spreadsheets, email conversations, messaging applications and disconnected accounting tools.

This creates several operational challenges:

1. Supporting documents are scattered across different locations.
2. Businesses struggle to identify incomplete invoice submissions.
3. Buyer acknowledgement is difficult to track.
4. Invoice disputes and queries lack structured resolution workflows.
5. Finance teams have limited visibility into overdue receivables.
6. Payment records and invoice balances are difficult to reconcile.

### Our Approach

ClearDues centralises invoice evidence, buyer acceptance records, exceptions and payment information into a single operational workspace.

---

## 3. Key Features

| Module | Description |
|---|---|
| Dashboard | Overview of receivables, overdue amounts and operational metrics. |
| Invoices | Create, organise and monitor business invoices. |
| Buyers | Maintain buyer information and associated invoice records. |
| Evidence Engine | Track supporting documents and evidence completeness. |
| Exceptions | Identify, categorise and resolve invoice-related issues. |
| Communications | Maintain communication records associated with receivables. |
| Payments | Record payments and allocate them against invoices. |
| Reports | Analyse receivables, ageing and operational performance. |
| Admin Panel | Manage workspace-level operational information. |
| Settings | Configure workspace and application preferences. |
| Profile | View account information and manage account access. |

### 3.1 Dashboard Intelligence

The dashboard provides an overview of:

- Total receivables.
- Overdue amounts.
- Open invoices.
- Open exceptions.
- Receivables ageing.
- Evidence readiness.
- Recent invoice activity.

### 3.2 Invoice Management

The invoice module provides functionality for:

- Invoice creation.
- Buyer association.
- Invoice amount tracking.
- Due-date monitoring.
- Invoice status visibility.
- Supporting document organisation.

### 3.3 Evidence Management

Evidence management helps businesses organise documents associated with invoices.

Typical evidence categories include:

- Purchase Orders (PO).
- Delivery Proof.
- Goods Receipt Notes (GRN).
- Tax Invoices.
- Supporting Documents.

Evidence completeness is an operational indicator. It does not independently establish legal sufficiency or guarantee buyer acceptance.

### 3.4 Exception Management

The exception module provides a structured way to identify and monitor invoice-related issues.

Examples:

- Missing documentation.
- Invoice discrepancies.
- Buyer queries.
- Delivery confirmation issues.
- Payment allocation differences.

### 3.5 Payment Tracking

The payment module helps businesses:

- Record payment transactions.
- Associate payments with invoices.
- Monitor outstanding balances.
- Review payment allocations.
- Track receivables status.

---

## 4. System Architecture

ClearDues follows a frontend-backend architecture.

```mermaid
flowchart TB
    U["Business User"]
    UI["Next.js Frontend"]
    API["Next.js API Proxy"]
    BE["FastAPI Backend"]
    AUTH["Authentication Layer"]
    INV["Invoice Module"]
    EVD["Evidence Engine"]
    EXC["Exception Management"]
    PAY["Payment Management"]
    REP["Reporting Engine"]
    DB[("Application Database")]
    
    U --> UI
    UI --> API
    API --> BE
    BE --> AUTH
    BE --> INV
    BE --> EVD
    BE --> EXC
    BE --> PAY
    BE --> REP
    
    AUTH --> DB
    INV --> DB
    EVD --> DB
    EXC --> DB
    PAY --> DB
    REP --> DB
```

### Architecture Components

| Component | Technology | Responsibility |
|---|---|---|
| Frontend | Next.js | User interface and navigation. |
| UI Framework | React | Component-based interface. |
| Styling | Tailwind CSS | Responsive styling and design system. |
| Backend | FastAPI | REST API and business logic. |
| API Server | Uvicorn | ASGI application server. |
| Database | SQLite for local development, subject to configuration | Application data storage. |
| Data Validation | Pydantic | Request and response validation. |
| Charts | Recharts | Dashboard visualisations. |
| Icons | Lucide React | Interface icons. |

**Note:** Verify the actual installed dependencies and database configuration against the project files before treating this table as a definitive implementation inventory.

---

## 5. Technology Stack

### Frontend

- Next.js
- React
- TypeScript
- Tailwind CSS
- Recharts
- Lucide React

### Backend

- Python
- FastAPI
- Uvicorn
- SQLAlchemy, where configured
- Pydantic

### Development Tools

- Visual Studio Code
- Git
- GitHub
- Node.js
- npm
- Python Virtual Environment

---

## 6. Application Workflow

The following diagram illustrates the intended operational workflow.

```mermaid
flowchart TD
    A["Create or Import Invoice"]
    B["Associate Buyer"]
    C["Attach Supporting Evidence"]
    D["Check Evidence Completeness"]
    E{"Evidence Complete?"}
    F["Identify Missing Documents"]
    G["Update Invoice Evidence"]
    H["Submit Invoice to Buyer"]
    I["Record Buyer Response"]
    J{"Buyer Response"}
    K["Accepted"]
    L["Query or Dispute"]
    M["Create Exception"]
    N["Resolve Exception"]
    O["Record Payment"]
    P["Allocate Payment"]
    Q["Update Outstanding Balance"]
    R["Receivables Reporting"]

    A --> B --> C --> D --> E
    E -->|No| F --> G --> D
    E -->|Yes| H --> I --> J
    J -->|Accepted| K --> O
    J -->|Query or Dispute| L --> M --> N
    N --> I
    O --> P --> Q --> R
```

This represents the intended business process. Actual automated transitions depend on the implemented application workflows.

---

## 7. Project Structure

The expected high-level structure is:

```text
ClearDues/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── routes/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── core/
│   │
│   ├── requirements.txt
│   ├── .env.example
│   └── .venv/
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   ├── components/
│   │   ├── hooks/
│   │   ├── lib/
│   │   └── styles/
│   │
│   ├── public/
│   ├── package.json
│   ├── package-lock.json
│   └── .env.local.example
│
├── README.md
└── .gitignore
```

The exact folder structure may differ between releases. The `.venv` and `node_modules` directories are generated locally and should not be committed to GitHub.

---

# 8. Installation and Setup

## Prerequisites

Install the following:

| Software | Recommended Version |
|---|---|
| Python | 3.11 or 3.12 |
| Node.js | 20 LTS |
| npm | Included with Node.js |
| Git | Latest stable |
| VS Code | Latest stable |

Official resources:

- Python: https://www.python.org/downloads/
- Node.js: https://nodejs.org/
- Git: https://git-scm.com/downloads
- VS Code: https://code.visualstudio.com/

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project:

```bash
cd ClearDues
```

Open it in VS Code:

```bash
code .
```

Alternatively, open the project folder through File → Open Folder.

### Step 2: Verify the Environment

```bash
python --version
node --version
npm --version
```

### Step 3: Create the Backend Virtual Environment

From the project root:

```bash
python -m venv backend/.venv
```

Activate it on Windows:

```bat
backend\.venv\Scripts\activate
```

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

### Step 4: Install Backend Dependencies

```bash
python -m pip install -r backend/requirements.txt
```

### Step 5: Configure Backend Environment

If the project contains `backend/.env.example`, copy it:

```bat
copy backend\.env.example backend\.env
```

Configure the values according to the application's actual environment-variable requirements.

Never commit production secrets.

### Step 6: Start the Backend

From the project root:

```bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000 --app-dir backend
```

The backend should be available at:

```text
http://127.0.0.1:8000
```

API documentation, when enabled:

```text
http://127.0.0.1:8000/docs
```

### Step 7: Install Frontend Dependencies

Open a second VS Code terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

### Step 8: Configure Frontend Environment

If the project includes `.env.local.example`:

```bat
copy .env.local.example .env.local
```

Configure the frontend API settings according to the actual source code.

The frontend must not use the local development API address in production.

### Step 9: Start the Frontend

```bash
npm run dev
```

Open:

```text
http://localhost:3000
```

The application should now be accessible locally.

---

## 9. Development Architecture

### Frontend-to-Backend Communication

```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant Next as Next.js
    participant Proxy as API Proxy
    participant API as FastAPI
    participant DB as Database

    User->>Browser: Perform an action
    Browser->>Next: Send request
    Next->>Proxy: Forward API request
    Proxy->>API: HTTP request
    API->>DB: Execute database operation
    DB-->>API: Return result
    API-->>Proxy: API response
    Proxy-->>Next: Forward response
    Next-->>Browser: Update interface
    Browser-->>User: Display result
```

### Authentication Flow

```mermaid
flowchart TD
    A["User Opens Login Page"]
    B["Enter Email and Password"]
    C["Submit Credentials"]
    D["Backend Validates Credentials"]
    E{"Valid Credentials?"}
    F["Return Authentication Response"]
    G["Establish Authenticated Session"]
    H["Navigate to Dashboard"]
    I["Display Login Error"]

    A --> B --> C --> D --> E
    E -->|Yes| F --> G --> H
    E -->|No| I
```

The actual authentication mechanism, session persistence and token handling must be verified against the backend implementation.

---

# 10. Database and Demo Data

ClearDues may use seeded demonstration records for local development.

Demo data can include:

- Sample buyers.
- Sample invoices.
- Supporting evidence records.
- Invoice exceptions.
- Payment records.
- Dashboard metrics.

If a `seed_demo_dataset.py` script exists in the backend, inspect its implementation before running it.

Example:

```bash
python backend/seed_demo_dataset.py
```

Run it only if that is the actual script location and its database configuration is correct.

**Important:**

- Avoid repeatedly seeding the same database.
- Do not use synthetic demo records as real financial information.
- Do not run development seed scripts against a production database unless specifically designed and approved for that purpose.

---

# 11. Deployment Architecture

The recommended deployment arrangement separates the frontend, backend and database.

```mermaid
flowchart TB
    USER["Users"]
    CDN["Vercel CDN"]
    FRONT["Next.js Application"]
    RENDER["Render Web Service"]
    FAST["FastAPI Backend"]
    DB[("Managed PostgreSQL")]
    
    USER --> CDN
    CDN --> FRONT
    FRONT --> RENDER
    RENDER --> FAST
    FAST --> DB
```

### Recommended Hosting

| Service | Platform |
|---|---|
| Frontend | Vercel |
| Backend | Render |
| Production Database | Managed PostgreSQL |
| Source Control | GitHub |

### Frontend Deployment

1. Push the project to GitHub.
2. Import the repository into Vercel.
3. Set the frontend directory as the root directory.
4. Configure production environment variables.
5. Build and deploy the Next.js application.

### Backend Deployment

1. Connect the GitHub repository to Render.
2. Create a Python Web Service.
3. Set the backend directory as the root directory.
4. Install dependencies.
5. Start the FastAPI server.
6. Configure production environment variables.

Example start command:

```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

### Database Deployment

For production, use a persistent managed PostgreSQL database.

Before deployment:

- Configure the database connection.
- Apply database migrations.
- Configure backups.
- Verify database permissions.
- Configure connection pooling where necessary.

Do not assume that a local SQLite database will persist on an ephemeral cloud filesystem.

---

# 12. Security Considerations

Before using ClearDues with real business data, review the following:

- Secure password hashing.
- Authentication and session security.
- Role-based access control.
- Input validation.
- CORS configuration.
- Environment-variable protection.
- Database access controls.
- File upload validation.
- File storage permissions.
- Audit logging.
- Rate limiting.
- HTTPS enforcement.
- Database backups.

Never expose:

- Database credentials.
- Secret keys.
- Access tokens.
- Private API keys.
- Production environment files.

A successful local installation does not automatically mean the application is production-ready.

---

# 13. Responsive Design

ClearDues is designed to support desktop, tablet and mobile usage.

```mermaid
flowchart TD
    A["ClearDues Interface"]
    A --> B["Desktop"]
    A --> C["Tablet"]
    A --> D["Mobile"]

    B --> E["Fixed Sidebar"]
    B --> F["Full Dashboard"]

    C --> G["Adaptive Navigation"]
    C --> H["Responsive Cards"]

    D --> I["Collapsible Navigation"]
    D --> J["Stacked Dashboard"]
    D --> K["Touch-Friendly Controls"]
```

Responsive design considerations:

- Adaptive navigation.
- Flexible dashboard cards.
- Responsive charts.
- Mobile-friendly forms.
- Scrollable data tables.
- Touch-friendly controls.
- Consistent dark and light themes.

Actual device and browser compatibility should be verified through responsive testing.

---

# 14. Testing Strategy

Before releasing a version, test each application layer.

| Layer | Test |
|---|---|
| Frontend | Production build and route loading |
| Backend | Server startup and API health |
| Authentication | Login, logout and session handling |
| Database | Create, read, update and delete operations |
| Invoices | Invoice creation and editing |
| Buyers | Buyer creation and association |
| Evidence | Document attachment and completeness |
| Exceptions | Exception creation and resolution |
| Payments | Payment recording and allocation |
| Reports | Data accuracy and filtering |
| Navigation | Route changes and scroll position |
| Responsive UI | Desktop, tablet and mobile |
| Security | Authentication and access controls |

### Production Build

Frontend:

```bash
cd frontend
npm run build
```

Run the production frontend locally, if configured:

```bash
npm run start
```

Backend tests should be run using the test suite actually included in the repository.

---

# 15. Roadmap

Potential future improvements:

- OCR-based invoice data extraction.
- Automated document classification.
- AI-assisted evidence checking.
- Advanced receivables forecasting.
- Automated buyer communication.
- Accounting software integrations.
- ERP integrations.
- Advanced analytics.
- Multi-workspace support.
- Subscription and billing management.

These are roadmap possibilities, not claims that the features are already implemented.

---

# 16. Product Scope

ClearDues is designed as an invoice evidence and receivables operations platform.

It is not intended to:

- Replace accounting software.
- Function as a payment gateway.
- Operate as a debt collection agency.
- Guarantee buyer acceptance.
- Guarantee payment collection.
- Provide legal certification of invoice evidence.

Its primary objective is to improve operational visibility, documentation readiness and receivables coordination.

---

# 17. Contributing

Contributions and suggestions are welcome.

Suggested contribution process:

1. Fork the repository.
2. Create a feature branch.
3. Implement the required change.
4. Test the changes locally.
5. Commit your work.
6. Open a pull request.

Example:

```bash
git checkout -b feature/your-feature
git add .
git commit -m "Add your feature"
git push origin feature/your-feature
```

---

# 18. License

Choose and add an appropriate open-source or proprietary license before publishing the repository.

Until a license is included, do not assume that others have permission to redistribute or reuse the project.

---

<p align="center">
  <strong>ClearDues</strong>
  <br>
  Invoice Evidence Intelligence & Receivables Management
  <br><br>
  <em>Bringing clarity to business receivables.</em>
</p>
