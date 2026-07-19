# Security Policy

## Supported Versions

The `master` branch is the active development line for this portfolio/reference implementation.

## Secret Handling

Never commit real secrets, tokens, private keys, passwords, cloud credentials, or real customer data.

Ignored local files include:

- `.env`
- `.env.*`
- `venv/`
- `.venv/`
- `*.pem`
- `*.key`

Only placeholder values are allowed in committed examples such as `.env.example`, Docker Compose, and Kubernetes sample manifests.

## Local Credential Rotation

If a real secret is accidentally committed:

1. Revoke or rotate the secret immediately.
2. Remove it from the working tree.
3. Rewrite Git history before pushing, or follow the hosting provider's secret-removal procedure if already pushed.
4. Add a regression check to prevent recurrence.

## Reporting

For a public repository, report security issues privately to the repository owner rather than opening a public issue with exploit details.
