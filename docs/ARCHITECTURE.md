# Architecture

`ei-cn-core-paper` is organized as a progressive-disclosure skill: the agent loads `SKILL.md` first, then opens only the reference files needed for the current task.

## Skill Map

```text
SKILL.md
├─ references/workflow.md
│  └─ end-to-end paper contract, source index, SOTA map, writing matrix, audit flow
├─ references/paper-spine-workflow.md
│  └─ engineering problem -> mechanism -> evidence -> boundary
├─ references/cn-ei-style.md
│  └─ Chinese EI/core prose, abstract, introduction, methods, experiments, conclusion
├─ references/writing-patterns.md
│  └─ contribution paragraphs, safer wording, reviewer/advisor prose
├─ references/evidence-and-literature.md
│  └─ source priority, reference validation, SOTA support, exemplar learning
├─ references/figures-tables-formulas.md
│  └─ figure contracts, backend gate, export rules, formula and symbol QA
├─ references/revision-response.md
│  └─ reviewer/advisor response matrix and minimal-convergence reply strategy
├─ references/pre-submission-audit.md
│  └─ P0/P1/P2 submission audit, blind-review metadata, PDF checks
├─ references/codex-prompts.md
│  └─ prompts for delegating read-only audit, minimal revision, figure QA
├─ references/radar-communication-case-pack.md
│  └─ radar/communication/deep-learning paper review defaults
├─ references/artifact-templates.md
│  └─ reusable Markdown artifact schemas
└─ scripts/audit_sources.py
   └─ deterministic local PDF/DOCX file QA
```

## Pipeline

```text
User request
   ↓
Task classification
   ↓
Paper contract
   ↓
Source index
   ↓
Template and exemplar learning
   ↓
SOTA gap map
   ↓
Confirmed motivation
   ↓
Section blueprints + evidence bank + claim register + writing rationale matrix
   ↓
Writing / minimal revision / revision response
   ↓
Figure, table, formula, reference, DOCX/PDF checks
   ↓
P0/P1/P2 pre-submission audit
```

## Quality Gates

| Gate | Blocks Progress When |
|---|---|
| Contract gate | target journal, task goal, or data boundary is missing |
| Source gate | local PDFs, templates, sample papers, or DOCX metadata are not verified |
| Motivation gate | no controlling motivation has been confirmed |
| Evidence gate | claims cannot be traced to data, figures, experiments, or references |
| Figure backend gate | user asks to generate figures but has not chosen Python or R |
| P0 audit gate | submission blockers remain unresolved |

## Risk Levels

| Level | Meaning | Examples |
|---|---|---|
| P0 | Submission blocker or high rejection risk | double-blind metadata leak, data leakage, invalid PDF, fabricated citation, missing template-required section |
| P1 | Review-risk issue | weak SOTA support, unfair baseline, unreproducible formula, overextended conclusion |
| P2 | Format or prose quality | figure title, terminology, small reference-format issue, redundant sentence |

## Output Artifacts

The skill defaults to `paper_rewriting_output/` and prefers durable files over chat-only advice:

- `paper_contract.md`
- `reference_materials/source_index.md`
- `research_dossier.md`
- `exemplar_learning_dossier.md`
- `style_profile.md`
- `sota_gap_map.md`
- `motivation_options_after_research.md`
- `confirmed_motivation.md`
- `section_blueprints.md`
- `writing_rationale_matrix.md`
- `evidence_bank.md`
- `claim_register.md`
- `figure_asset_map.md`
- `revision_matrix.md`
- `pre_submission_audit.md`
- `final_submission_checklist.md`

## Script Boundary

`scripts/audit_sources.py` is local-only. It does not call the network, read credentials, install packages, or modify source files. It writes only the requested Markdown audit report.
