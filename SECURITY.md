# Security Policy

## Supported Versions

The latest version on the default branch is supported.

## Reporting Security Issues

Please open a private security advisory or contact the repository owner if you find:

- unexpected network access,
- credential or token handling,
- destructive filesystem behavior,
- unsafe package-install behavior,
- data exfiltration risk,
- misleading source-validation output.

## Security Design

The bundled `audit_sources.py` script is intentionally local-only:

- no network access,
- no credential access,
- no shell command execution,
- no package installation,
- no modification of audited source files.

The script writes only the requested Markdown report.
