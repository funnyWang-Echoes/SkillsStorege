# docs/ — 仓库级变更与同步记录

本目录保存与本仓库 Skill / MCP 库相关的**跨设备同步、版本检查、来源核验、计划与决策**等结构化记录。每条记录作为单文件提交到 git，便于事后追溯证据。

## 规则

- 文件名格式：`<event-kind>-<topic>-<YYYY-MM-DD>.md`，其中 `<event-kind>` 在以下枚举中：
  - `sync` — 跨设备/会话的状态或文件同步（如 `AGENTS.md` 同步、prompt 模板同步）
  - `version-check` — 上游版本比对（安装目录 `other-Skills/` 与上游 HEAD）
  - `source-verify` — 外部 Skill/MCP 来源核验（URL、License、作者、commit 是否真实）
  - `plan` — 长期计划、迁移方案、版本升级路线
  - `decision` — 重大设计决策（与 `decisions/<topic>.md` 类似，但属于仓库级而非 Skill 级）
- 每个文件必须包含：
  - **日期**、**触发原因**、**执行人或 Agent 会话标识**（可写「main session」或自动生成的 session id）
  - **事实证据**：命令输出、URL、commit SHA、文件路径、行号
  - **结论**：明确的"已同步 / 待同步 / 已核验通过 / 已核验失败 / 暂缓"等
  - **残留风险与下一步**
- 一条记录只写一件事，避免把多类事件混在同一文件里。

## 与根目录 Readme.md 的关系

- 根 `Readme.md` 的「外部来源刷新记录」表只列**外部 Skill/MCP 入库与安装目录更新**事件（含拉取 commit）。
- 「后续待办」列表只列**当前活跃的待办**与**关键决策指针**。
- `docs/` 内的文件提供**完整证据**与背景，是上面两表的展开版。
- 2026-12-13 之前的记录描述的是旧结构（他人 Skill 剥离后入库 `other-Skills/`、深度改造的留在原处）。读这些记录时按对照表换算路径：现在的 `other-Skills/` 是不追踪的安装目录，ResearchVault 系列与 `autoresearch` 已迁到 `my-Skills/`。记录本身不改写，见 [decision-install-dir-2026-12-13.md](decision-install-dir-2026-12-13.md)。
- **提交哈希**：仓库在 2026-12-13 改写过一次历史，此前的提交哈希全部变了。本目录各记录里引用的本仓库提交哈希已按 `.git/filter-repo/commit-map` 换成新哈希，内容没有改。有 5 个只涉及他人 Skill 的同步提交在改写后变空被移除（`047de35`、`78b2d6c`、`b671c7b`、`e898ed8`、`7d5eeda`），记录里引用它们的哈希只能到备份 `D:\SkillsStorege-history-backup-2026-12-13\` 里解析。上游仓库的哈希不受影响。详见 [decision-rewrite-history-2026-12-13.md](decision-rewrite-history-2026-12-13.md)。

## 索引

| 文件 | 类型 | 日期 | 摘要 |
|---|---|---|---|
| [others-skills-version-check-2026-08-26.md](others-skills-version-check-2026-08-26.md) | version-check | 2026-08-26 | `other-Skills/` 14 个 Skill 与上游 HEAD 逐项比对；建议按优先级刷新 `neat-freak` v3.0 → `web-design-engineer` v1.3.0 → `aihot` v1.5.4 → `video-shotcraft`；修正 `autoresearch` 与 `ppt-master` 来源描述。 |
| [sync-others-skills-2026-08-26.md](sync-others-skills-2026-08-26.md) | sync | 2026-08-26 | 4 个 Skill 同步落地记录：每 Skill 一个 commit，doing 工作副本 + `diff -rq` 校验；`video-shotcraft` 同步时排除上游 `.git/` 184M；记录残留风险（`ppt-master` 入库 commit 待重核、`doing/.env` 违规、`neat-freak` evals fixture `.env`）。 |
| [source-verify-archify-2026-09-19.md](source-verify-archify-2026-09-19.md) | source-verify | 2026-09-19 | `tt-a1i/archify` 来源核验通过（MIT、main HEAD `72c750bb`、本体在 `archify/` 子目录）；按用户决策**只登记不入库**，登记按需拉取命令；本机已装副本与 HEAD 的 git blob 哈希比对：63 一致 / 16 落后 / 139 缺失（`test/` 与 `package-lock.json` 属发行裁剪）。 |
| [source-verify-grill-me-2026-09-19.md](source-verify-grill-me-2026-09-19.md) | source-verify | 2026-09-19 | `grill-me` / `grilling` **来源待确认**：本机唯一副本在 `C:\Users\c\.codex\skills\`（`~/.zcode/skills/grill-me` 是指向它的符号链接），frontmatter 无来源字段，公开检索未命中同文本（已排除 `RobMitt/grill-me-skill`、`joshuawheelock/grill-me`）；连带发现 ZCode 侧未链接 `grilling`，`/grilling` 为悬空引用。 |
| [sync-harness-installs-2026-09-19.md](sync-harness-installs-2026-09-19.md) | sync | 2026-09-19 | 核验本机安装拓扑（ZCode 侧是指向仓库的符号链接，Codex 侧是实体副本）；把 Codex 侧 4 个过期 Skill（`aihot`/`neat-freak`/`web-design-engineer`/`ppt-master`）重同步为与仓库逐字节一致；覆盖前逐个判定无本地独有内容（142 个独有文件全部是 v2 时代上游文件，可由 `d620cb5` 与 `7d5eeda` 佐证）；备份 65 MB 在 `skills-backup-2026-09-19`。同时纠正早前"安装副本与仓库一致"的无效比对。 |
| [sync-agents-protocol-2026-10-01.md](sync-agents-protocol-2026-10-01.md) | sync | 2026-10-01 | 个人协作协议 `myAgentsMD/AGENTS.md` 两轮修订（476 行 / 168 条 → 175 行 / 79 条，关键词计数核验无语义丢失）：首轮简化去重并规整排版；第二轮按用户审查移除第 9 章硬编码的 `mavis`/`explore`/`worker`/`verifier` 四角色——查证 `mavis` 实为 MiniMax Code 的 API 路径名，三端 harness 均不提供该命名，该条在 Codex / Claude Code 中会导致规则自相矛盾。三端副本同步为与母本同 md5 `cbfb8a11`；记录"三处实体副本需手动重分发"这一重复出现的未自动化风险。 |
| [sync-harness-installs-2026-10-02.md](sync-harness-installs-2026-10-02.md) | sync | 2026-10-02 | 本机（`C:\Users\funnyWang\`、仓库 `D:\SkillsStorege\`）四端 AGENTS.md 同步到 `a2d677d` 协议精简版：ZCode / Codex / Claude 三处旧版覆盖 + **MiniMaxCode（`~/.minimax`）首次纳入**（新建 `AGENTS.md`）；四处 md5 与母本一致（`779607dc`）。注明本机与 2026-09-19 那台机器拓扑结论不互适用，MiniMaxCode 是否读取该路径未验证。 |
| [source-verify-anatomy-2026-11-14.md](source-verify-anatomy-2026-11-14.md) | source-verify | 2026-11-14 | `wheresryan22/anatomy` 来源核验通过（MIT、27,205 stars、HEAD `1482e84`、仓库根即真实 Skill）；整仓 27.6 MB 中 25.7 MB 是上游已提交的构建产物 `.html`/`.pdf`（由 `build.mjs`、`scripts/print.mjs` 可再生，重建结果与上游提交逐字节一致），剥离后入库 132 文件 / 1.9 MB（逐文件 SHA-256 132/132 一致）；上游测试 270 项 262 通过、8 项失败全部归因于本机缺 `typescript`/`esbuild` 与 Windows 上 Chrome 启动竞态。 |
| [sync-harness-installs-2026-11-14.md](sync-harness-installs-2026-11-14.md) | sync | 2026-11-14 | `anatomy` 以 junction 挂载到 ZCode / ChatGPT-Codex / MiniMax Code 三个 skills 目录（三处逐一验证 `SKILL.md` 可读、33,589 B）；`~/.minimax/skills/` 此前为空，本次为其首个 Skill；根 `Readme.md` 的安装拓扑小节按本机 `C:\Users\funnyWang\` 事实改写。 |
| [decision-install-dir-2026-12-13.md](decision-install-dir-2026-12-13.md) | decision | 2026-12-13 | 仓库按 git 追踪拆成两类：`other-Skills/` 成为不追踪的安装目录（14,378 个文件离开索引），带本地化改动的 8 个 Skill（ResearchVault 系列、`autoresearch`）迁入 `my-Skills/`，`~/.zcode/skills/` 下 7 个 junction 重指；记录决策依据（12 处链接、换行符与 `checkout-index` 的坑）与验证结果。 |
| [version-check-slepp-ssh-mcp-2026-12-13.md](version-check-slepp-ssh-mcp-2026-12-13.md) | version-check | 2026-12-13 | `slepp-ssh-mcp` 从 `28834a8` 更新到上游 `37381dd`（未发版的 main 提交）：运行时只改一处 schema 关键字（`oneOf` → `anyOf`）；保留的 14 个文件与上游逐 blob 一致。本机无 WSL，POSIX 套件未重跑，依据上游 Linux CI 全绿；Windows 原生新旧对照原有用例零变化，上游新增的一个用例在 Windows 上会挂起。`extra_ssh_args` 的 `-F`/`-S` 绕过复测仍未修。 |
| [sync-install-dir-2026-12-13.md](sync-install-dir-2026-12-13.md) | sync | 2026-12-13 | 安装目录首次落地：14 个现有条目更新为上游完整版（`ppt-master` 5.0.0 → 6.11.0），新增 13 个，逐文件哈希校验 27/27 通过；图片 14 个 skill 的约束评估（装 8、换 1、不装 5）、去重结果（`grilling` 来源确认为 mattpocock/skills）与 13 个上游的 HEAD 核验。 |
| [sync-harness-repoint-2026-12-13.md](sync-harness-repoint-2026-12-13.md) | sync | 2026-12-13 | 本机同名的 23 个实体副本（`~/.codex/skills` 14 个、`~/.cc-switch/skills` 9 个）和 `~/.zcode/skills` 的 8 个二级链接改为直接指向本仓库；替换前逐文件确认副本内容都来自本仓库历史或上游历史（12 个文件对上游 blob、69 个旧版 ppt-master 模板对上游提交），备份 84 MB 在 `skills-backup-2026-12-13`。另记录 6 个改动前就悬空的链接。 |
| [sync-harness-mount-new-skills-2026-12-13.md](sync-harness-mount-new-skills-2026-12-13.md) | sync | 2026-12-13 | 13 个新 skill 以 Junction 挂到 8 个 harness skills 目录（zcode、codex、claude、minimax、codebuddy、lingma、reasonix、trae-cn），共 104 个；记录范围判定依据与不挂载的目录。 |
| [decision-rewrite-history-2026-12-13.md](decision-rewrite-history-2026-12-13.md) | decision | 2026-12-13 | 改写 git 历史：清除 `other-Skills/` 下 14 个他人 Skill 的旧版本，`.git` 111 MB → 2.3 MB，`master` 的树逐字节不变，自有内容的历史深度不变；删除 2 个已并入的分支和 1 个 Codex 检查点引用；5 个只改过他人 Skill 的同步提交被移除；文档里 20 处旧哈希换成新哈希。改写前的完整历史备份在 `D:\SkillsStorege-history-backup-2026-12-13\`。改写后的历史已于同日强推到远端，推送过程与注意事项见该文件。 |
| [sync-install-dir-diagram-lieflat-2026-12-14.md](sync-install-dir-diagram-lieflat-2026-12-14.md) | sync | 2026-12-14 | 按新规则完整重装 `diagram-design`（上游 `049fc8b`，342 文件）与 `lieflat-charts`（上游 `4b4e75b`，140 文件），逐个核对上游 blob SHA（342/342、140/140）；`lieflat-charts` 因代理下 git HTTPS 握手失败改用 codeload tarball + `--from`。ZCode junction 与 Codex 实体副本同步更新，`Readme.md` 登记表增至 29 个。 |
