# Security & Secrets — SkillAssignment (Module 1)

This document summarizes immediate remediation steps and best practices for handling secrets.

1) If you have shared any secret values (API keys, DB passwords, OAuth client secrets) in chat, code, or any public place — assume they're compromised and rotate them immediately.

Immediate rotation checklist
- MongoDB Atlas: Database Access → Edit user → change password OR create a new user with restricted roles. Update your `.env` with the new URI.
- Razorpay: Developer → API Keys → Delete/regenerate test and live keys. Update `.env` on backend only.
- Google / Gemini: Google Cloud Console → APIs & Services → Credentials → Delete compromised key → Create new key; restrict by IP/HTTP referrer where possible.
- OAuth Providers (Google/GitHub/LinkedIn): Regenerate client secrets in each provider's developer console.
- JWT secret: Replace `JWT_SECRET_KEY` with a new cryptographically strong secret (32+ bytes). Invalidate existing refresh tokens if applicable.

Remove secrets from the repository
- Ensure `.env` is listed in `.gitignore` (it is).
- If secrets were committed, remove them from history using BFG repo-cleaner or `git filter-repo`. After history rewrite, all collaborators must re-clone.

Safe storage and deployment
- Local dev: keep secrets in `.env` (never commit). Consider using OS-level secret store.
- CI/CD: store secrets in repository or organization-level secrets (e.g., GitHub Secrets) and reference them in workflows.
- Production: use a cloud secret manager (AWS Secrets Manager, Google Secret Manager, Azure Key Vault) or Kubernetes secrets.

Prevent accidental commits
- A helper script is included at `backend/scripts/install_precommit.ps1` that installs a git pre-commit hook to block committing `.env`.

Frontend guidance
- Never embed secret keys in frontend code. Frontend may contain non-sensitive public IDs (e.g., OAuth client ID) only if required.
- Proxy any operation that requires a secret through the backend (create Razorpay orders on server, call AI models from server-side endpoints, etc.).

If you want, I can:
- Add automated steps to purge secrets from git history (example BFG commands).
- Add GitHub Actions workflow examples that read secrets from repository secrets rather than from files.
- Generate a new, strong JWT secret and helper to rotate tokens (requires you to accept and update the secret values).
