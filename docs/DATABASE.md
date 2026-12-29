
# Database Design

The SQLAlchemy entities define the initial operational schema. All tenant-owned rows carry organisation_id. Add PostgreSQL Row-Level Security in production as defence in depth.

## Core relationships
Organisation -> memberships, buyers, invoices, documents, exceptions, payments, audit events.
Buyer -> invoices and payments.
Invoice -> documents, evidence checks, acceptance events, exceptions, communications and payment allocations.
Payment -> payment allocations -> invoices.

## Financial correctness
Use decimal values in business logic and NUMERIC in PostgreSQL. Allocate payments in a transaction with row locks in production. Record reversals as new events rather than deleting allocations. Recompute invoice balance from the ledger or maintain a reconciled cached balance.

## Status dimensions
Do not collapse financial, evidence and acceptance status into one field. Financial state is derived from due date and allocations; evidence state comes from reviewed checks; acceptance state comes from buyer events.
