# 同名实体副本改为指向本仓库的链接

- **日期**：2026-12-13
- **类型**：sync
- **触发原因**：用户要求把其他 agent 软件里与本仓库同名的 skill 指向本仓库的 skill。
- **执行**：main session（ZCode，`sess_c3033a6d`），仓库 `D:\SkillsStorege`，本机 `C:\Users\funnyWang`

## 事实证据

### 普查范围

`find ~ -maxdepth 6 -type d -iname skills`（排除 `node_modules`、`.git`、`AppData` 等），再对每个目录的每个条目读取 `LinkType` / `Target` / `SKILL.md` 是否可读。与本仓库条目有关的 harness skills 目录是 `~/.zcode`、`~/.codex`、`~/.claude`、`~/.cc-switch`、`~/.minimax`；其余命中项是应用内置或自管目录（Codex 插件临时克隆、WorkBuddy connectors 商店、Trae builtin、`.minimax/agents/*` 等），里面没有本仓库的条目。

### 改动前的同名副本

| 目录 | 实体副本（不是链接） |
|---|---|
| `~/.codex/skills` | 对应安装目录条目的 10 个：`aihot`、`beautiful-article`、`gpt-image-2`、`hv-analysis`、`khazix-writer`、`neat-freak`、`ppt-master`、`storage-analyzer`、`web-design-engineer`、`web-video-presentation`。对应 `my-Skills/` 条目的 4 个：`agent-trajectory-analysis`、`paper-close-reading`、`sim-agent-research`、`workspace-bootstrap`。 |
| `~/.cc-switch/skills` | 9 个：`gpt-image-2`、`hv-analysis`、`kb-retriever`、`khazix-writer`、`neat-freak`、`ppt-master`、`web-design-engineer`、`web-video-presentation`、`sim-agent-research`。 |
| `~/.zcode/skills` | 8 个二级 Junction，目标是 `~/.codex/skills/<name>`：`hv-analysis`、`khazix-writer`、`neat-freak`、`ppt-master`、`storage-analyzer`、`web-design-engineer`、`web-video-presentation`、`sim-agent-research`。 |
| `~/.claude/skills` | 4 个二级符号链接，目标是 `~/.cc-switch/skills/<name>`（cc-switch 创建）：`neat-freak`、`ppt-master`、`web-design-engineer`、`web-video-presentation`。 |

### 副本里没有用户自写内容

方法：对副本里的每个文件算 git blob 哈希（原始字节、CRLF→LF 各一次），先对照本仓库历史里同路径出现过的全部 blob（`git rev-list --objects --all -- <path>`），不命中的再对照上游仓库全历史同路径的 blob。排除 `node_modules`、`.venv`、`tmp`、`.env`、`__pycache__`。

| 副本 | 文件数 | 命中本仓库历史 | 不在本仓库历史 |
|---|---|---|---|
| `ppt-master`（codex、cc-switch 相同） | 11,982 | 11,913 | 69 |
| `gpt-image-2`（codex、cc-switch 相同） | 102 | 99 | 3 |
| `neat-freak`（codex、cc-switch 相同） | 3 | 1 | 2 |
| `kb-retriever`（cc-switch） | 7 | 5 | 2 |
| `beautiful-article`、`hv-analysis`、`khazix-writer`、`storage-analyzer`、`web-design-engineer`、`web-video-presentation`、`aihot` | 全部 | 全部 | 0 |
| `agent-trajectory-analysis`、`paper-close-reading`、`sim-agent-research`、`workspace-bootstrap` | 全部 | 全部（且与 `my-Skills/` 当前版本一致） | 0 |

不在本仓库历史里的文件，逐个在上游全历史里找到了相同的 blob：

- `gpt-image-2` 的 `SKILL.md`、`README.md`、`README.zh-CN.md`：ConardLi/garden-skills `skills/gpt-image-2/`。
- `neat-freak` 的 `SKILL.md`、`references/sync-matrix.md`：KKKKhazix/khazix-skills `neat-freak/`。
- `kb-retriever` 的 `README.md`、`README.zh-CN.md`：ConardLi/garden-skills `skills/kb-retriever/`。
- `ppt-master` 的 69 个文件（`templates/layouts/china_telecom_template/`、`中国电建_常规/`、`中国电建_现代/` 与 `templates/icons/chunk-filled/stop.svg`）：GitHub API 确认这些路径出现在上游 2026-01-30 至 2026-05-22 的提交里（`a5e8ee1`、`4e57f2f`、`5633052`、`edee924` 等），之后被上游移除。

另外核对到：codex 副本就是本仓库 2026-06-14 首次入库（`2d14ad8`）时的版本，`ppt-master`、`aihot`、`web-design-engineer`、`storage-analyzer`、`hv-analysis`、`khazix-writer` 的 `SKILL.md` 与该提交的 blob 相同。codex 与 cc-switch 的 7 个共有名字逐字节相同。副本里没有 `node_modules`、`.venv`、`tmp`、`.env`。

### 操作

- 计划共 31 项，脚本先对全部条目做预检（类型、当前目标、仓库目标是否有 `SKILL.md`、备份路径是否空闲），预检通过后才改动。
- 23 项 **replace**：实体目录移到备份路径，原位创建指向仓库的 Junction。
- 8 项 **repoint**：`~/.zcode/skills/` 的二级 Junction 删除后重建为直接指向仓库。
- 结果 31/31 成功。`~/.claude/skills/` 的 4 个 cc-switch 符号链接没有改动：它们经 `~/.cc-switch/skills/` 解析到仓库。
- 备份：`C:\Users\funnyWang\skills-backup-2026-12-13\`，84 MB。`codex\`、`cc-switch\` 下各 14 个、9 个目录；`plan-and-previous-state.tsv` 记录每一项的原状态（repoint 项的原目标在最后一列）。

### 验证

- 仓库本体完好：涉及的 11 个 `other-Skills/` 条目文件数与改动前相同（如 `ppt-master` 13,103、`gpt-image-2` 103）；`git status -- my-Skills` 为空。
- 备份完整：23 个备份目录的文件数与改动前副本相同（`ppt-master` 各 11,982）。
- Claude 链路：`~/.claude/skills/` 的 4 个符号链接读到的 `SKILL.md` SHA-256 与仓库相同。
- ZCode 重指后自动重扫，会话技能列表里 `hv-analysis`、`neat-freak`、`storage-analyzer` 等的描述已换成安装目录的新版（`neat-freak` v4.0.0，`storage-analyzer` 的说明含 Linux）。

### 没有处理的同名项

- WorkBuddy skill 商店 `~/.workbuddy/skills-marketplace/skills/` 里的 `aihot`、`khazix-writer`、`autoresearch`，以及 Qoder `~/.qoderworkcn/skills/` 里与本仓库新 skill 同名的 `handoff`。这些目录由应用管理（WorkBuddy 的 `.skill-list-cache.json` 记录了 `skillId`、`filePath` 和签名），改成链接后的行为没有验证过，所以保持原样。

### 顺带发现的悬空链接（改动前就有，不在本次范围，未修）

| 链接 | 类型 | 目标 |
|---|---|---|
| `~/.zcode/skills/grill-with-docs` | Junction | `~/.codex/skills/grill-with-docs`，不存在 |
| `~/.zcode/skills/lammps-simulation` | Junction | `E:\MyWorkSpace\LAMMPS_MCP_SKILL\skill`，不存在 |
| `~/.claude/skills/idea-creator`、`idea-discovery`、`idea-discovery-robot`、`pixel-art` | 符号链接 | `~/.cc-switch/skills/<name>`，都不存在（`pixel-art` 的实体在 `~/.agents/skills/pixel-art`） |

## 结论

已同步。`~/.codex/skills` 的 14 个、`~/.cc-switch/skills` 的 9 个同名实体副本和 `~/.zcode/skills` 的 8 个二级链接，现在都直接指向本仓库；副本里没有丢任何用户自写内容。

## 残留风险与下一步

- cc-switch 把 `~/.cc-switch/skills/` 下的条目当成它管理的 skill；换成 Junction 后它在界面上怎么显示没有验证。
- Junction 按路径解析：仓库里对应条目改名或移动，这些链接会静默失效。动手前按 `AGENTS.md` 的清单检查。
- 6 个悬空链接是否清理由用户决定。
- 确认新版使用正常后可以删除 `C:\Users\funnyWang\skills-backup-2026-12-13\`。
- 恢复方法：replace 项把备份目录移回原路径（先删除该路径上的 Junction）；repoint 项删除 Junction 后重建为指向 `~/.codex/skills/<name>`。
