# EI 中文核心工程论文 Skill

`ei-cn-core-paper` is an AI-agent skill for writing, revising, auditing, and preparing submission-ready EI-indexed Chinese journal and Chinese core engineering papers.

It is designed for engineering manuscripts where correctness matters more than surface polish: target-journal templates, source validation, PaperSpine-style motivation chains, experiment boundaries, figure/table/formula QA, reference validation, double-blind checks, and minimal-convergence revision.

## What It Does

- Builds a paper contract before writing.
- Creates source indexes and evidence maps before claims.
- Learns target-journal templates and same-journal examples without copying their claims.
- Uses a PaperSpine chain: engineering background -> specific problem -> method gap -> mechanism -> module responsibility -> experimental proof -> boundary.
- Keeps late-stage revisions minimal unless a P0 blocker requires deeper changes.
- Audits Word/PDF metadata, PDF validity, references, figures, formulas, and submission risks.
- Supports radar, communication, signal processing, and deep-learning engineering papers through an optional case pack.

## Repository Layout

```text
ei-cn-core-paper/
├─ ei-cn-core-paper/
│  ├─ SKILL.md
│  ├─ references/
│  └─ scripts/
├─ tests/
├─ dist/
├─ README.md
├─ LICENSE
├─ CHANGELOG.md
└─ SECURITY.md
```

Only `ei-cn-core-paper/SKILL.md`, `ei-cn-core-paper/references/`, and `ei-cn-core-paper/scripts/` are part of the installable skill package.

## Install

Download `dist/ei-cn-core-paper.skill`, then extract it into your skills directory.

PowerShell:

```powershell
tar -xf .\ei-cn-core-paper.skill -C "$env:USERPROFILE\.codex\skills"
```

Expected result:

```text
C:\Users\<you>\.codex\skills\ei-cn-core-paper\SKILL.md
```

Restart Codex or start a new session if your client only loads skills at startup.

## Example Requests

```text
Use ei-cn-core-paper to audit this manuscript before submission.
```

```text
按中文 EI 核心期刊风格，最小修改我的摘要、引言和贡献段，不要改实验数据。
```

```text
检查我的 DOCX/PDF、参考文献、图表公式和双盲风险，按 P0/P1/P2 输出投稿前审查报告。
```

```text
根据审稿意见生成 revision_matrix，并给出最小收敛修改路线。
```

## Source Audit Helper

The bundled script performs deterministic file QA:

```bash
python ei-cn-core-paper/scripts/audit_sources.py --root <project-or-reference-dir> --manuscript <paper.docx> --out source_audit_report.md
```

It checks:

- PDF header and EOF marker.
- HTML pages masquerading as PDFs.
- Suspicious tiny PDFs.
- DOCX core properties.
- DOCX comments, revisions, custom properties, and hidden text hints.

It does not verify whether a paper's content supports a citation.

## Development

Run tests:

```bash
python -m unittest discover -s tests
```

Validate the skill with the skill-creator validator:

```bash
python path/to/quick_validate.py ei-cn-core-paper
```

Package the skill:

```bash
python path/to/package_skill.py ei-cn-core-paper dist
```

## Scope and Ethics

This skill should not fabricate data, citations, reviewer comments, advisor comments, experiments, p-values, figures, or PDFs. It is intended to help authors make evidence-backed, submission-ready engineering manuscripts with explicit uncertainty and review-risk boundaries.

## License

MIT License.
