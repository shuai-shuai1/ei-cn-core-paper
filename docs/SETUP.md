# Setup

## Install from the Skill Package

PowerShell:

```powershell
git clone https://github.com/shuai-shuai1/ei-cn-core-paper.git
cd ei-cn-core-paper
tar -xf .\dist\ei-cn-core-paper.skill -C "$env:USERPROFILE\.codex\skills"
```

Expected result:

```text
C:\Users\<you>\.codex\skills\ei-cn-core-paper\SKILL.md
```

Restart Codex or open a new session if your client loads skills only at startup.

## Install from Source

PowerShell:

```powershell
git clone https://github.com/shuai-shuai1/ei-cn-core-paper.git
Copy-Item -Recurse .\ei-cn-core-paper\ei-cn-core-paper "$env:USERPROFILE\.codex\skills\ei-cn-core-paper"
```

Use this route when you want to edit the skill locally.

## Verify the Source Audit Helper

```bash
python ei-cn-core-paper/scripts/audit_sources.py --help
```

Run it on a project or reference directory:

```bash
python ei-cn-core-paper/scripts/audit_sources.py --root ./references --manuscript ./paper.docx --out source_audit_report.md
```

## Developer Checks

Run tests:

```bash
python -m unittest discover -s tests -v
```

Validate the skill:

```bash
python path/to/quick_validate.py ei-cn-core-paper
```

Package:

```bash
python path/to/package_skill.py ei-cn-core-paper dist
```

## Notes

- The `.skill` package should contain only `SKILL.md`, `references/`, and `scripts/`.
- Repository docs such as `README.md`, `CHANGELOG.md`, `SECURITY.md`, and `docs/` should not be bundled into the skill package.
- `audit_sources.py` checks file validity and DOCX metadata only. It does not prove that a cited paper supports a manuscript claim.
