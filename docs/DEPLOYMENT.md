
# Deployment Notes

## Local
Use Docker Compose. Copy `.env.example` to `.env`, replace the secret for non-demo use, then `docker compose up --build`.

## Production checklist
- Managed PostgreSQL with private networking and backups.
- Private object storage, malware scanning and lifecycle rules.
- HTTPS ingress and secure cookies.
- Secret manager, separate production secrets.
- Background worker and queue monitoring.
- Database migrations in release pipeline.
- Structured logs, metrics, traces and alerting.
- Backup restore test and incident response runbook.
- Tenant isolation and penetration testing.
- Privacy notice, DPA, retention and deletion workflows.
- Disable demo seed and remove demo credentials.
