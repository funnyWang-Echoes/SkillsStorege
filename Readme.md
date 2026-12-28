# SkillsStorege

这个仓库管理可复用的 Agent Skill 与 MCP server，按 **git 是否追踪** 分成两类：

- **追踪并上传**：自己的 Skill、深度改造过的 Skill、它们的共享依赖，以及规则、记录和登记表。
- **不追踪**：下载来的他人 Skill 本体。它们完整地放在安装目录 `other-Skills/` 里，本机各 agent 直接指向那里。

整理原则见 [AGENTS.md](AGENTS.md)。核心规则是：他人的 Skill 用 `tools/install_skill.py` 完整下载到安装目录，不剥离、不入 git，来源与下载方式登记在本文件；自己的 Skill 留在 `my-Skills/`，照常追踪上传。

## 当前结构

```text
my-Skills/                   # 自研 + 深度改造，全部追踪
  agent-trajectory-analysis/
  paper-close-reading/
  paper-deep-analyse/
  research-progress/
  sim-agent-research/
  workspace-bootstrap/
  xhs-knowledge-skill/
  research-vault-ingest-orchestrator/      # 以下 8 个是深度改造的他人 Skill
  research-vault-knowledge-maintainer/
  research-vault-literature-retrieval/
  zotero-analytical-writer/
  zotero-collection-manager/
  zotero-data-fetcher/
  zotero-fulltext-archiver/
  autoresearch/
doing/
  paper-deep-analyse/        # paper-deep-analyse 优化工作副本
myAgentsMD/
  AGENTS.md
other-MCPs/
  slepp-ssh-mcp/
other-Skills/                # 安装目录：不追踪，只有 README.md 例外
  README.md
  <29 个他人 Skill 的完整副本，见下方登记表>
templates/                   # ResearchVault 共享模板
tools/                       # ResearchVault 共享 Python 工具 + install_skill.py
config.example.toml          # ResearchVault 本地配置样例
docs/                        # 仓库级变更与同步记录，索引见 docs/README.md
```

`templates/`、`tools/`、`config.example.toml` 不是 Skill 目录，是 `my-Skills/` 中 ResearchVault 系列 7 个 Skill 的**共享运行时依赖**：Skill 正文用 `../../templates/`、`tools/xxx.py` 这类相对路径引用它们，因此必须与 `my-Skills/` 处于同一层。

2026-12-13 起 `other-Skills/` 不再被 git 追踪：此前入库的 14 个他人 Skill 从索引移除（磁盘文件保留，随后更新为上游完整版），追踪的文件数从 14,516 降到 140。它们的旧版本也已从 git 历史里清除（同日改写历史，`.git` 从 111 MB 降到 2.3 MB）。需要某个旧版本时，用登记表里的 `install … --ref <commit>` 到上游取，或者到改写前的完整备份 `D:\SkillsStorege-history-backup-2026-12-13\` 里取。

## 个人 Agent 指令

`myAgentsMD/` 用来保存我自己的 Agent 协作规则，当前包含 `AGENTS.md`。这个目录的目标是方便换设备时迁移和持续更新个人默认指令，不作为可安装 Skill 管理，因此不适用“每个 Skill 目录必须直接包含 `SKILL.md`”的检查规则。它是**母本**，本机各 harness 的指令文件都是它的实体副本。

本机分发位置（2026-10-01 核验）：

- `C:\Users\c\.zcode\AGENTS.md` — ZCode
- `C:\Users\c\.codex\AGENTS.md` — Codex
- `C:\Users\c\.claude\CLAUDE.md` — Claude Code

三处都是**实体副本**，改动母本后必须手动重新分发，命令为 `cp myAgentsMD/AGENTS.md <目标路径>`。分发后核对 md5 与母本一致。同步记录见 [docs/sync-agents-protocol-2026-10-01.md](docs/sync-agents-protocol-2026-10-01.md)。

## 我自己的 Skills（`my-Skills/`，追踪）

### 自研

| Skill | 作用 | 来源 | 可用程度 |
|---|---|---|---|
| `paper-deep-analyse` | 对论文做逐段精读、论证链重建、实验/代码审计、相关工作发散，并生成 HTML 深度报告。 | 自有维护版本 | 可用；已完成 A-F 优化（单一阈值源、合并 references、修脚本 bug、阶段化工作流、解耦 subagent、SKILL.md 减负）。当前优化副本在 `doing/paper-deep-analyse/`，比正式目录新（2026-07-17），尚未替换回去。 |
| `paper-close-reading` | 带注释的论文逐段双语精读。一边读一边分析——每段先给中文翻译，再给即时分析（这段在论证什么、怎么连接前段、有没有问题），疑问有 ID 追踪并在被回答时显式标记呼应。代码对照放文末附录，图表从 MinerU 解析结果嵌入。 | 自有维护版本 | 可用；已通过 3 篇论文测试（Aurora CVPR2025 有代码 / MacTok CVPR2026 无代码 / DeCo CVPR2026 有代码+Table 全重建）。3 个 reference case 在 `references/example-cases/`。 |
| `sim-agent-research` | 调研仿真软件的 Agent 化生态，包括接口、MCP、Skill、论文、接入难度和可用性复核。 | 自有维护版本 | 较可用；适合系统性调研，但执行成本较高，依赖联网检索质量。 |
| `agent-trajectory-analysis` | 分析 Agent 实验轨迹日志，按阶段复盘工具调用、关键结果、失败点和改进方向。 | 自有维护版本 | 可用；偏分析模板型，适合 JSON/JSONL 轨迹复盘。 |
| `workspace-bootstrap` | 快速创建或整理开发、科研、混合型工作空间，生成项目级 `AGENTS.md`、标准目录和可持久化任务状态系统。 | 自有维护版本 | 草稿可用；当前为 0.4.1 测试版，已完成 `testing/PaperReadingProject` 现有项目、空科研 workspace 和空开发 workspace 生成测试；默认生成中文 `AGENTS.md`/README/任务文档，重点强化 `.gitignore`、Do Not Touch 边界、任务真源复用、嵌套 AGENTS 和空项目命令诚实性。 |
| `research-progress` | 中文版「科研进展 / 工作进展」写作助手：把碎片化实验记录 / 周工作流水整理成结构完整、数据驱动、低 AI 味的进展文档。覆盖探索性实验小结、科研月报（导师/委员会）、文献分析、综合 Benchmark 报告、工作周报、项目进展汇报六类。 | 自有维护版本（科研写法借鉴 `E:\WSL and SSH remote download\geo_project` 高质量范文 + LobeHub `progress-report` 结构；周报写法借鉴现有进展类 Skill 与成熟周报 Prompt） | 可用（v0.2.0）；零外部依赖，纯提示词 + 模板驱动。已实测：周报删除「能力成长」节、下周计划为纯任务条目（无周次/可交付物/数字）、本周进展支持数据统计密集型子节、价值按科研/产业场景分类。待补：HTML/Word 导出。 |
| `xhs-knowledge-skill` | xhs-knowledge：把小红书收藏页笔记批量采集并整理成可直接拖入 Obsidian / Typora / VS Code / Logseq / Joplin 的结构化 MD 文档。支持图文 + 视频笔记（视频不下载，但 MD 保留源链接）；图片下载到本地并以标准 Markdown 语法引用；4 类模板（paper / skill / project / blog）由子代理读图 OCR 后分类渲染。 | 自有维护版本（`chrome_launcher.py` / `cdp_publish.py` / `feed_explorer.py` 衍生自 `Angin/Post-to-xhs`；业务脚本 export_collection / fetch_note_detail / download_images / render_markdown / transcode_for_ocr 为本仓库自研）。SKILL.md frontmatter `metadata.source` 自述为「本仓库自研（基于 Angin/Post-to-xhs CDP 流程裁剪）」。 | 较可用；已在多轮 retest（v3/v4/v5 + `retest_2026-08-09`）中验证导出、详情抓取、图片下载、OCR 转码、4 类渲染均工作。**风控风险**：自动化抓取可能被限流/封号，建议只用测试号、慢节奏（≥1.5s/条）；视频不下载（sign 时效），评论不抓。需 Python 3.10+、Chrome、CDP 9222；可选 `python-magic-bin`（Windows fallback）。 |

### 深度改造

#### ResearchVault 系列（同一来源，7 个 Skill + 共享 templates/tools）

来源：[cheneternity/Zotero-Analytical-Workflow-Skills](https://github.com/cheneternity/Zotero-Analytical-Workflow-Skills)，上游 HEAD `6b3202c`（2026-09-30，2026-12-13 核对未变），752 stars / 52 forks。**License：上游仓库没有 LICENSE 文件**，README 也未声明许可，按「未声明许可」处理：可用于本地个人使用，二次分发前需向作者确认。

**它是什么**：一套「Zotero → MinerU 全文 → 精读笔记 → 跨论文知识层 → 文献检索」的完整流水线，由一个编排 Skill 串起 6 个专职 Skill。上游约定固定 Vault 布局（`01knowledge/02vault/03fulltext/模板`），本仓库已本地化为 `知识库/论文笔记/论文全文/模板`（见下「适配要点」）。身份主键固定为 `zotero_key`（父条目）+ `pdf_key`（PDF 附件），标题只用于人工核对。

因为带本地化改动，这 7 个 Skill 自 2026-12-13 起从 `other-Skills/` 迁到 `my-Skills/` 继续追踪；`~/.zcode/skills/` 下对应的 7 个 junction 已同步重指。

| Skill | 作用 | 可用程度 |
|---|---|---|
| `research-vault-ingest-orchestrator` | 单篇论文导入的**控制面**：状态检查 → Zotero 身份 → 全文门 → 笔记门 → 成对校验 → 知识决策 → 最终校验 → 追加日志。按最小动作决策表判断 `ALREADY_COMPLETE` / 只补全文 / 只补笔记 / 只做知识决策。 | 外部可用；纯编排，不含工具代码。带 5 个 reference（pipeline / ingest-gates / validation-contract / workflow-states / system-architecture）。 |
| `research-vault-knowledge-maintainer` | 维护跨论文知识层：主题 / 概念 / 方法 / 关系 / 争议 / 综合 六类页，冻结 schema、claim/gap sidecar、页面创建门、覆盖率账本。 | 外部可用；是本包里**约束最重**的一个（17217 B SKILL.md + 2 reference + 1 个可跑校验器）。强约束「Knowledge 页不能自己当证据」「禁止 phantom note」。 |
| `research-vault-literature-retrieval` | 文献问答的默认检索路径：**先笔记、后定向全文、最后才回 PDF 验证**；`基于当前 ResearchVault 项目文件检索` 触发严格模式；综述型问题有 paper-level 候选池状态机（最低 15 篇 / 默认 20 篇）。 | 外部可用；逻辑最完整的一个。含 5 个逻辑测试用例，可直接当验收标准。 |
| `zotero-data-fetcher` | 取一篇 Zotero 条目的元数据 / 附件 / 标注 / 全文缓存；优先 Zotero connector，无 connector 时回退 `tools/zotero_readonly_fetch.py`。 | 外部可用；回退脚本用 SQLite `mode=ro` + `PRAGMA query_only`，**只读**，本机实测可跑（Zotero 开着时 DB 被锁属预期的保护行为，不是缺陷）。 |
| `zotero-analytical-writer` | 写单篇精读笔记；vault 自有精读模板为结构权威（本机为融合版 `模板/论文精读模板.md`），bundled fallback 章节序仅在该模板缺失时生效。新笔记只写 `论文笔记/<collection>/<paper>.md`。 | 外部可用；本地化后章节序冲突已消解，7 个结构化字段支持 frontmatter 或 Dataview 内联两种位置。 |
| `zotero-fulltext-archiver` | 把 PDF 转成 `论文全文/<collection>/<zotero_key>.md`，图片归到同目录 `images/<zotero_key>/`，记 PDF 的 SHA-256。后端无关设计，本机用 `tools/run_pymupdf_markdown.py`（pymupdf4llm）。 | 外部可用；**本机全量实测通过**（20 页 / 34 图 / 0 缺失 / `page_mapping: direct`），MinerU 不再是硬依赖；机翻源 PDF 会被 `source_warning` 标记并禁止作为原文证据层。 |
| `zotero-collection-manager` | 批量 / 小批量调度器，带状态模型（`COMPLETE` / `PARTIAL_FULLTEXT_MISSING` / `PARTIAL_NOTE_MISSING` / `IMAGES_INVALID` / `PDF_NOT_FOUND` / `MINERU_FAILED` / `KEY_CONFLICT` / `PERMANENTLY_IGNORED`）。 | 外部可用；与 orchestrator 共用同一套身份与增量规则。 |

**入库形态**：7 个 Skill 本体在 `my-Skills/<name>/`，共用的 `templates/`（论文精读模板 + 6 个知识库模板）、`tools/`（ResearchVault 的 6 个 Python 工具）、`config.example.toml` 在**仓库根**，因为 Skill 正文用 `../../templates/`、`tools/xxx.py` 引用它们。

**入库时的适配改动**：

- `tools/check_environment.py` 查找知识层校验器的路径随目录调整为 `my-Skills/research-vault-knowledge-maintainer/scripts/...`。
- 剥离了 `tests/test_portability.py`（274 行）与 `tools/check_retrieval_sync.py`：两者都断言上游 `skills/` 目录结构，扁平入库后必然 ImportError / 断言失败；它们属于上游 CI 与 release 同步资产，不是 Skill 运行所需。
- 其余剥离：`.github/`、`INSTALL.md`、`README.md`（上游安装与宣传说明）、`config.example.toml` 之外的配置样例、`.gitignore`。
- `.gitignore` 增补 `config.toml` 与 `.venv/`：`init_vault.py` 会生成含本机绝对路径的 `config.toml`，不能提交。

**适配要点（2026-10-03 已完成本地化 local-1.0，详见 [docs/localize-researchvault-2026-10-03.md](docs/localize-researchvault-2026-10-03.md)）**：

用户选定方案 B：**改造 Skill 适配自有 vault**（`E:\DocumentMark\笔记一号`），不迁移 vault 目录。已完成的本地化：

- **目录映射**：`01knowledge→知识库`、`02vault→论文笔记`（现有 2 篇笔记原地不动）、`03fulltext→论文全文`（已入 vault `.gitignore`）、`模板→模板`。Skill 正文 + 4 个 Python 工具共 74 处重映射，改后零残留。
- **逃逸路径绝对化**：skill 以 Junction 挂载到 `C:\Users\funnyWang\.zcode\skills\` 后 `../../templates/`、`tools/` 无法相对解析，5 处改为 `D:/SkillsStorege/...` 绝对路径。
- **章节序冲突消解**：writer 的强制章节序改为仅 bundled fallback 生效；vault 自有模板为结构权威。vault 侧新增融合模板 `模板/论文精读模板.md`（用户 Zotero笔记模板 的正文骨架 + 10 个内联字段 + 上游模板的方法分析/数据来源/结论引用配对 + `zotero_key`/`pdf_key`/`fulltext_path` 身份字段）。
- **转换后端落地**：MinerU 未安装不再阻塞——新增 `tools/run_pymupdf_markdown.py`（pymupdf4llm 1.28.2，无网络无 GPU，逐页 `<!-- page N -->` 标记 → `page_mapping: direct`，图片抽取核验，SHA-256 溯源，机翻源 PDF 检测）。实测 20 页论文 `PYMUPDF_COMPLETED_CLEAN`、34 图 0 缺失。
- **验证**：`check_environment.py` 真实 vault 配置下 `PASS (0 failures)`；两个 validator 对真实 vault 全 PASS。2026-12-13 迁入 `my-Skills/` 后复测结果相同。
- **遗留**：MPSI 的 Zotero 附件是 GPT-Academic 机翻版且原文件已不在存储目录，需从 arXiv 补回英文原版后才能做正式全文归档；上游更新需按 docs 文件的改动清单重新移植。

#### autoresearch

| Skill | 作用 | 来源 | 可用程度 |
|---|---|---|---|
| `autoresearch` | 自主实验研究循环：agent 反复「改一个变量 → commit → 跑 → 读指标 → keep/discard → advance/reset」，直到预算耗尽或达标。适用于有单一自动指标、可自动运行、可 git 版本化的多轮优化任务（模型评测、仿真调参、超参/架构搜索）。 | 本地 SKILL.md 泛化自 [karpathy/autoresearch](https://github.com/karpathy/autoresearch)（上游 HEAD `228791f`，2026-12-13 核对未变，无 LICENSE）。2026-07-24 入库时引用源为 [letsgetai/agent-skills](https://github.com/letsgetai/agent-skills)，但该仓库 GitHub 当前仍返回 404，作者与 License 无法核验；上游血缘以 `karpathy/autoresearch` 为准。 | 外部可用（未实测）；要求项目内有可自动测量的单一指标和可 git 化的代码。**已本地化（local-0.2.0）**：删除 `experiment-hygiene`、`eval-harness` 等缺失配套 skill 引用，并补 `results/` git 口径、中断恢复协议、baseline 抓取验证、平台执行说明；修改记录见 `my-Skills/autoresearch/LOCAL-EDIT.md`。 |

## 安装目录 `other-Skills/`（不追踪）

下载来的他人 Skill 完整放在这里，供本机各 agent 直接指向。

- 一个条目一个 Skill，`SKILL.md` 在条目根目录，内容与上游逐字节一致（不剥离、不改换行符）。
- 安装和更新只用 `tools/install_skill.py`：`python tools/install_skill.py <owner/repo> [--path <子目录>] [--name <目录名>]`。加 `--from <本地克隆>` 可离线安装，加 `--dry-run` 只看会装哪个 commit。脚本会保留条目里的 `tmp/` 和 `.env` 本地运行时状态，并在替换掉 `node_modules` 时提示重装依赖。
- 不要手工改条目，更新是整体覆盖。
- 新下载的 Skill 默认只放进安装目录，不自动链接到 harness。

### 本机挂载拓扑（2026-12-13 核验，`C:\Users\funnyWang\`，仓库 `D:\SkillsStorege\`）

指向**本仓库**的条目都是链接：除 `~/.zcode/skills/xhs-knowledge`、`~/.zcode/skills/xiaohongshu-skills` 和 `~/.codex/skills/video-shotcraft` 是符号链接外，其余都是 Junction。链接指向的条目在仓库里原地更新，所有 harness 即时生效。

| harness skills 目录 | 指向本仓库 | 构成 |
|---|---|---|
| `~/.zcode/skills` | 31 | 9 个指向 `my-Skills/`：`research-vault-*` 3 个、`zotero-*` 4 个、`sim-agent-research`、`xhs-knowledge`（→ `xhs-knowledge-skill`）。22 个指向 `other-Skills/`：`anatomy`、`hv-analysis`、`khazix-writer`、`neat-freak`、`ppt-master`、`storage-analyzer`、`web-design-engineer`、`web-video-presentation`、`xiaohongshu-skills`，加上文 13 个新 skill。目录里没有实体目录。 |
| `~/.codex/skills` | 29 | 4 个指向 `my-Skills/`：`agent-trajectory-analysis`、`paper-close-reading`、`sim-agent-research`、`workspace-bootstrap`。25 个指向 `other-Skills/`：`aihot`、`anatomy`、`beautiful-article`、`gpt-image-2`、`hv-analysis`、`khazix-writer`、`neat-freak`、`ppt-master`、`storage-analyzer`、`video-shotcraft`、`web-design-engineer`、`web-video-presentation`，加 13 个新 skill。 |
| `~/.cc-switch/skills` | 9 | 8 个指向 `other-Skills/`（`gpt-image-2`、`hv-analysis`、`kb-retriever`、`khazix-writer`、`neat-freak`、`ppt-master`、`web-design-engineer`、`web-video-presentation`），`sim-agent-research` 指向 `my-Skills/`。 |
| `~/.claude/skills` | 13 | 13 个新 skill 直接指向 `other-Skills/`。原有的 `neat-freak`、`ppt-master`、`web-design-engineer`、`web-video-presentation` 是 cc-switch 建的符号链接，经 `~/.cc-switch/skills/` 间接指到仓库，读到的 `SKILL.md` 与仓库逐字节一致。 |
| `~/.minimax/skills` | 14 | `anatomy` 加 13 个新 skill，目录里只有这些。 |
| `~/.codebuddy/skills`、`~/.lingma/skills`、`~/.reasonix/skills`、`~/.trae-cn/skills` | 各 13 | 只有 13 个新 skill。 |

13 个新 skill 指 2026-12-13 安装的 `figure-studio`、`motion-showreel`、`teardown`、`in-your-own-words`、`reframe`、`sharpen`、`bro`、`correct`、`tdd`、`grilling`、`handoff`、`retro`、`writing-for-agents`，共 8 个目录 × 13 = 104 个 Junction。

安装目录 27 个条目里，`aihot`、`beautiful-article`、`gpt-image-2`、`video-shotcraft` 只挂在 Codex，`kb-retriever` 只挂在 cc-switch，ZCode 看不到这 5 个；`my-Skills/` 里 `autoresearch`、`paper-deep-analyse`、`research-progress` 没有挂到任何 harness。这两处是 2026-12-13 之前就有的状态，本次没有改动。

没有挂载的目录：

- 应用自己管理的 skill 目录不动：`~/.workbuddy/skills-marketplace/skills/`（WorkBuddy skill 商店）、`~/.workbuddy/skills/`、`~/.qoderworkcn/skills/`、`~/.hub/skills/`、`~/.deepseek/skills/`。其中有与本仓库同名的条目（WorkBuddy 商店里的 `aihot`、`khazix-writer`、`autoresearch`、`handoff`、`tdd`，Qoder 里的 `handoff`），它们由各应用的更新机制管理，改成链接后会不会被应用覆盖或弄坏商店状态没有验证过，所以保持原样。
- `~/.gemini/skills/`、`~/.config/opencode/skills/`、`~/.hermes/skills/` 存在但是空的，没有挂载。
- `~/.agents/skills/` 是另一批 skill（`json-canvas`、`obsidian-bases`、`pixel-art` 等）的实体目录。ZCode 会同时读它和 `~/.zcode/skills`（`json-canvas`、`obsidian-bases` 因此各出现两次），再往里放指向本仓库的链接会让同一个 skill 出现两次，所以不放。

操作注意：

- Junction 按路径解析。安装目录或 `my-Skills/` 里的条目改名、移动后，这些链接会静默失效，动手前按 [AGENTS.md](AGENTS.md) 的清单检查。
- 删除链接只用 `[System.IO.Directory]::Delete('<链接路径>')`。对 Junction 用 `Remove-Item -Recurse` 或 `rm -rf` 会删到仓库里的本体。
- 2026-12-13 被替换掉的实体副本备份在 `C:\Users\funnyWang\skills-backup-2026-12-13\`（84 MB，含操作计划与日志）。确认新版用着没问题后可以整个删除。

`docs/sync-harness-installs-2026-09-19.md` 记录的是另一台机器（`C:\Users\c\`）的拓扑，其结论不适用于本机，以本节为准。本次改动见 [docs/sync-harness-repoint-2026-12-13.md](docs/sync-harness-repoint-2026-12-13.md) 与 [docs/sync-harness-mount-new-skills-2026-12-13.md](docs/sync-harness-mount-new-skills-2026-12-13.md)。

## 他人 Skill 登记表

每条登记四项：**名字、链接、功能、下载方式**，另附已装的 commit。链接指向安装时的那个 commit，可精确回溯。

下载方式里 `install` 是 `python tools/install_skill.py` 的简写，例如 `install wheresryan22/anatomy` 即 `python tools/install_skill.py wheresryan22/anatomy`。要钉住某个版本加 `--ref <tag或commit>`。

### 已安装（29 个，2026-12-14）

登记表是库内已收录的他人 Skill 全集；每台机器的安装目录里实际有哪些条目，以该机器的安装目录为准。

写作与研究

| 名字 | 链接 | 功能 | 下载方式 | 已装 |
|---|---|---|---|---|
| `hv-analysis` | [khazix-skills/hv-analysis](https://github.com/KKKKhazix/khazix-skills/tree/d7d6b2b20e6372e9be012d57897b7113d49b4f96/hv-analysis) | 横纵分析法深度研究：纵向追踪从诞生到当下的历程，横向在当前时点与竞品逐一对比，产出 PDF 报告与 Markdown 源。须联网取证。 | `install KKKKhazix/khazix-skills --path hv-analysis` | `d7d6b2b` · 2026-12-09 |
| `khazix-writer` | [khazix-skills/khazix-writer](https://github.com/KKKKhazix/khazix-skills/tree/d7d6b2b20e6372e9be012d57897b7113d49b4f96/khazix-writer) | 按“数字生命卡兹克”公众号风格写长文、续写、按素材出稿。风格强，不适合通用写作。 | `install KKKKhazix/khazix-skills --path khazix-writer` | `d7d6b2b` · 2026-12-09 |
| `aihot` | [khazix-skills/aihot](https://github.com/KKKKhazix/khazix-skills/tree/d7d6b2b20e6372e9be012d57897b7113d49b4f96/aihot) | 查询 AI HOT 中文 AI 资讯、日报、精选条目和关键词动态。依赖 `aihot.virxact.com` 公共 v1 API。 | `install KKKKhazix/khazix-skills --path aihot` | v2.0.0 · `d7d6b2b` |
| `neat-freak` | [khazix-skills/neat-freak](https://github.com/KKKKhazix/khazix-skills/tree/d7d6b2b20e6372e9be012d57897b7113d49b4f96/neat-freak) | 会话收尾时对项目文档、规则文件（CLAUDE.md/AGENTS.md）与 agent 记忆做对齐清理，让下次会话从一个准确的现状出发。 | `install KKKKhazix/khazix-skills --path neat-freak` | v4.0.0 · `d7d6b2b` |
| `kb-retriever` | [garden-skills/kb-retriever](https://github.com/ConardLi/garden-skills/tree/9830193567905aa7102716c6b38c0702949c974d/skills/kb-retriever) | 本地知识库渐进式检索与问答，支持 PDF/Excel 等文件处理规则。效果依赖手工维护的分层索引质量。 | `install ConardLi/garden-skills --path skills/kb-retriever` | v1.0.2 · `9830193` |

图示与可视化

| 名字 | 链接 | 功能 | 下载方式 | 已装 |
|---|---|---|---|---|
| `figure-studio` | [garden-skills/figure-studio](https://github.com/ConardLi/garden-skills/tree/9830193567905aa7102716c6b38c0702949c974d/skills/figure-studio) | 用代码画图：一份结构文件出三种交付物——可点击探索的单文件 HTML、按期刊栏宽/幻灯片/小红书排版的出版图（SVG/PDF/PNG）、连线可编辑的 PPTX/draw.io/Excalidraw。覆盖架构图、时序图、ER 图、状态机、论文方法图、多子图、技术路线图等，17 种画风。不用于统计图表和照片级插画。 | `install ConardLi/garden-skills --path skills/figure-studio` | v0.1.0 · `9830193` |
| `anatomy` | [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy/tree/1482e8469b0a9e0d8cc18ea2740a01423d29ae80) | 把技术概念做成“真实仪器”般的交互式等轴测 SVG 插图：几十个小实体零件、四色调明暗、正确遮挡顺序、带实时读数的卡片与缓动动效；可在同一相机内叠加 WebGL 着色器，支持导出 A4/Letter PDF。 | `install wheresryan22/anatomy` | 1.1.0 · `1482e84` |
| `teardown` | [elvarofficial/teardown](https://github.com/elvarofficial/teardown/tree/a91262ac1109051e014662d42ecb0b7bc1f113b1) | 把真实机械（发动机、起落架、步行机构、齿轮泵等）做成可拆解的交互式 3D 模拟器，输出单文件离线 HTML；同一个模型可逐帧录成 60 fps 视频并配程序化谱曲。 | `install elvarofficial/teardown` | 1.0.0 · `a91262a` |
| `web-design-engineer` | [garden-skills/web-design-engineer](https://github.com/ConardLi/garden-skills/tree/9830193567905aa7102716c6b38c0702949c974d/skills/web-design-engineer) | 生成高质量网页、仪表盘、原型、交互演示和数据可视化。 | `install ConardLi/garden-skills --path skills/web-design-engineer` | v1.3.1 · `9830193` |
| `gpt-image-2` | [garden-skills/gpt-image-2](https://github.com/ConardLi/garden-skills/tree/9830193567905aa7102716c6b38c0702949c974d/skills/gpt-image-2) | 面向 GPT Image 2 的图像生成/编辑提示与本地调用工作流； Garden 本地模式、托管宿主原生生图、纯提示词三种运行环境。 | `install ConardLi/garden-skills --path skills/gpt-image-2` | v1.0.5 · `9830193` |
| `beautiful-article` | [garden-skills/beautiful-article](https://github.com/ConardLi/garden-skills/tree/9830193567905aa7102716c6b38c0702949c974d/skills/beautiful-article) | 把 URL/PDF/DOCX/Markdown/纯文本素材编辑设计成可离线分享的单文件 HTML 网页文章。流程含多次确认，适合长文网页化。 | `install ConardLi/garden-skills --path skills/beautiful-article` | v0.1.1 · `9830193` |
| `diagram-design` | [diagram-design/skills/diagram-design](https://github.com/cathrynlavery/diagram-design/tree/049fc8b58d4063bf6727c540805edfcf9fe1ad44/skills/diagram-design) | 编辑级图表设计：45 类图（架构/架构增量/流程/时序/状态机/ER/时间线/泳道/象限/雷达/树图/热力/桑基/鱼骨/Wardley/组织结构/用户旅程/DB schema 等），输出自包含 HTML+SVG，支持品牌样式定制、`.drawio`/Mermaid/`.excalidraw`/PlantUML 导入与 PNG/SVG 导出。 | `install cathrynlavery/diagram-design --path skills/diagram-design` | `049fc8b` · 2026-12-13 |
| `lieflat-charts` | [lieflat-charts](https://github.com/larashero3-dotcom/lieflat-charts/tree/4b4e75bde11cbef44263de769f3705db54bbb277) | 模板驱动的数据可视化（默认）、HTML/PDF 演示与整页 HTML 报告三模式生成；Lupi/Glance/Basics/Maps/Interactive 图库 + Mono 保底与三套彩色预设，中英双语报告模板。**仅非商业许可**。 | `install larashero3-dotcom/lieflat-charts` | `4b4e75b` · 2026-11-12 |

演示与视频

| 名字 | 链接 | 功能 | 下载方式 | 已装 |
|---|---|---|---|---|
| `ppt-master` | [ppt-master/skills/ppt-master](https://github.com/hugohe3/ppt-master/tree/b2b44dfd7e3b2ac1b62cd722aec4236e9d4b8e4c/skills/ppt-master) | 多角色协作式 PPT 生成系统：把 PDF/DOCX/URL/Markdown 转为可编辑 PPTX，支持页面视觉重建、品牌/样式/版式工作区、原生 PPTX 模板填充与成品增强，可加旁白/动画并输出自述视频。 | `install hugohe3/ppt-master --path skills/ppt-master` | v8.3.0 · `b2b44df` |
| `web-video-presentation` | [garden-skills/web-video-presentation](https://github.com/ConardLi/garden-skills/tree/9830193567905aa7102716c6b38c0702949c974d/skills/web-video-presentation) | 把文章/口播稿做成点击驱动的 16:9 网页演示，可选合成口播音频，适合录屏视频。 | `install ConardLi/garden-skills --path skills/web-video-presentation` | v1.2.3 · `9830193` |
| `motion-showreel` | [garden-skills/motion-showreel](https://github.com/ConardLi/garden-skills/tree/9830193567905aa7102716c6b38c0702949c974d/skills/motion-showreel) | 用代码制作图形、文字或界面动画视频，输出 MP4 和可编辑源码，最长 20 分钟；支持 TTS 口播（含 MiniMax）。适合动效作品集、片头、动态排版、讲解视频。 | `install ConardLi/garden-skills --path skills/motion-showreel` | v0.2.1 · `9830193` |
| `video-shotcraft` | [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft/tree/904cc60a5948149c203b9368ac9e162433e880f4) | 用镜头配方卡、Remotion、真实页面截图、2.5D 运镜和卡点音频制作电影感产品/宣传视频。 | `install Vincentwei1021/video-shotcraft` | `904cc60` · 2026-12-12 |

工程流程 — pstack（Cursor 团队 Lauren Tan）

| 名字 | 链接 | 功能 | 下载方式 | 已装 |
|---|---|---|---|---|
| `in-your-own-words` | [plugins/pstack/in-your-own-words](https://github.com/cursor/plugins/tree/67f6abcbeaa4b549c30f7fd7074424b3f747dcab/pstack/skills/in-your-own-words) | 让 agent 先用自己的话复述它理解的目标和问题，再开工。 | `install cursor/plugins --path pstack/skills/in-your-own-words` | `67f6abc` · 2026-12-13 |
| `reframe` | [plugins/pstack/reframe](https://github.com/cursor/plugins/tree/67f6abcbeaa4b549c30f7fd7074424b3f747dcab/pstack/skills/reframe) | 教你所用领域的专业术语（8~12 个，各配一个真实项目链接），借鉴 2~3 个邻近领域的解法，再用新词重写你的描述。需联网核验链接。 | `install cursor/plugins --path pstack/skills/reframe` | 同上 |
| `sharpen` | [plugins/pstack/sharpen](https://github.com/cursor/plugins/tree/67f6abcbeaa4b549c30f7fd7074424b3f747dcab/pstack/skills/sharpen) | 把任务改得更深而不是更大，然后重写提示词。 | `install cursor/plugins --path pstack/skills/sharpen` | 同上 |
| `bro` | [plugins/pstack/bro](https://github.com/cursor/plugins/tree/67f6abcbeaa4b549c30f7fd7074424b3f747dcab/pstack/skills/bro) | 把上一条回复用人话重说一遍，去术语。 | `install cursor/plugins --path pstack/skills/bro` | 同上 |
| `correct` | [plugins/pstack/correct](https://github.com/cursor/plugins/tree/67f6abcbeaa4b549c30f7fd7074424b3f747dcab/pstack/skills/correct) | 找出 agent 在本仓库反复犯的错，按架构 → 类型 → lint → 测试 → 文档的顺序让每一类不可能再犯，并证明每道检查确实能在过去的真实错误上失败。 | `install cursor/plugins --path pstack/skills/correct` | 同上 |
| `tdd` | [plugins/pstack/tdd](https://github.com/cursor/plugins/tree/67f6abcbeaa4b549c30f7fd7074424b3f747dcab/pstack/skills/tdd) | 修 bug 时先写会失败的回归测试再改实现；测试路径不划算时不硬凑测试，改用最接近的可执行检查。 | `install cursor/plugins --path pstack/skills/tdd` | 同上 |

工程流程 — mattpocock

| 名字 | 链接 | 功能 | 下载方式 | 已装 |
|---|---|---|---|---|
| `grilling` | [skills/grilling](https://github.com/mattpocock/skills/tree/8497ce434abe59d36dc159ef47d46b4f89912c4f/skills/productivity/grilling) | 盘问一个计划或决策：按轮次问完当前所有能问的问题，每题附推荐答案；事实自己查，决策留给用户，问完再动手。 | `install mattpocock/skills --path skills/productivity/grilling` | `8497ce4` · 2026-12-12 |
| `handoff` | [skills/handoff](https://github.com/mattpocock/skills/tree/8497ce434abe59d36dc159ef47d46b4f89912c4f/skills/productivity/handoff) | 把当前对话压缩成交接文档，写到系统临时目录（不进工作区），供下一个 agent 接手。 | `install mattpocock/skills --path skills/productivity/handoff` | 同上 |
| `retro` | [skills/retro](https://github.com/mattpocock/skills/tree/8497ce434abe59d36dc159ef47d46b4f89912c4f/skills/engineering/retro) | 对一次编码会话做复盘，从导航、自动检查、编码规范、全局 AGENTS.md、工具成本、无效指令、信息获取七个维度提出环境改进。 | `install mattpocock/skills --path skills/engineering/retro` | 同上 |
| `writing-for-agents` | [skills/writing-for-agents](https://github.com/mattpocock/skills/tree/8497ce434abe59d36dc159ef47d46b4f89912c4f/skills/productivity/writing-for-agents) | 面向 agent 的文档写法参考；`retro` 会调用它。 | `install mattpocock/skills --path skills/productivity/writing-for-agents` | 同上 |

系统与平台

| 名字 | 链接 | 功能 | 下载方式 | 已装 |
|---|---|---|---|---|
| `storage-analyzer` | [khazix-skills/storage-analyzer](https://github.com/KKKKhazix/khazix-skills/tree/d7d6b2b20e6372e9be012d57897b7113d49b4f96/storage-analyzer) | macOS / Windows / Linux 只读存储扫描，生成可操作的 HTML 清理报告。扫描全程只读；涉及删除时需人工确认。 | `install KKKKhazix/khazix-skills --path storage-analyzer` | `d7d6b2b` · 2026-12-09 |
| `xiaohongshu-skills` | [XiaohongshuSkills](https://github.com/white0dew/XiaohongshuSkills/tree/b1878cd94b277686ea5fd19279491aff381e4a5a) | 小红书图文/视频自动发布 + 内容检索与互动（搜索、评论、点赞收藏、数据看板），基于 Chrome DevTools Protocol。frontmatter 里的 name 是 `RedBookSkills`，目录沿用 `xiaohongshu-skills`。 | `install white0dew/XiaohongshuSkills --name xiaohongshu-skills` | `b1878cd` · 2026-12-12 |

使用注意：

- **xiaohongshu-skills 平台风控风险高**：建议只用测试号、小流量、人工复核标题/正文/素材后再发布；上游仅在 Windows + Python 3.10+ + Chrome 上验证过。
- **teardown** 首次使用需在条目里执行 `npm install && npx playwright install chromium`（Node ≥ 20）；录视频需 `ffmpeg`，配乐需 Python 3。更新条目后要重跑 `npm install`。
- **anatomy** 零依赖，只用 Node 内置模块，要求 Node ≥ 20.10；自检与导 PDF 用到 Chrome/Chromium。完整副本含上游提交的示例页面与 PDF。
- **video-shotcraft** 上游有一个符号链接 `workbench/demosrc`，Windows 上存成了含目标路径的普通文件（与 git 在未开启符号链接时的行为一致）。依赖 Node/Remotion/浏览器，音频授权见 `assets/audio/ATTRIBUTION.md`。
- **ppt-master** 体量最大（13,263 个文件 / 43.6 MB，v8.3.0）。v5 起是路由式架构：`SKILL.md` 只做入口，主流程在 `workflows/routing.md`，`scripts/attribution_guard.py` 是硬门禁。
- **diagram-design** 首次生成会先过 style guide onboarding gate（建立品牌样式档），属设计行为；导入/导出脚本依赖本机 Python。
- **lieflat-charts** 是 PolyForm Noncommercial 1.0.0（仅非商业），商用需先获授权；纯 SVG 图可离线，用 Chart.js/ECharts/在线字体的图需联网（CDN）。
- **pstack** 的 skill 都带 `disable-model-invocation: true`，只在显式调用时运行，并围绕 Cursor 的多模型工作流设计；在其他 harness 里用到多模型步骤时按可用的模型自行替代。

### 来源说明

stars 数取自 2026-12-13 至 2026-12-28 的 GitHub API 返回值。官方安装命令摘自各上游 README，本仓库没有逐一执行；本仓库实际使用并验证过的是上表的 `install` 命令。

| 上游 | 许可 | 规模 | 官方安装命令 | 说明 |
|---|---|---|---|---|
| [mattpocock/skills](https://github.com/mattpocock/skills) | MIT | 345.8k stars，40 个 skill | `npx skills@latest add mattpocock/skills -a <agent>` | skill 之间交叉引用较多（`codebase-design`、`setup-matt-pocock-skills` 等）；本表只装了能独立使用的。 |
| [cursor/plugins](https://github.com/cursor/plugins) 的 [pstack](https://github.com/cursor/plugins/tree/main/pstack) | MIT（Lauren Tan） | 整仓 23.7k stars；pstack 0.15.51，60 个 skill | Cursor：`/add-plugin pstack`；Claude Code：`/plugin marketplace add cursor/plugins` 后 `/plugin install pstack@cursor-plugins` | 以 `/poteto-mode` 为入口的整套工程流程，偏 Cursor 与多模型评审。 |
| [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills) | MIT | 16.6k stars，7 个 skill | `npx skills add ConardLi/garden-skills [-s <skill>] [-a <agent>]` | 全部 7 个都已安装。 |
| [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills) | MIT | 23.7k stars，7 个 skill | Claude Code：`/plugin marketplace add KKKKhazix/khazix-skills` 后 `/plugin install khazix-skills@khazix-skills` | 装了 5 个，另 2 个见「评估后未安装」。 |
| [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | MIT | 87.3k stars（2026-12-28） | — | 真实 Skill 在 `skills/ppt-master/` 子目录。 |
| [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | Apache-2.0 | 26.7k stars | `npx skills add Vincentwei1021/video-shotcraft` | 仓库根即 Skill。 |
| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | MIT | 31.3k stars | — | 仓库根即 Skill。 |
| [elvarofficial/teardown](https://github.com/elvarofficial/teardown) | MIT | 5.1k stars | `npx skills add elvarofficial/teardown -g -a claude-code` | 仓库根即 Skill；运行时、逐帧捕获、音效引擎与评审规则来自 [whaleyxbt/claude-motion](https://github.com/whaleyxbt/claude-motion)（MIT）。 |
| [white0dew/XiaohongshuSkills](https://github.com/white0dew/XiaohongshuSkills) | MIT | 3.7k stars | — | 仓库根即 Skill；`SKILL.md` 里 `metadata.source=Angiin/Post-to-xhs`，与仓库名不一致，以 GitHub 仓库为准。 |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | MIT | 81.9k stars（2026-12-14） | — | 真实 Skill 在 `skills/diagram-design/` 子目录；官网 <https://diagramdesign.dev>。 |
| [larashero3-dotcom/lieflat-charts](https://github.com/larashero3-dotcom/lieflat-charts) | **PolyForm Noncommercial 1.0.0**（仅非商业） | 7.1k stars（2026-12-14） | — | 仓库根即 Skill；moxt.ai 出品（作者署名「躺在废墟里」）。 |

### 评估后未安装

这些 skill 读过正文、做过去重后决定不装。登记在此避免重复评估；要装的话用给出的命令，并在上方「已安装」表补一行。

| 名字 | 链接 | 功能 | 未安装原因 | 下载方式 |
|---|---|---|---|---|
| `no-prose` | [pstack](https://github.com/cursor/plugins/tree/67f6abcbeaa4b549c30f7fd7074424b3f747dcab/pstack/skills/no-prose) | 审计面向 agent 的文字：能用代码/类型/lint/测试替换的规则就替换，剩余文字用盲测消融裁剪。 | **约束过重**。第 3 步盲测消融要求 3 种条件 × 3 次隔离重复、审计原始 transcript、再用另一家厂商的模型盲评，个人使用成本过高；还依赖 `poteto-mode` 的 eval playbook。前两步的实用部分已由 `correct` 覆盖。 | `install cursor/plugins --path pstack/skills/no-prose` |
| `create-verification-skill` | [pstack](https://github.com/cursor/plugins/tree/67f6abcbeaa4b549c30f7fd7074424b3f747dcab/pstack/skills/create-verification-skill) | 为项目生成一个“像用户一样驱动真实应用并取证”的本地验证 skill。 | 写死 `.cursor/skills/verify-<app>/` 路径，并依赖同系列的 `/maintain-verification-skill`；本机已有官方 browser-use 插件的 `web-gui-tester` 覆盖同类需求。 | `install cursor/plugins --path pstack/skills/create-verification-skill` |
| `to-spec` | [mattpocock](https://github.com/mattpocock/skills/tree/8497ce434abe59d36dc159ef47d46b4f89912c4f/skills/engineering/to-spec) | 把当前对话整理成规格并发布到项目的 issue tracker。 | 依赖 `/setup-matt-pocock-skills` 配置的 tracker 与标签；要求“极其详尽”的用户故事；与已装的 `openspec-propose` 功能重复。 | `install mattpocock/skills --path skills/engineering/to-spec` |
| `to-tickets` | [mattpocock](https://github.com/mattpocock/skills/tree/8497ce434abe59d36dc159ef47d46b4f89912c4f/skills/engineering/to-tickets) | 把规格拆成带阻塞关系的 tracer-bullet 工单并发布。 | 同样依赖 tracker 配置，带强制的逐条审批循环；与 openspec 的任务拆分重复。拆分原则本身（垂直切片、阻塞边、宽重构走 expand–contract）写得很好，可直接借鉴。 | `install mattpocock/skills --path skills/engineering/to-tickets` |
| `improve-codebase-architecture` | [mattpocock](https://github.com/mattpocock/skills/tree/8497ce434abe59d36dc159ef47d46b4f89912c4f/skills/engineering/improve-codebase-architecture) | 扫描代码库的“深化”重构机会，出 HTML 报告，再逐个盘问。 | **耦合过重**。依赖 `codebase-design`、`grilling`、`domain-modeling` 三个同系列 skill，以及 `GLOSSARY.md` 和 ADR 目录；强制生成 Tailwind + Mermaid 的 HTML 报告。 | `install mattpocock/skills --path skills/engineering/improve-codebase-architecture` |
| `tdd`（mattpocock 版） | [mattpocock](https://github.com/mattpocock/skills/tree/8497ce434abe59d36dc159ef47d46b4f89912c4f/skills/engineering/tdd) | TDD 参考：好测试的标准、测试 seam、四类反模式（实现耦合、同义反复、mock 漂移、水平切片）。 | 与 pstack 的 `tdd` 同名同功能。这一版带“未确认 seam 不得写测试”的硬门并依赖 `codebase-design`，按约束更少的原则选了 pstack 版。反模式清单值得作为参考阅读。 | `install mattpocock/skills --path skills/engineering/tdd --name tdd-mattpocock` |
| `agent-cast` | [khazix-skills](https://github.com/KKKKhazix/khazix-skills/tree/d7d6b2b20e6372e9be012d57897b7113d49b4f96/agent-cast) | 让当前 AI 助手按需调用本机已安装的其他 AI 助手（Claude、GPT/Codex、Gemini 等），出独立方案、审方案或陪同问。 | 同源新增，本次未评估需求。需要本机装有其他 AI 助手的 CLI。 | `install KKKKhazix/khazix-skills --path agent-cast` |
| `leader` | [khazix-skills](https://github.com/KKKKhazix/khazix-skills/tree/d7d6b2b20e6372e9be012d57897b7113d49b4f96/leader) | 把一句话的目标写成 agent 能独立跑完的任务书。 | 同源新增，本次未评估需求。 | `install KKKKhazix/khazix-skills --path leader` |

去重时发现的几处功能重叠（都保留了，按场景选用）：

- `grilling`（mattpocock，已装）与本机的 `grill-me`（见下「仅登记」）功能相同；mattpocock 版是新版，按轮次批量提问而不是一次一问，更省回合。
- `retro`、`neat-freak`、`correct` 都在“改进 agent 的工作环境”这个方向上：`neat-freak` 管文档与记忆对齐，`retro` 从一次会话里找环境改进点，`correct` 针对反复出现的错误做结构性修复。
- `motion-showreel` 与 `video-shotcraft` 都能用代码做动效视频：前者偏图形/文字动效、口播讲解和长视频，后者偏真实页面素材加运镜的产品宣传片。
- `figure-studio`、`anatomy`、`teardown` 是三种不同的图：结构性的图用 `figure-studio`，等轴测示意图用 `anatomy`，真 3D 机械解构用 `teardown`。
- `to-spec` / `to-tickets` 与已装的 `openspec-*` 系列重叠，保留了后者。

### 仅登记，不进安装目录

| Skill | 作用 | 来源 | 获取方式 |
|---|---|---|---|
| `archify` | 把代码库或系统描述编译成可交互系统图（architecture / workflow / sequence / dataflow / lifecycle 五类），输出自包含 HTML（内联 SVG），支持深浅主题、Before/Delta/After 快照对比，可导出 PNG/SVG/WebM 与分享卡。 | [tt-a1i/archify](https://github.com/tt-a1i/archify)；Apache-2.0；109.1k stars；上游 HEAD `e49d268`（2026-12-12）。真实本体在上游 `archify/` 子目录，整仓约 224 MB。 | `npx skills add tt-a1i/archify -g`；非交互：`npx -y skills add tt-a1i/archify --skill archify --agent cursor --global --copy --yes`。要求 Node.js ≥ 18。 |

`archify` 不进安装目录的理由：上游走 development 通道并自带更新清单（`skill-release.json` 的 `updateManifestUrl`），且本体与大量非 Skill 内容混在同一仓库、体积远超本体。核验证据见 [docs/source-verify-archify-2026-09-19.md](docs/source-verify-archify-2026-09-19.md)。

| Skill | 作用 | 来源 | 本机位置与状态 |
|---|---|---|---|
| `grill-me`（自包含版） | 一次问一个问题地把计划、决策盘问到底，每题附推荐答案，能从代码查到的事实自己查。 | **来源待确认**：49 行自包含版本，frontmatter 没有作者、来源或 License 字段。 | `~/.codex/skills/grill-me`（`~/.zcode/skills/grill-me` 是指向它的 junction）。不在本仓库，也没有拉取命令。 |

关于 2026-09-19 记录的那对“来源待确认”的 `grill-me` + `grilling`（见 [docs/source-verify-grill-me-2026-09-19.md](docs/source-verify-grill-me-2026-09-19.md)），2026-12-13 重新核对后来源已基本确认是 [mattpocock/skills](https://github.com/mattpocock/skills/tree/8497ce434abe59d36dc159ef47d46b4f89912c4f/skills/productivity)（MIT）：

- 记录里那份 843 B 的 `grilling` 正文，与上游 2026-05-31 至 2026-07-13 之间的版本字节数相同，记录中引用的句子也逐句一致。
- 上游在 2026-07-16 把 `grilling` 改成按轮次提问，`grill-me` 自 2026-05-31 起变成只有一句、调用 `grilling` 的桩。记录里 159 B 的桩在措辞上与上游各版本略有出入，但结构相同。
- 那对副本在另一台机器（`C:\Users\c\.codex\skills\`）上，本机不可见。要修好那台机器上 `/grilling` 的悬空引用，把安装目录里的 `grilling` 链接过去即可。
- 本机这份 49 行的 `grill-me` 是另一个自包含版本，和 mattpocock 的同名 skill 不是同一份，不受此影响。

## 他人 / 外部 MCPs

| MCP | 作用 | 来源 | 可用程度 |
|---|---|---|---|
| `slepp-ssh-mcp` | stdio MCP server，包装本机 OpenSSH（ssh/scp/rsync），给 Agent 17 个工具：一次性远程执行（`ssh_exec`）、持久交互会话（PTY + transcript + 可选 tmux 实时旁观，支持 `session_name` 跨调用/跨会话复用）、端口转发（独立工具便于权限门控）、远程文件读/建/改/搜（`ssh_view`/`ssh_create`/`ssh_edit`/`ssh_grep`/`ssh_glob`，对齐本地文件工具语义）。零第三方运行时依赖（纯 Python 标准库实现 JSON-RPC/MCP），直接复用本机 `~/.ssh/config`、密钥、ProxyJump。 | [slepp/ssh-mcp](https://github.com/slepp/ssh-mcp)（作者 Stephen Olesen）；MIT；PyPI 包名 `slepp-ssh-mcp`，最新发版 v0.2.0，本地为 main 上 v0.2.0 之后的提交 `37381dd`（2026-10-15）。 | 外部可用：**仅 POSIX**。2026-08-24 在另一台机器的 WSL Ubuntu（Python 3.14）对 `28834a8` 实测 114/114 测试通过 + stdio 冒烟通过；2026-12-13 更新到 `37381dd` 时本机没有 WSL，POSIX 套件没有重跑，依据是上游 CI 对该提交的 `test (3.10–3.13)` 在 Linux 上全部通过。Windows 原生不可用（会话依赖 `os.openpty`/进程组信号，本机新旧两版对照都是 86 errors + 2 failures），Windows 上须经 WSL 运行；上游新增的一个用例在 Windows 上会挂起，跑测试要先排除。要求 Python 3.10+、本机 `ssh`/`scp`，`rsync` 仅 `ssh_sync` 需要，`tmux` 可选。**已确认安全缺陷**：`extra_ssh_args` 黑名单与 README 声明不符——`ssh -F <恶意config>`（config 内 `ProxyCommand` 可致本机命令执行）与 `scp -S <恶意程序>` 均未被拦截，2026-08-24 在 WSL 中复现，2026-12-13 在 `37381dd` 上复测仍未修复；利用前提是 Agent 已能控制本机文件/二进制，若 MCP client 只暴露 SSH 工具做权限隔离则该缺口有意义，拟向上游提 issue。其他注意：serve 循环单线程串行（无 timeout 的长 `ssh_exec` 会阻塞其他工具调用，会话本体在后台线程不受影响）；transcript 可能含密码/密钥（0600 权限但不自动清理）；`ssh_edit` 为非原子两次往返读写。完整审查记录（来源核验、实测数据、绕过复现）见 `other-MCPs/slepp-ssh-mcp/LOCAL-REVIEW.md`。入库保留 `README.md`/`LICENSE`/`pyproject.toml`/`src/`/`tests/`，剥离 `.github/` CI 与发布脚本。 |

MCP 本体继续按 [AGENTS.md](AGENTS.md) 的「他人 MCP 下载规则」追踪入库，不适用安装目录模式。

## 外部来源刷新记录

| 日期 | 来源 | 拉取 commit | 内容 |
|---|---|---|---|
| 2026-06-14 | [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | `4e57f2f7`（2026-03-20） | `ppt-master` 首次入库（v2 时代串行 pipeline；542 行 SKILL.md） |
| 2026-06-14 | [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills) | `9c315d7` | `aihot`、`hv-analysis`、`khazix-writer`、`neat-freak`、`storage-analyzer` |
| 2026-06-14 | [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills) | `fbd6453` | `beautiful-article`、`gpt-image-2`、`kb-retriever`、`web-design-engineer`、`web-video-presentation` |
| 2026-07-24 | 来源待确认（[letsgetai/agent-skills](https://github.com/letsgetai/agent-skills)，入库时 GitHub 返回 404） | 无法核验 | `autoresearch`（后本地化为 local-0.2.0） |
| 2026-08-02 | [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)；Apache-2.0 | `d491544`（2026-07-28） | `video-shotcraft` 首次入库 |
| 2026-08-08 | [white0dew/XiaohongshuSkills](https://github.com/white0dew/XiaohongshuSkills)；MIT | `8536136` | `xiaohongshu-skills` 首次入库 |
| 2026-08-24 | [slepp/ssh-mcp](https://github.com/slepp/ssh-mcp)；MIT | `28834a8`（v0.2.0，2026-07-09） | `slepp-ssh-mcp` 入 `other-MCPs/` |
| 2026-08-26 | [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills) | `7a5c493` | `neat-freak` 升至 v3.0、`aihot` 升至 v1.5.4 |
| 2026-08-26 | [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills) | `aaf9a82` | `web-design-engineer` 升至 v1.3.0 |
| 2026-08-26 | [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | `d9ffa6d3` | `video-shotcraft` 同步 |
| 2026-08-26 | [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | `ebd74d1f` | `ppt-master` 同步到 v5.0.0（路由式架构重写） |
| 2026-10-02 | [cheneternity/Zotero-Analytical-Workflow-Skills](https://github.com/cheneternity/Zotero-Analytical-Workflow-Skills) | `6b3202c` | ResearchVault 系列 7 个 Skill + 共享 `templates/`、`tools/`、`config.example.toml` |
| 2026-11-14 | [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | `1482e84` | `anatomy` 首次入库（当时剥离了示例构建产物） |
| 2026-12-13 | 见下方各来源 | 见「已安装」表 | **改用安装目录模式**：`other-Skills/` 取消追踪；14 个现有条目更新为上游完整版并补全此前剥离的文件；新增 13 个。明细见 [docs/sync-install-dir-2026-12-13.md](docs/sync-install-dir-2026-12-13.md)。 |
| 2026-12-13 | [slepp/ssh-mcp](https://github.com/slepp/ssh-mcp)；MIT | `37381dd`（2026-10-15，main，未发版） | `slepp-ssh-mcp` 更新：运行时只改了一处 schema 关键字（`oneOf` → `anyOf`），新增测试依赖组与 5 个用例。`extra_ssh_args` 的 `-F`/`-S` 绕过复测仍未修。见 [docs/version-check-slepp-ssh-mcp-2026-12-13.md](docs/version-check-slepp-ssh-mcp-2026-12-13.md)。 |
| 2026-12-28 | [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | `b2b44df`（HEAD，v8.3.0，2026-12-28） | `ppt-master` 本机从 5.0.0 更新到 v8.3.0（13,263 文件 / 43.6 MB）；`install_skill.py` 走 7890 代理下载，逐文件校验 13,263/13,263 blob SHA 一致；Codex 实体副本同步并复核。 |

2026-12-13 安装目录的逐项变化：

- `ppt-master` 5.0.0 → **6.11.0**（`0bb7e2c`）。
- `neat-freak` v3.0 → **v4.0.0**，上游已移除 `evals/`；`aihot` v1.5.4 → **v2.0.0**，`SKILL.md` 从 11.3 KB 精简到 3.5 KB。
- `storage-analyzer` 新增 Linux 支持（`references/linux.md`）；`khazix-writer` 新增 `references/quality-check.md`；`hv-analysis` 有更新。
- `video-shotcraft` 889 → 1229 个文件，新增 `workbench/`、`videos/`、`shot-polish/`、`publish/`。
- garden-skills 5 个都是小版本更新：`web-video-presentation` 1.2.3 修了一个空格键同时触发自动播放和跳步的 bug，其余 4 个只变了 README 与 manifest。
- `anatomy`（`1482e84`）与 `xiaohongshu-skills`（`b1878cd`）内容未变，只补全了此前剥离的文件。
- 新增：`figure-studio`、`motion-showreel`、`teardown`，以及 pstack 的 6 个和 mattpocock 的 4 个。

## 后续待办

- `slepp-ssh-mcp` 的 `extra_ssh_args` 黑名单绕过（`ssh -F` / `scp -S`）拟向上游提 issue，提交后在此登记链接。
- 在 `doing/paper-deep-analyse/` 中继续优化 `paper-deep-analyse`，满意后再替换正式目录。
- ResearchVault 遗留：MPSI 的机翻版附件需从 arXiv 补回英文原版后才能做正式全文归档。
- 其他机器上的旧克隆（如 `C:\Users\c\` 那台）要重新克隆：历史已在 2026-12-13 改写并强推，不能从旧克隆推送或合并。
- 确认一切正常后删除两个备份：`D:\SkillsStorege-history-backup-2026-12-13\`（212 MB，改写前的完整历史）和 `C:\Users\funnyWang\skills-backup-2026-12-13\`（84 MB，被替换的 harness 实体副本）。
- `~/.zcode/skills` 与 `~/.claude/skills` 里有 6 个改动前就悬空的链接（见 [docs/sync-harness-repoint-2026-12-13.md](docs/sync-harness-repoint-2026-12-13.md)），是否清理由用户决定。
