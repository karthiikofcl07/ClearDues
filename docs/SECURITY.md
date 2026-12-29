
# Security Requirements

## Included foundations
JWT authentication, password hashing, organisation membership checks, tenant-scoped API queries, upload type/size checks, private local file paths and audit events for selected actions.

## Required before production
- Replace demo secret and credentials.
- Use secure cookie sessions or a hardened OIDC flow; implement CSRF protection where applicable.
- Add MFA for privileged users.
- Add PostgreSQL RLS and cross-tenant tests.
- Add malware scanning and quarantine for uploads.
- Move files to private object storage with short-lived signed URLs.
- Add encryption/key management, secrets manager and TLS.
- Add rate limiting, WAF and dependency scanning.
- Add immutable/append-only audit storage and retention policy.
- Add tested backups, disaster recovery and incident response.
- Complete privacy, DPDP, contractual and security review.
- Conduct independent penetration testing.
