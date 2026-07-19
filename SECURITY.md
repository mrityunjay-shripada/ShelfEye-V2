# Security Policy

## Reporting a Vulnerability

If you discover a security issue in this project, please open a **private** security advisory on GitHub or contact the maintainer directly.

Do **not** open a public issue for security vulnerabilities.

## Scope

This is a foundation / portfolio project. It is not a production service. Nevertheless, the architecture intentionally demonstrates:

- Multi-tenant isolation patterns (PostgreSQL RLS)
- JWT + RBAC
- Secrets management practices
- Least-privilege principles
- Input validation via Pydantic

Known limitations of the current foundation are documented in the README.
