---
name: ei-cn-core-paper
description: End-to-end workflow for EI-indexed Chinese journals and Chinese core engineering papers. Use when planning, writing, rewriting, polishing, auditing, formatting, preparing revision responses, checking Word/PDF metadata, validating references, or judging submission readiness for Chinese engineering manuscripts. Supports PaperSpine-style motivation and evidence chains, target-journal templates, same-journal exemplar learning, engineering prose, figure/table/formula QA, citation/PDF validation, double-blind review, and minimal-convergence revision.
---

# EI 中文核心工程论文

把这个 skill 当作“中文 EI/核心工程论文生产线”，不是普通润色器。核心目标是：先收敛投稿约束与论文主线，再建立证据链、样文风格、图表公式规范和审查闭环，最后才写正文、改稿或判定可投稿。

## 使用边界

适用任务：

- 从零搭建 EI 或中文核心工程论文。
- 对已有初稿、修改稿、返修稿进行逻辑审查、最小修改、整稿重构。
- 学习目标期刊模板、官网规则、同刊样文与审稿意见。
- 生成摘要、引言、相关工作、方法、实验、结论、修改说明和投稿材料。
- 检查参考文献、SOTA 支撑、PDF 真伪、DOCX/PDF 元数据和双盲风险。
- 审查论文图、表、公式、符号、Word/PDF 导出质量。
- 生成外部模型审查提示词或协作任务说明。

不适用任务：

- 无材料、无目标、无事实边界时直接整稿编写。
- 编造实验、数据、引用、审稿意见、导师意见或 PDF 来源。
- 用“润色”掩盖数据泄漏、baseline 不公平、公式不可复现等根因问题。
- 把论文改成项目汇报、PPT 解说、宣传稿或 AI 综述腔。

## 总原则

1. 先契约，后写作：目标期刊、论文类型、当前阶段、不可改事实、投稿约束和交付物未明确时，只做材料盘点、候选主线和风险提示。
2. 事实边界优先：用户的原始数据、训练/验证/测试划分、实验记录、图表、代码审计结论是事实边界；不得为增强叙事而改数据口径。
3. 约束优先级：用户明确要求 > 目标期刊模板 > 官网投稿规则 > 审稿意见/导师意见 > 用户材料 > 同刊样文 > 通用写作经验。
4. 主线驱动：所有章节、公式、图、表和实验都必须服务一个可辩护的控制性动机。
5. 最小收敛：已有稿件进入导师审阅、返修或提交前阶段时，不做不必要的大拆大改；优先局部补句、术语统一、证据补强、图表修复和风险降级。
6. 审稿人视角：每个 claim 都要能回答“证据在哪里、对比是否公平、是否外推、是否可复现、是否触碰测试集”。
7. P0 不清除不判可投：双盲泄露、模板硬要求缺失、PDF/DOCX 无效、引用造假、数据泄漏、核心实验缺失等阻断风险未解决时，不能给“可投稿”结论。
8. 输出可复用：重大任务默认生成报告文件、矩阵、清单或修改稿；只聊天给建议通常不够。

## 任务分流

| 用户任务 | 默认动作 | 必读参考 |
|---|---|---|
| 从零写论文 | 建 `paper_contract`、`source_index`、候选主线、章节蓝图，再写稿 | `references/workflow.md`, `references/artifact-templates.md` |
| 修改已有初稿 | 先做 PaperSpine 审查和证据矩阵，再按最小收敛改 | `references/paper-spine-workflow.md`, `references/writing-patterns.md` |
| 审稿意见或导师意见回应 | 建“意见-稿件位置-修改动作-证据-回复”矩阵 | `references/revision-response.md` |
| 中文核心/EI 风格精修 | 收束主线、压风险表达、统一摘要/结论/术语 | `references/cn-ei-style.md`, `references/writing-patterns.md` |
| 文献/SOTA/参考文献检查 | 验证全文、引用覆盖、近年方法、claim 强度 | `references/evidence-and-literature.md` |
| 图、表、公式、符号 | 先建图表契约，再做导出、版式和 QA | `references/figures-tables-formulas.md` |
| Word/PDF/元数据/双盲 | 做文件有效性、元数据、批注修订、匿名风险审查 | `references/pre-submission-audit.md` |
| 生成外部模型提示词 | 生成目标明确、约束清楚、禁止越界的协作提示词 | `references/codex-prompts.md` |
| 雷达/通信工程论文 | 使用工程困难-机制-实验闭环模板，避免泛化 claim | `references/radar-communication-case-pack.md` |

## 不可跳过的核心流程

1. 建立 `paper_contract.md`：目标期刊、模板/官网、稿件版本、当前阶段、不可改事实、目标贡献、输出格式、开放决策。
2. 建立 `reference_materials/source_index.md`：列出稿件、模板、官网规则、样文、文献、数据、代码、图表、审稿意见、导师意见；先验证来源再使用。
3. 做期刊与样文学习：模板硬规则优先；样文只学习结构、证据呈现和语言节奏，不复制其数据、结论或模板冲突项。
4. 建立 `sota_gap_map.md`：拆分候选贡献，明确已有工作、用户证据、真实 gap、claim 强度和风险。
5. 给出 2-4 个候选控制性动机；用户确认前，不进入整稿写作。
6. 写 `section_blueprints.md`、`evidence_bank.md`、`claim_register.md` 和 `writing_rationale_matrix.md`。
7. 再进行正文写作、局部改写、图表整合、引用补强、格式化。
8. 最后运行 P0/P1/P2 投稿前审查；P0 未解决时只允许输出“仍有阻断风险”。

## 标准产物

默认输出到 `paper_rewriting_output/`，除非用户指定目录：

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

只读审查任务至少生成：`source_index.md`、`source_map.md`、`style_profile.md`、`sota_gap_map.md` 和综合审查报告。

## 图件后端闸门

当用户要求实际生成、重画、导出论文图，且没有明确选择 Python 或 R 时，先问：`Python 还是 R？` 然后等待。选定后，所有绘图、预览、导出和视觉 QA 使用同一后端；不能用另一语言替代预览或导出。

精确学术图禁止依赖图像生成模型做最终稿。AI 图可用于概念草图，但期刊提交图必须可追溯到源数据、脚本或可编辑矢量源。

## 来源检查脚本

需要快速检查参考文献 PDF 和 DOCX 元数据时，可运行：

```bash
python scripts/audit_sources.py --root <reference-or-project-dir> --manuscript <paper.docx> --out <report.md>
```

该脚本只做确定性检查：PDF 文件头尾、文件大小、HTML 伪 PDF、DOCX core properties、批注/修订痕迹线索。它不能替代人工判断论文内容是否匹配引用。

## 审查输出格式

综合审查报告必须包含：

1. 总结论：可提交 / 小修后提交 / 大修后再提交 / 阻断。
2. P0 阻断风险。
3. P1 审稿风险。
4. P2 格式表达问题。
5. 最小修改路线。
6. 已核查来源清单。
7. 未验证或无法确认事项。

每条问题写清：证据、根因、影响、最小修复、验证方式。不要只写“建议优化”。

## 完成标准

交付时必须说明：生成或修改了哪些文件、依据是什么、运行了哪些检查、哪些风险已清除、哪些风险仍未解决、下一步需要用户确认什么。没有验证过的结果不得写成已完成。
