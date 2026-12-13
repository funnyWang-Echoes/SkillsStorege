# 13 个新 skill 通过链接挂载到本机 agent

- **日期**：2026-12-13
- **类型**：sync
- **触发原因**：用户要求把新安装的 skill 通过链接安装到本机的多个 agent 软件。
- **执行**：main session（ZCode，`sess_c3033a6d`），仓库 `D:\SkillsStorege`

## 事实证据

### 挂载的 skill

2026-12-13 安装目录新增的 13 个：`figure-studio`、`motion-showreel`、`teardown`、`in-your-own-words`、`reframe`、`sharpen`、`bro`、`correct`、`tdd`、`grilling`、`handoff`、`retro`、`writing-for-agents`。改动前它们只在不追踪的 `other-Skills/` 里，没有挂到任何 harness。

### 范围怎么定的

标准：本机上**已经用链接共享 skill 的 harness skills 目录**。

| 目录 | 挂载前的情况 | 决定 |
|---|---|---|
| `~/.zcode/skills`、`~/.codex/skills`、`~/.claude/skills`、`~/.minimax/skills` | `AGENTS.md` 记录的四端，已有指向本仓库的链接 | 挂载 |
| `~/.codebuddy/skills`、`~/.lingma/skills`、`~/.reasonix/skills`、`~/.trae-cn/skills` | 各有 2 个 2026-10-01 创建的 Junction，指向 `~/.agents/skills/` 的 `json-canvas`、`obsidian-bases` | 挂载，沿用同一种做法 |
| `~/.gemini/skills`、`~/.config/opencode/skills`、`~/.hermes/skills` | 空目录 | 不挂载，没有证据表明在使用 |
| `~/.agents/skills` | 另一批 skill 的实体目录；ZCode 同时读它和 `~/.zcode/skills`（`json-canvas`、`obsidian-bases` 因此各出现两次） | 不挂载，否则同一 skill 出现两次 |
| `~/.workbuddy/skills-marketplace/skills/`、`~/.workbuddy/skills/`、`~/.qoderworkcn/skills/`、`~/.hub/skills/`、`~/.deepseek/skills/` | 应用自己管理的 skill 目录或商店 | 不挂载，应用对链接条目的行为未知 |
| `.minimax/agents/*/skills`、`.codex/.tmp/plugins*`、`.trae-cn/builtin/*`、`.workbuddy/connectors-marketplace/*`、`Movies/Hub/skills` 等 | 应用内部目录 | 无关 |

13 个名字在 8 个目标目录里都没有同名条目。

### 操作与验证

- 计划 104 项（8 × 13），全部是 create。预检确认目标目录没有同名条目、仓库目标有 `SKILL.md` 后执行，104/104 成功。每项创建后校验 `LinkType` 是 Junction、`Target` 等于预期、经链接读到的 `SKILL.md` 哈希等于仓库里的。
- 事后独立复核：8 个目录各 13/13 个条目的 `SKILL.md` 与 `other-Skills/<name>/SKILL.md` 逐字节相同（`cmp`）。
- ZCode 创建后自动重扫，会话技能列表里出现了全部 13 个。
- 日志：`C:\Users\funnyWang\skills-backup-2026-12-13\links-created-for-13-new-skills.log`。

## 结论

已同步。13 个新 skill 在 8 个 harness skills 目录里各有一个指向 `other-Skills/<name>` 的 Junction，共 104 个。

## 残留风险与下一步

- 只有 ZCode 有直接证据（技能列表里出现）。其余 7 处依据的是目录里已有的链接在用，没有逐个打开应用确认。
- Claude 侧的 13 个是直接放在 `~/.claude/skills/` 的 Junction，不经过 cc-switch，cc-switch 的技能列表里不会显示它们。
- pstack 的 6 个 skill 带 `disable-model-invocation: true`，只在显式调用时运行。
- 要扩大到 Gemini / OpenCode / Hermes，对相应目录执行同样的 create 即可；要撤销，按日志里的路径删除 Junction（只用 `[System.IO.Directory]::Delete`）。
