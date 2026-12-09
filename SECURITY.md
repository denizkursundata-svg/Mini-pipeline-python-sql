# Security and secret handling

## Never commit

- Real API keys, passwords, access tokens, private keys or certificates.
- `.env` files, local credential stores, database dumps or personal exports.
- Browser profiles, cookies, session files or private configuration.

Use environment variables or a local `.env` file. Commit only placeholder examples such as `env.example`.

## Local push protection

Install Gitleaks and the local pre-push hook once in this clone:

```powershell
.scriptsinstall-security-hook.ps1
```

The hook scans the commits being pushed. If Gitleaks is missing or reports a possible secret, the push is blocked. Do not bypass it with `git push --no-verify`.

## GitHub protection

The workflow `.github/workflows/secret-scan.yml` runs on every push and pull request. It scans the complete Git history. A failed scan must be investigated before merging or continuing.

## If a secret is detected

1. Stop pushing.
2. Revoke or rotate the exposed credential immediately. Deleting the line is not enough.
3. Check provider activity and access logs where available.
4. Remove the secret from Git history if required; coordinate this carefully because rewriting history changes commit IDs.
5. Re-run the scan and verify the replacement credential is stored outside Git.

## Important limitation

A scanner cannot guarantee detection of every secret or personal datum. Review files manually, protect local databases and exports, and never rely on `.gitignore` alone. GitHub Actions reports after the push; the local pre-push hook is the preventive layer.
