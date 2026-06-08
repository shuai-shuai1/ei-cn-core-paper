# EI 中文核心工程论文 Skill

> 中文 EI / 中文核心工程论文写作、返修与投稿前审查助手。先收敛主线和证据，再写作、改稿和判定可投。
>
> An AI-agent skill for EI-indexed Chinese journals and Chinese core engineering papers. It thinks through the paper spine before it polishes sentences.

[![Version](https://img.shields.io/badge/version-v1.0.1-blue.svg)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python: 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](#source-audit-helper)
[![Skill Package](https://img.shields.io/badge/Skill-dist%2Fei--cn--core--paper.skill-success.svg)](dist/ei-cn-core-paper.skill)
[![Mode](https://img.shields.io/badge/Mode-Writer%20%2B%20Reviewer%20%2B%20Submission%20Audit-c41e3a.svg)](#why-this-is-not-just-a-polishing-skill)

## 中文文档

### 概览

很多工程论文的问题不是“句子不够顺”，而是：

- 目标期刊模板没有对齐；
- 引言没有收束到一个可辩护的窄问题；
- 方法模块像说明书，缺少职责边界；
- 实验结果、消融、图表和结论没有闭环；
- 参考文献、PDF、DOCX 元数据、双盲风险没有查清；
- 后期返修时大改结构、乱加 claim、改变数据口径。

`ei-cn-core-paper` 专门处理这些问题。它把论文当作一个可审查的工程产物，而不是一段需要润色的文字。

### Why This Is Not Just a Polishing Skill

```text
普通润色工具                     ei-cn-core-paper
------------------------------   --------------------------------
改句子                           先建立 paper_contract
让语言更顺                       先建 source_index 和 evidence_bank
默认相信稿件结论                 检查 claim 是否被图表/实验/引用支撑
看到审稿意见就逐条美化回复       建 revision_matrix，确保回复和正文一致
按经验说“可以投稿”               先做 P0/P1/P2 投稿前审查
容易把论文写成项目汇报           用 PaperSpine 收束为工程问题 -> 机制 -> 证据
```

核心原则是：**先判断，再写；先证据，再表达；先清除 P0，再谈可投稿。**

### Core Workflow

```text
0. Paper Contract
   目标期刊、模板、稿件版本、不可改事实、输出格式
   ↓
1. Source Index
   稿件、模板、官网、样文、参考文献、数据、代码、图表
   ↓
2. Venue & Exemplar Learning
   模板硬规则优先，同刊样文只学结构和证据呈现
   ↓
3. SOTA Gap Map
   已有工作 -> 用户证据 -> 真实 gap -> claim 强度 -> 风险
   ↓
4. Confirmed Motivation
   用户确认控制性主线后才进入整稿写作
   ↓
5. Section Blueprints + Writing Rationale Matrix
   每节功能、证据锚点、写作理由、最终检查方式
   ↓
6. Writing / Minimal Revision / Revision Response
   摘要、引言、方法、实验、结论、回复矩阵
   ↓
7. Figure / Table / Formula / Reference QA
   图表契约、公式符号、引用覆盖、PDF/DOCX 文件检查
   ↓
8. Pre-submission Audit
   P0/P1/P2 风险分级；P0 未清除不判“可投稿”
```

详细架构见 [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)。

### Quick Install

下载仓库后安装 `.skill` 包：

```powershell
git clone https://github.com/shuai-shuai1/ei-cn-core-paper.git
cd ei-cn-core-paper
tar -xf .\dist\ei-cn-core-paper.skill -C "$env:USERPROFILE\.codex\skills"
```

确认安装结果：

```text
C:\Users\<you>\.codex\skills\ei-cn-core-paper\SKILL.md
```

如果客户端只在启动时加载 skill，安装后重启 Codex 或开启新会话。

完整安装说明见 [docs/SETUP.md](docs/SETUP.md)。

### Quick Start

只读投稿前审查：

```text
Use ei-cn-core-paper to audit this manuscript before submission.
Check the target-journal template, references, figures, formulas, DOCX/PDF metadata,
and report P0/P1/P2 risks. Do not edit files.
```

中文 EI 风格最小修改：

```text
按中文 EI/核心期刊风格，最小修改摘要、引言和贡献段。
不要改变实验数据、指标数值、章节大结构和目标期刊模板要求。
```

返修回应：

```text
根据审稿意见生成 revision_matrix。
每条意见给出：稿件位置、修改动作、证据、回复草案和仍有风险。
```

图表公式 QA：

```text
检查论文图表、公式和变量符号是否支撑正文 claim。
重点看图题、表题、坐标轴、单位、变量斜体/正体、公式编号和图文一致性。
```

雷达/通信工程论文审查：

```text
使用 radar-communication case pack 审查这篇雷达信号分选论文。
重点检查训练/验证/测试隔离、聚类先验是否泄漏、baseline 是否公平、消融是否闭合。
```

### What It Checks

| Area | What gets checked |
|---|---|
| Paper spine | 工程背景、特殊问题、现有方法不足、本文机制、实验闭环、结论边界 |
| Journal fit | 目标期刊模板、官网规则、同刊样文模式、双盲要求 |
| Evidence | source index、evidence bank、SOTA gap map、claim register |
| Experiments | 数据划分、checkpoint、baseline 公平性、消融、复杂度、误差分析 |
| Writing | 摘要、引言、相关工作、贡献段、方法职责、结论边界 |
| Figures | 图的结论、panel 角色、导出格式、图题表题、图文一致 |
| Formulas | 符号定义、编号、变量斜体/正体、单位、公式可复现性 |
| References | PDF 真伪、引用覆盖、全文可得性、SOTA 支撑强度 |
| Submission | DOCX/PDF、元数据、批注、修订、隐藏文本、P0/P1/P2 风险 |

### Source Audit Helper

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

### Repository Layout

```text
ei-cn-core-paper/
├─ ei-cn-core-paper/
│  ├─ SKILL.md
│  ├─ references/
│  │  ├─ workflow.md
│  │  ├─ paper-spine-workflow.md
│  │  ├─ cn-ei-style.md
│  │  ├─ writing-patterns.md
│  │  ├─ evidence-and-literature.md
│  │  ├─ figures-tables-formulas.md
│  │  ├─ revision-response.md
│  │  ├─ pre-submission-audit.md
│  │  ├─ codex-prompts.md
│  │  ├─ radar-communication-case-pack.md
│  │  └─ artifact-templates.md
│  └─ scripts/
│     └─ audit_sources.py
├─ tests/
├─ docs/
├─ dist/
├─ README.md
├─ LICENSE
├─ CHANGELOG.md
└─ SECURITY.md
```

Only `ei-cn-core-paper/SKILL.md`, `ei-cn-core-paper/references/`, and `ei-cn-core-paper/scripts/` are part of the installable `.skill` package. Repository docs are not bundled into the skill.

### Development

Run tests:

```bash
python -m unittest discover -s tests -v
```

Validate the skill:

```bash
python path/to/quick_validate.py ei-cn-core-paper
```

Package the skill:

```bash
python path/to/package_skill.py ei-cn-core-paper dist
```

### Scope and Ethics

This skill should not fabricate data, citations, reviewer comments, advisor comments, experiments, p-values, figures, or PDFs. It helps authors make evidence-backed, submission-ready engineering manuscripts with explicit uncertainty and review-risk boundaries.

The author remains responsible for research integrity, journal compliance, authorship, data validity, and final submission decisions.

### License

MIT License. See [LICENSE](LICENSE).

---

## English

`ei-cn-core-paper` is an AI-agent skill for writing, revising, auditing, and preparing submission-ready EI-indexed Chinese journal and Chinese core engineering papers.

It is designed for engineering manuscripts where correctness matters more than surface polish: target-journal templates, source validation, PaperSpine-style motivation chains, experiment boundaries, figure/table/formula QA, reference validation, double-blind checks, and minimal-convergence revision.

Use it when you need to:

- plan a Chinese engineering paper from verified materials;
- revise a late-stage manuscript without changing data boundaries;
- respond to reviewer or advisor comments with traceability;
- audit Word/PDF metadata, references, figures, formulas, and submission readiness;
- keep claims narrower than the evidence.

The skill refuses to treat polishing as a substitute for fixing root-cause risks such as data leakage, unfair baselines, unsupported SOTA claims, invalid PDFs, or double-blind metadata leaks.
