# 产物模板

## paper_contract.md

```markdown
# Paper Contract

| Field | Value |
|---|---|
| Target journal | |
| Journal type | EI indexed / Chinese core / CSCD / other |
| Workflow | build_from_materials / rewrite_existing / revision_response / audit_only |
| Manuscript version | |
| Template / official rules | |
| Review comments / advisor comments | |
| Data boundary | |
| Non-negotiable facts | |
| Target contribution | |
| Forbidden claims | |
| Output format | |
| Open decisions | |
```

## source_index.md

```markdown
# Source Index

| Source ID | Type | Title/Name | Path/URL | Validation | Used For | Risk |
|---|---|---|---|---|---|---|
```

`Validation` 必须写清：有效 PDF、DOCX 元数据已查、官网当前页已核对、样文仅供风格学习、仅有摘要、待人工下载等。

## style_profile.md

```markdown
# Style Profile

| Dimension | Target Venue Rule | Same-journal Pattern | Applied Rule | Risk |
|---|---|---|---|---|
| Title | | | | |
| Abstract | | | | |
| Introduction | | | | |
| Related work | | | | |
| Method | | | | |
| Experiments | | | | |
| Conclusion | | | | |
| References | | | | |
| Figures/Tables | | | | |
```

## sota_gap_map.md

```markdown
# SOTA Gap Map

| Candidate Contribution | What SOTA Already Does | User Evidence | Real Gap | Claim Strength | Risk | Needed Support |
|---|---|---|---|---|---|---|
```

## paper_spine_matrix.md

```markdown
# Paper Spine Matrix

| Spine Node | Current Text / Planned Text | Evidence Anchor | Risk | Minimal Fix |
|---|---|---|---|---|
| Engineering background | | | | |
| Specific problem | | | | |
| Why existing methods struggle | | | | |
| Proposed mechanism | | | | |
| Why this mechanism fits the problem | | | | |
| Experimental proof | | | | |
| Boundary / limitation | | | | |
```

## writing_rationale_matrix.md

```markdown
# Writing Rationale Matrix

| Row ID | Manuscript Unit | Current/Planned Function | Motivation Link | Reference/SOTA Pattern Learned | Target Venue Norm | User Evidence or Citation Anchor | Planned Change | Final Text Check |
|---|---|---|---|---|---|---|---|---|
```

第一行必须解释整篇论文框架为什么这样组织；后续行按文章顺序拆到最小有意义的论证单元。

## claim_register.md

```markdown
# Claim Register

| Claim ID | Claim Text | Evidence Anchor | Citation Anchor | Strength | Risk | Allowed Wording | Forbidden Wording |
|---|---|---|---|---|---|---|---|
```

## evidence_bank.md

```markdown
# Evidence Bank

| Evidence ID | Type | Source | Supports Claim | Metric / Result | Limitation | Citation / File Anchor |
|---|---|---|---|---|---|---|
```

## figure_asset_map.md

```markdown
# Figure Asset Map

| Figure | Core Conclusion | Evidence Role | Source Data | Script/Tool | Export Files | In-text Anchor | Review Risk | QA Result |
|---|---|---|---|---|---|---|---|---|
```

## revision_matrix.md

```markdown
# Revision Matrix

| Comment ID | Reviewer/Advisor Concern | Manuscript Location | Change Made / Planned | Evidence | Response Draft | Risk |
|---|---|---|---|---|---|---|
```

## pre_submission_audit.md

```markdown
# Pre-submission Audit

## Verdict

可投稿 / 小修后投稿 / 大修后再投 / 阻断

## P0

| Issue | Evidence | Root Cause | Impact | Minimal Fix | Verification |
|---|---|---|---|---|---|

## P1

| Issue | Evidence | Root Cause | Impact | Minimal Fix | Verification |
|---|---|---|---|---|---|

## P2

| Issue | Evidence | Minimal Fix |
|---|---|---|
```

## final_submission_checklist.md

```markdown
# Final Submission Checklist

- [ ] DOCX 可打开，正文、图表、公式无明显错位
- [ ] PDF 可打开，页数、图表、双栏、字体正常
- [ ] 图件为期刊要求格式，TIFF/SVG/PDF 源文件齐备
- [ ] 正文引用与参考文献一一对应
- [ ] 元数据、批注、修订、隐藏文本已检查
- [ ] 审稿意见逐条闭环
- [ ] 修改说明与稿件实际修改一致
- [ ] 结论没有超过实验支持范围
```
