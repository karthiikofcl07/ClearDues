
# ClearDues Architecture

## Architecture decision
Start with a modular monolith: Next.js frontend, FastAPI API, PostgreSQL, Redis-backed background workers and private object storage. Avoid microservices until measured scale or team boundaries justify them.

## Main domains
Identity and tenancy; buyers; invoices; documents; extraction; evidence checks; acceptance; exceptions; communications; payments; reports; integrations; subscriptions; audit.

## Trust boundaries
- Browser is untrusted.
- API authenticates every request.
- Organisation membership and resource ownership are checked server-side.
- Buyer portal access is separate from organisation membership.
- Documents remain private and are served only through authorised, short-lived downloads.
- AI output is a suggestion requiring review for material financial fields.

## Asynchronous processing
Upload -> quarantine/scan -> extraction job -> field review -> evidence matching -> exception generation -> user review.

## Deployment
Docker Compose is for local development. Production should use managed PostgreSQL, private object storage, secret manager, TLS, backups, monitoring, separate worker deployment and staged releases.
