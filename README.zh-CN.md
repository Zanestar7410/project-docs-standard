# Project Docs Standard

中文说明 | [English](./README.md)

`project-docs-standard` 是一套适用于**单仓库软件项目**的轻量项目文档操作包，目标是在不引入重型流程管理的前提下，为项目建立可持续维护的项目记忆层。

它适用于使用以下结构的项目：

- `AGENTS.md` 作为持久规则层
- `project-docs/` 作为持久项目记忆层与重启接手层

## 它解决什么问题

这个仓库帮助项目：

- 在新的 Codex/Claude 线程中快速恢复上下文，而不用重读大量聊天记录
- 按 `workflow -> task-pack` 组织项目记忆
- 持久保存当前状态、关键决策和 bug 根因
- 同时支持早期只有少量粗 workflow 的项目，以及后期逐渐细化的项目
- 将 raw handoff 与 canonical project docs 清晰分离

## 核心模型

标准的核心组织方式是：

- `workflow` 作为主要组织单位
- `task-pack` 作为有边界的交付与重启单元

它同时支持：

- 早期项目只有 2-3 个粗粒度 workflow
- 尚未成熟到需要顶层目录的 `emerging` workflows
- 通过轻量 `controller pass` 支持随时新开的线程
- 在必要时保留“外部状态源”的可能性

## 仓库包含内容

- 核心标准：
  - [`standards/project-docs-standard.md`](./standards/project-docs-standard.md)
- 编写维护说明：
  - [`standards/project-docs-authoring-playbook.md`](./standards/project-docs-authoring-playbook.md)
- 迁移说明：
  - [`standards/project-docs-migration-playbook.md`](./standards/project-docs-migration-playbook.md)
- 可复制脚手架：
  - [`scaffold/project-docs/`](./scaffold/project-docs/)
- 已填充 worked example：
  - [`scaffold/project-docs/07-worked-example/`](./scaffold/project-docs/07-worked-example/)
- 提供给新 Codex/Claude 线程使用的中英双语执行型 prompt：
  - [`execution-prompt-bilingual.md`](./execution-prompt-bilingual.md)
- 轻量 validator：
  - [`scripts/validate_project_docs_scaffold.py`](./scripts/validate_project_docs_scaffold.py)
- adoption checklist：
  - [`checklists/adoption-checklist.md`](./checklists/adoption-checklist.md)
- validator 测试：
  - [`tests/test_validate_project_docs_scaffold.py`](./tests/test_validate_project_docs_scaffold.py)

## 快速开始

1. 将 [`scaffold/project-docs/`](./scaffold/project-docs/) 复制到目标项目根目录。
2. 将 `01-workflow-template/` 改名为第一个真实 workflow 名称。
3. 优先填写 `00-system-overview/`。
4. 先做一次轻量 controller pass：
   - 检查代码、输出、`AGENTS.md` 和 `project-docs/`
   - 判断当前线程是直接执行，还是继续拆分工作
5. 仅为稳定或明显会重复出现的工作域创建正式 workflow。
6. 尚未成熟的工作域先记录在 `00-system-overview/workflow-registry.md` 中。
7. 在把文档交给未来线程前，更新好 `current-state.md`。
8. 用 validator 检查实例化后的 `project-docs/`。

## 校验实例化后的文档树

```bash
python scripts/validate_project_docs_scaffold.py /path/to/target/project-docs
```

预期行为：

- 原始 scaffold 在未实例化前应当校验失败
- 实例化并清理完成后的 `project-docs/` 应当校验通过

## 检查已登记的依赖

项目已有任务包时，在接手、重要变更后和交付前，从标准包运行只读检查。使用 Python 3.10+ 标准库，仅比对 Git 版本时需要本地 Git。

```bash
python -X utf8 -B scripts/check_project_state.py /path/to/target/project-docs
```

追加 `--format json` 可获取带版本号的报告和当前 SHA-256 指纹。默认跳过保留的 `07-worked-example` 示例目录，演练时可追加 `--include-example`。退出码 0 表示未发现复核触发项，1 表示有待复核项，2 表示调用或扫描异常。即使为 0，也要单独检查无法核实的记录。详见[字段与适用范围](standards/project-docs-standard.md#read-only-state-checks)。

## 给新线程的执行型 Prompt

如果你希望让另一个项目中的新 Codex/Claude 线程直接按本标准创建项目文档，请使用：

- [`execution-prompt-bilingual.md`](./execution-prompt-bilingual.md)

其中包含：

- 英文执行型 prompt
- 中文翻译
- 标准包路径和目标项目路径的占位说明

## 仓库结构

```text
project-docs-standard/
  README.md
  README.zh-CN.md
  LICENSE
  CONTRIBUTING.md
  PUBLISHING.md
  execution-prompt-bilingual.md
  checklists/
  scaffold/
  scripts/
  standards/
  tests/
```

## Validator 与 Checklist 的使用方式

默认做法：

- 只把 `scaffold/project-docs/` 复制到目标项目
- validator 和 checklist 保留在本仓库中
- 从本仓库对目标项目中的 `project-docs/` 运行校验

如果团队希望 validator 跟随目标项目一起走，也可以把 `scripts/` 和 `checklists/` 一起复制过去，但这不是必需的。

## 适用场景

以下情况适合使用这套标准：

- workflow 会重复出现
- 可能存在多个线程或多个 agent
- 项目有明显的重启和接手成本
- 需要保存 recurring bugs 或关键决策
- 需要让人和 agent 都快速理解系统与当前活跃工作单元

## 不适用场景

以下情况不建议使用完整标准：

- 一次性脚本
- 极小的单文件实验
- 完全没有稳定 workflow 边界的临时探索

这些情况下，一个简短 `README.md` 加一个活动 handoff 文件通常就够了。

## 许可证

本仓库采用 [MIT License](./LICENSE) 开源。
