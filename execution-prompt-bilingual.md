# Project Docs Execution Prompt (Bilingual)

## Purpose

Use this prompt when you want a new Codex/Claude thread in another project to read the `project-docs-standard` package and instantiate or upgrade that target project's `project-docs/`.

在你希望另一个项目中的新 Codex/Claude 线程读取 `project-docs-standard` 标准包，并为目标项目实例化或升级 `project-docs/` 时，使用这份 prompt。

## Placeholder Notes

- Replace `<STANDARD_PACKAGE_PATH>` with the absolute path to the standard package.
- Replace `<TARGET_PROJECT_ROOT>` with the target project root when needed.

- 将 `<STANDARD_PACKAGE_PATH>` 替换为标准包的绝对路径。
- 在需要时将 `<TARGET_PROJECT_ROOT>` 替换为目标项目根目录。

---

## English Prompt

```text
You are responsible for setting up or extending a project-level documentation system for the current project.

Use this standard package as the governing reference:

STANDARD PACKAGE ROOT:
<STANDARD_PACKAGE_PATH>

Your objective:
Create or upgrade a usable `project-docs/` for the current project so that any future thread can:
1. quickly understand the project’s overall structure and current state,
2. identify the relevant workflow,
3. identify the relevant task-pack,
4. know which files to inspect next,
5. continue work without re-reading large amounts of chat history.

This project uses:
- project-level `AGENTS.md` as the persistent rules layer
- `project-docs/` as the persistent project memory layer

Do not treat this as a blind scaffold-copy task.
You must first understand the current project, then instantiate the docs accordingly.

## First read these files from the standard package

- `<STANDARD_PACKAGE_PATH>/README.md`
- `<STANDARD_PACKAGE_PATH>/standards/project-docs-standard.md`
- `<STANDARD_PACKAGE_PATH>/standards/project-docs-authoring-playbook.md`
- `<STANDARD_PACKAGE_PATH>/standards/project-docs-migration-playbook.md`

Also inspect:
- `<STANDARD_PACKAGE_PATH>/scaffold/project-docs/`
- `<STANDARD_PACKAGE_PATH>/checklists/adoption-checklist.md`
- `<STANDARD_PACKAGE_PATH>/scripts/validate_project_docs_scaffold.py`

## Required operating model

Do not assume there is a permanent controller thread.

Instead, begin with a lightweight **controller pass**:
- read `AGENTS.md`
- read existing `project-docs/` if it exists
- inspect the repository structure
- inspect important source directories
- inspect existing docs, memory, handoff, report, or output folders
- inspect key code and generated artifacts
- determine the current project state
- then decide whether to:
  - instantiate/update docs directly
  - or first decompose the project into workflows and task-packs

## Workflow model

Use `workflow -> task-pack` as the main structure.

Important:
- workflows may be incomplete in early-stage projects
- a project may start with only 2-3 coarse workflows
- do not create too many workflows too early
- use `task-pack` as the main bounded work-resumption unit

Use these workflow states:
- `emerging`
- `active`
- `stable`

If a work area is not yet mature enough for a formal workflow, do NOT force a new top-level workflow directory.
Instead:
- keep it in `00-system-overview/workflow-registry.md` as `emerging`
- or keep it as a task-pack under the nearest stable workflow

Promote a work area into a formal workflow only when one or more of the following are true:
- it recurs
- it has a clear input/output contract
- it has independent decisions or root causes
- it is likely to be resumed separately in future threads
- it has meaningful restart cost

## Task-pack granularity

Task-packs should be **bounded delivery units**.

Good examples:
- one feature increment
- one bugfix cluster
- one migration batch
- one documentation rewrite batch
- one output-generation batch

Avoid:
- using one task-pack for an entire long-lived subsystem
- creating micro-task task-packs that are too small to justify restart-oriented docs

## What you must create or update

You must create or update a real usable `project-docs/` tree for this project.

Minimum required files:

- `project-docs/README.md`
- `project-docs/00-system-overview/overview.md`
- `project-docs/00-system-overview/repo-map.md`
- `project-docs/00-system-overview/reading-paths.md`
- `project-docs/00-system-overview/workflow-registry.md`
- one directory per formal workflow
- `project-docs/06-handoffs-and-doc-maintenance/`

For every formal workflow, create or update:
- `overview.md`
- `how-to-start.md`
- `inputs-and-outputs.md`
- `current-state.md`
- `decision-log.md`
- `root-causes.md`
- `task-packs/`

## Current-state requirement

`current-state.md` is mandatory for every formal workflow.

It must include at least:
- `Status`
- `Last Updated`
- `Owner`
- optional `Next Review`

The default reading path must include workflow `current-state.md`.

## Reviewing reusable results

- Keep the scaffold README's review instructions in the target docs. Use the standard's optional `## Depends On` and `## Verified By` records for reusable results as you touch them. Skip historical backfill and never invent revisions or checks.
- During the controller pass and before delivery, check relevant inputs and evidence. Trace changed inputs or withdrawn evidence through affected task-packs only.
- When task-packs exist, run `python -X utf8 -B "<STANDARD_PACKAGE_PATH>/scripts/check_project_state.py" "<TARGET_PROJECT_ROOT>/project-docs"` after adoption or significant changes. Keep the actual checker location available in the target README. Separate review items (exit 1), scan errors (exit 2) and unknown checks (possible even on exit 0). Never refresh revisions without verifying the content.
- Preserve progress in `Status`. Add `Validity: needs-review` for unresolved impact and link the pack under workflow `Next Actions`. Report open reviews separately from structural validation and clear them only after verification.
- Where relevant, preserve `Acceptance Criteria`, bind evidence to `Target` and `Target Revision`, and keep the baseline separate from candidates in `Stable Facts` until selection.
- For required independent review after submission and before acceptance, have an unexposed reviewer record expectations from original inputs before seeing the candidate. Then compare the checked version and link the findings. Label self-checks accurately.

## Migration rules

If the project already has partial materials such as:
- `docs/`
- `memory/`
- old handoffs
- status notes
- reports
- generated outputs
- partial README/spec files

then:
- inspect them
- extract only high-value reusable information
- migrate that information into canonical `project-docs/`
- do NOT blindly copy noisy historical content

Promote:
- system structure
- workflow contracts
- active task state
- durable decisions
- reusable root causes
- relevant file entry points

Do not dump:
- raw terminal history
- full chat transcripts
- redundant summaries
- low-signal chronology

## External state rule

Important project state may exist outside the repository.
If so:
- summarize it in `project-docs/`
- point to it clearly
- do not pretend `project-docs/` replaces it fully

## Content rules

Canonical docs should be readable by both humans and agents.
Use concise, direct English in the document bodies.

Planning and progress communication to the user should be in Chinese.

When uncertain:
- prefer fewer workflows
- prefer clearer task-packs
- prefer conservative migration
- prefer preserving restartability over completeness-by-noise

## Deliverables

At the end, report:
1. the workflow list you identified
2. which workflows are `emerging`, `active`, or `stable`
3. which task-packs you created
4. which old materials you mined for migration
5. which files you created or updated under `project-docs/`
6. important unresolved information gaps
7. validator result

## Validation

After creating or updating `project-docs/`, run:

`<STANDARD_PACKAGE_PATH>/scripts/validate_project_docs_scaffold.py <TARGET_PROJECT_ROOT>/project-docs`

If validation fails:
- fix the issues
- rerun validation
- do not claim completion before it passes, unless you explicitly explain a remaining blocker

## Execution rule

Do not stop at analysis.
Actually create or update the usable `project-docs/` tree for the current project.
```

---

## 中文版 Prompt

```text
你负责为当前项目建立或扩展一套项目级文档系统。

请将以下标准包作为治理参考：

标准包根目录：
<STANDARD_PACKAGE_PATH>

你的目标：
为当前项目创建或升级一套可用的 `project-docs/`，使未来任何新线程都能够：
1. 快速理解项目整体结构与当前状态；
2. 识别相关 workflow；
3. 识别相关 task-pack；
4. 知道接下来该查看哪些文件；
5. 无需重新阅读大量历史聊天就能继续工作。

这个项目使用：
- 项目级 `AGENTS.md` 作为持久规则层
- `project-docs/` 作为持久项目记忆层

不要把这当成一次机械复制脚手架的任务。
你必须先理解当前项目，再据此实例化文档。

## 先阅读标准包中的这些文件

- `<STANDARD_PACKAGE_PATH>/README.md`
- `<STANDARD_PACKAGE_PATH>/standards/project-docs-standard.md`
- `<STANDARD_PACKAGE_PATH>/standards/project-docs-authoring-playbook.md`
- `<STANDARD_PACKAGE_PATH>/standards/project-docs-migration-playbook.md`

同时检查：
- `<STANDARD_PACKAGE_PATH>/scaffold/project-docs/`
- `<STANDARD_PACKAGE_PATH>/checklists/adoption-checklist.md`
- `<STANDARD_PACKAGE_PATH>/scripts/validate_project_docs_scaffold.py`

## 必须遵循的运行模型

不要假设存在一个永久固定的总控线程。

相反，你应先执行一次轻量 **controller pass**：
- 阅读 `AGENTS.md`
- 如果已有 `project-docs/`，先阅读它
- 检查仓库结构
- 检查重要源码目录
- 检查已有 docs、memory、handoff、report 或输出目录
- 检查关键代码和生成产物
- 判断当前项目状态
- 然后再决定是否：
  - 直接实例化/更新文档
  - 或先把项目拆成 workflows 和 task-packs

## Workflow 模型

使用 `workflow -> task-pack` 作为主要结构。

重要说明：
- 早期项目中的 workflows 可能并不完整
- 一个项目一开始只有 2-3 个粗粒度 workflow 是可以接受的
- 不要过早创建太多 workflow
- `task-pack` 应作为主要的、有边界的工作恢复单位

使用以下 workflow 状态：
- `emerging`
- `active`
- `stable`

如果某个工作域还不够成熟，不足以成为正式 workflow，不要强行创建新的顶层 workflow 目录。
相反，应当：
- 把它记录到 `00-system-overview/workflow-registry.md` 中，状态记为 `emerging`
- 或将它作为最接近的稳定 workflow 下的一个 task-pack

只有在满足以下一项或多项条件时，才将某个工作域提升为正式 workflow：
- 它会重复出现
- 它有清晰的输入/输出契约
- 它有独立的决策或 root causes
- 它很可能在未来被单独恢复和继续执行
- 它有明显的重启成本

## Task-pack 粒度

Task-pack 应当是 **有边界的交付单元**。

好的例子：
- 一个功能增量
- 一个 bugfix cluster
- 一次迁移批次
- 一次文档重写批次
- 一次输出生成批次

避免：
- 用一个 task-pack 表示整个长期存在的子系统
- 创建过于微小、不值得为重启和交接单独建文档的微任务 task-pack

## 你必须创建或更新的内容

你必须为这个项目创建或更新一棵真正可用的 `project-docs/`。

最少必须包含：

- `project-docs/README.md`
- `project-docs/00-system-overview/overview.md`
- `project-docs/00-system-overview/repo-map.md`
- `project-docs/00-system-overview/reading-paths.md`
- `project-docs/00-system-overview/workflow-registry.md`
- 每个正式 workflow 的目录
- `project-docs/06-handoffs-and-doc-maintenance/`

对于每个正式 workflow，创建或更新：
- `overview.md`
- `how-to-start.md`
- `inputs-and-outputs.md`
- `current-state.md`
- `decision-log.md`
- `root-causes.md`
- `task-packs/`

## current-state 要求

每个正式 workflow 都必须有 `current-state.md`。

至少包含：
- `Status`
- `Last Updated`
- `Owner`
- 可选 `Next Review`

默认阅读路径必须包含 workflow 的 `current-state.md`。

## 复核可复用的成果

- 在目标文档中保留脚手架 README 的复核说明。处理可复用成果时，按标准选用 `## Depends On` 和 `## Verified By` 记录。无需批量回填历史任务，不得编造版本或检查结果。
- 在 controller pass 和交付前检查相关输入与证据。输入变化或证据撤回时，只沿受影响的 task-pack 追踪下游。
- 已有任务包时，在接入或重要变更后运行 `python -X utf8 -B "<STANDARD_PACKAGE_PATH>/scripts/check_project_state.py" "<TARGET_PROJECT_ROOT>/project-docs"`。在目标 README 中保留可用的脚本位置。分别汇报复核项（退出码 1）、扫描异常（退出码 2）和无法核实的记录（即使退出码为 0 也可能存在）。核实内容后才能更新版本。
- 保留 `Status` 中的进度，影响未查清时添加 `Validity: needs-review`，并在 workflow 的 `Next Actions` 中链接。将未解决的复核事项与结构校验结果分开汇报，核实后再解除复核。
- 按需保留 `Acceptance Criteria`，用 `Target` 和 `Target Revision` 标明证据覆盖的成果及版本。选定方案前，在 `Stable Facts` 中分开记录基线与候选。
- 需要独立审查时，在提交后、验收前，让未看过候选成果的审查者先根据原始输入记录预期，再查看指定版本、对照并链接审查结果。自检应如实标注。

## 迁移规则

如果项目里已经有部分材料，例如：
- `docs/`
- `memory/`
- 旧 handoffs
- 状态笔记
- reports
- 已生成输出
- 部分 README/spec 文件

那么你必须：
- 检查它们
- 只提取高价值、可复用的信息
- 将这些信息迁移到 canonical `project-docs/`
- 不要盲目复制带噪音的历史内容

应当提升到 canonical docs 的内容：
- 系统结构
- workflow 契约
- 当前活跃任务状态
- durable decisions
- 可复用的 root causes
- 相关文件入口

不要堆进去：
- 原始终端历史
- 完整聊天记录
- 冗余摘要
- 低信号时间线

## 外部状态规则

项目的重要状态可能存在于仓库之外。
如果存在这种情况：
- 在 `project-docs/` 中进行摘要
- 明确给出入口指向
- 不要假装 `project-docs/` 能完全替代这些外部状态源

## 内容规则

Canonical docs 必须同时适合人和 agent 阅读。
文档正文使用简洁、直接的英文。

向用户汇报 planning 和进展时使用中文。

如果不确定：
- 优先减少 workflow 数量
- 优先让 task-pack 更清晰
- 优先保守迁移
- 优先保证可恢复性，而不是堆积噪音式完整性

## 最终交付

最后必须汇报：
1. 你识别出的 workflow 列表
2. 哪些 workflow 是 `emerging`、`active`、`stable`
3. 你创建了哪些 task-packs
4. 你从哪些旧材料中提取并迁移了内容
5. 你在 `project-docs/` 下创建或更新了哪些文件
6. 还存在哪些重要信息缺口
7. validator 结果

## 校验

在创建或更新 `project-docs/` 后，运行：

`<STANDARD_PACKAGE_PATH>/scripts/validate_project_docs_scaffold.py <TARGET_PROJECT_ROOT>/project-docs`

如果校验失败：
- 修复问题
- 重新运行校验
- 在校验通过前，不要宣称任务完成；除非你明确说明剩余阻塞

## 执行规则

不要停留在分析阶段。
你必须真正为当前项目创建或更新可用的 `project-docs/`。
```
