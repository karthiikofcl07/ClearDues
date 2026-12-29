
# API Contract

Base URL: `/api/v1`. Authenticated tenant routes require `Authorization: Bearer <token>` and `X-Organisation-ID: <uuid>`.

Main route groups:
- Auth: register, login, me.
- Buyers: list and create.
- Invoices: list, create, detail, CSV import, acceptance.
- Documents: upload and attach.
- Evidence: run presence checks.
- Exceptions: list, create and resolve.
- Payments: record and allocate.
- Dashboard: receivable KPIs.
- Reports: receivables export.
- Audit: recent organisation audit events.

FastAPI OpenAPI documentation is exposed at `/docs`.

Production requirements: pagination, consistent error envelopes, request IDs, idempotency keys for payment/import endpoints, rate limits, schema validation and backward-compatible versioning.
