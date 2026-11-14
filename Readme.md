# SkillsStorege

这个仓库用来管理可复用的 Agent Skill 与 MCP server。目录分成几类：

- `my-Skills/`：我自己维护或深度改造的 Skill。
- `other-Skills/`：从他人 GitHub 或外部来源整理来的 Skill，只保留可直接使用的 Skill 本体。
- `other-MCPs/`：从他人 GitHub 或外部来源整理来的 MCP server，只保留可直接运行/安装的 MCP 本体（源码、包清单、测试、README、License）。
- `doing/`：正在优化中的 Skill 工作副本，优化完成后再替换回 `my-Skills/` 或 `other-Skills/`。
- `myAgentsMD/`：我自己的跨设备 Agent 指令文件，用于迁移和同步个人协作偏好；它不是 Skill 目录，不要求包含 `SKILL.md`。
- `docs/`：仓库级变更与同步记录（已纳入 git 追踪）。每次跨设备同步、版本检查、来源核验后追加一条 `docs/<event>-<date>.md`，保留证据链便于事后追溯。索引见 [docs/README.md](docs/README.md)。

整理原则见 [AGENTS.md](AGENTS.md)。核心规则是：外部仓库下载后先分析来源，再剥离外层，只保留包含 `SKILL.md` 的真实 Skill 目录（或等价的 MCP 本体）；来源、作用、可用程度统一记录在本文件。

## 当前结构

```text
my-Skills/
  agent-trajectory-analysis/
  paper-close-reading/
  paper-deep-analyse/
  research-progress/
  sim-agent-research/
  workspace-bootstrap/
  xhs-knowledge-skill/
doing/
  paper-deep-analyse/          # paper-deep-analyse 优化工作副本
myAgentsMD/
  AGENTS.md
other-MCPs/
  slepp-ssh-mcp/
other-Skills/
  aihot/
  anatomy/
  autoresearch/
  beautiful-article/
  gpt-image-2/
  hv-analysis/
  kb-retriever/
  khazix-writer/
  neat-freak/
  ppt-master/
  research-vault-ingest-orchestrator/
  research-vault-knowledge-maintainer/
  research-vault-literature-retrieval/
  storage-analyzer/
  web-design-engineer/
  web-video-presentation/
  video-shotcraft/
  xiaohongshu-skills/
  zotero-analytical-writer/
  zotero-collection-manager/
  zotero-data-fetcher/
  zotero-fulltext-archiver/
templates/                   # 共享模板（ResearchVault 导入时复制进用户的 Vault/模板/）
tools/                       # 共享 Python 工具（只读 fetch、校验器、MinerU runner、vault 初始化）
config.example.toml          # ResearchVault 本地配置样例（真实 config.toml 已被 .gitignore）
```

`templates/`、`tools/`、`config.example.toml` 不是 Skill 目录（不含 `SKILL.md`），是 `research-vault-*` 与 `zotero-*` 这 7 个 Skill 的**共享运行时依赖**：Skill 正文用 `../../templates/`、`tools/xxx.py` 这类相对路径引用它们，因此必须与 `other-Skills/` 处于同一层，不能拆到各自的 Skill 目录里。详见下面「ResearchVault 系列」一节。

上面的结构树只列本体已入库的目录。`archify`（按需拉取）与 `grill-me` / `grilling`（来源待确认）都不入库，因此不出现在结构树里，只在「登记未入库的 Skill」一节登记。

本机安装拓扑（2026-11-14 核验，本机 `C:\Users\funnyWang\`，仓库 `D:\SkillsStorege\`）：

- `C:\Users\funnyWang\.zcode\skills\`：**混合**。仓库来源的 Skill（`research-vault-*`、`zotero-*`、`xhs-knowledge`、`xiaohongshu-skills`）是指向本仓库的 junction；其余多为指向 `~/.codex/skills/` 或第三方目录的 junction。
- `C:\Users\funnyWang\.codex\skills\`：多为**实体副本**，与仓库没有链接关系、不会自动刷新，仓库更新后必须手动重同步；`video-shotcraft` 是指向本仓库的符号链接。
- `C:\Users\funnyWang\.minimax\skills\`：MiniMax Code 的全局 Skill 目录，2026-11-14 前为空。
- 新入库的 `anatomy` 在上述三处均为 junction → `D:\SkillsStorege\other-Skills\anatomy`，仓库改动即时生效。

`docs/sync-harness-installs-2026-09-19.md` 记录的是另一台机器（`C:\Users\c\`）的拓扑，其结论（Codex 侧实体副本等）不适用于本机，以本节为准。

## 个人 Agent 指令

`myAgentsMD/` 用来保存我自己的 Agent 协作规则，当前包含 `AGENTS.md`。这个目录的目标是方便换设备时迁移和持续更新个人默认指令，不作为可安装 Skill 管理，因此不适用“每个 Skill 目录必须直接包含 `SKILL.md`”的检查规则。它是**母本**，本机各 harness 的指令文件都是它的实体副本。

本机分发位置（2026-10-01 核验）：

- `C:\Users\c\.zcode\AGENTS.md` — ZCode
- `C:\Users\c\.codex\AGENTS.md` — Codex
- `C:\Users\c\.claude\CLAUDE.md` — Claude Code

三处都是**实体副本**，改动母本后必须手动重新分发，命令为 `cp myAgentsMD/AGENTS.md <目标路径>`。分发后核对 md5 与母本一致。同步记录见 [docs/sync-agents-protocol-2026-10-01.md](docs/sync-agents-protocol-2026-10-01.md)。

## 我自己的 Skills

| Skill | 作用 | 来源 | 可用程度 |
|---|---|---|---|
| `paper-deep-analyse` | 对论文做逐段精读、论证链重建、实验/代码审计、相关工作发散，并生成 HTML 深度报告。 | 自有维护版本 | 可用；已完成 A-F 优化（单一阈值源、合并 references、修脚本 bug、阶段化工作流、解耦 subagent、SKILL.md 减负）。当前优化副本在 `doing/paper-deep-analyse/`。 |
| `paper-close-reading` | 带注释的论文逐段双语精读。一边读一边分析——每段先给中文翻译，再给即时分析（这段在论证什么、怎么连接前段、有没有问题），疑问有 ID 追踪并在被回答时显式标记呼应。代码对照放文末附录，图表从 MinerU 解析结果嵌入。 | 自有维护版本 | 可用；已通过 3 篇论文测试（Aurora CVPR2025 有代码 / MacTok CVPR2026 无代码 / DeCo CVPR2026 有代码+Table 全重建）。3 个 reference case 在 `references/example-cases/`。 |
| `sim-agent-research` | 调研仿真软件的 Agent 化生态，包括接口、MCP、Skill、论文、接入难度和可用性复核。 | 自有维护版本 | 较可用；适合系统性调研，但执行成本较高，依赖联网检索质量。 |
| `agent-trajectory-analysis` | 分析 Agent 实验轨迹日志，按阶段复盘工具调用、关键结果、失败点和改进方向。 | 自有维护版本 | 可用；偏分析模板型，适合 JSON/JSONL 轨迹复盘。 |
| `workspace-bootstrap` | 快速创建或整理开发、科研、混合型工作空间，生成项目级 `AGENTS.md`、标准目录和可持久化任务状态系统。 | 自有维护版本 | 草稿可用；当前为 0.4.1 测试版，已完成 `testing/PaperReadingProject` 现有项目、空科研 workspace 和空开发 workspace 生成测试；默认生成中文 `AGENTS.md`/README/任务文档，重点强化 `.gitignore`、Do Not Touch 边界、任务真源复用、嵌套 AGENTS 和空项目命令诚实性。 |
| `research-progress` | 中文版「科研进展 / 工作进展」写作助手：把碎片化实验记录 / 周工作流水整理成结构完整、数据驱动、低 AI 味的进展文档。覆盖探索性实验小结、科研月报（导师/委员会）、文献分析、综合 Benchmark 报告、工作周报、项目进展汇报六类。 | 自有维护版本（科研写法借鉴 `E:\WSL and SSH remote download\geo_project` 高质量范文 + LobeHub `progress-report` 结构；周报写法借鉴现有进展类 Skill 与成熟周报 Prompt） | 可用（v0.2.0）；零外部依赖，纯提示词 + 模板驱动。已实测：周报删除「能力成长」节、下周计划为纯任务条目（无周次/可交付物/数字）、本周进展支持数据统计密集型子节、价值按科研/产业场景分类。待补：HTML/Word 导出。 |
| `xhs-knowledge-skill` | xhs-knowledge：把小红书收藏页笔记批量采集并整理成可直接拖入 Obsidian / Typora / VS Code / Logseq / Joplin 的结构化 MD 文档。支持图文 + 视频笔记（视频不下载，但 MD 保留源链接）；图片下载到本地并以标准 Markdown 语法引用；4 类模板（paper / skill / project / blog）由子代理读图 OCR 后分类渲染。 | 自有维护版本（`chrome_launcher.py` / `cdp_publish.py` / `feed_explorer.py` 衍生自 `Angin/Post-to-xhs`；业务脚本 export_collection / fetch_note_detail / download_images / render_markdown / transcode_for_ocr 为本仓库自研）。SKILL.md frontmatter `metadata.source` 自述为「本仓库自研（基于 Angin/Post-to-xhs CDP 流程裁剪）」。 | 较可用；已在多轮 retest（v3/v4/v5 + `retest_2026-08-09`）中验证导出、详情抓取、图片下载、OCR 转码、4 类渲染均工作。**风控风险**：自动化抓取可能被限流/封号，建议只用测试号、慢节奏（≥1.5s/条）；视频不下载（sign 时效），评论不抓。需 Python 3.10+、Chrome、CDP 9222；可选 `python-magic-bin`（Windows fallback）。 |

## 他人 / 外部 Skills

### ResearchVault 系列（同一来源，7 个 Skill + 共享 templates/tools）

来源：[cheneternity/Zotero-Analytical-Workflow-Skills](https://github.com/cheneternity/Zotero-Analytical-Workflow-Skills)，2026-10-02 入库（拉取时上游 `main` HEAD，634 stars / 46 forks / 23 commits）。**License：上游仓库没有 LICENSE 文件**，README 也未声明许可，按「未声明许可」处理：可用于本地个人使用，二次分发前需向作者确认。

**它是什么**：一套「Zotero → MinerU 全文 → 精读笔记 → 跨论文知识层 → 文献检索」的完整流水线，由一个编排 Skill 串起 6 个专职 Skill。上游约定固定 Vault 布局（`01knowledge/02vault/03fulltext/模板`），本仓库已本地化为 `知识库/论文笔记/论文全文/模板`（见下「适配要点」）。身份主键固定为 `zotero_key`（父条目）+ `pdf_key`（PDF 附件），标题只用于人工核对。

| Skill | 作用 | 可用程度 |
|---|---|---|
| `research-vault-ingest-orchestrator` | 单篇论文导入的**控制面**：状态检查 → Zotero 身份 → 全文门 → 笔记门 → 成对校验 → 知识决策 → 最终校验 → 追加日志。按最小动作决策表判断 `ALREADY_COMPLETE` / 只补全文 / 只补笔记 / 只做知识决策。 | 外部可用；纯编排，不含工具代码。带 5 个 reference（pipeline / ingest-gates / validation-contract / workflow-states / system-architecture）。 |
| `research-vault-knowledge-maintainer` | 维护跨论文知识层：主题 / 概念 / 方法 / 关系 / 争议 / 综合 六类页，冻结 schema、claim/gap sidecar、页面创建门、覆盖率账本。 | 外部可用；是本包里**约束最重**的一个（17217 B SKILL.md + 2 reference + 1 个可跑校验器）。强约束「Knowledge 页不能自己当证据」「禁止 phantom note」。 |
| `research-vault-literature-retrieval` | 文献问答的默认检索路径：**先笔记、后定向全文、最后才回 PDF 验证**；`基于当前 ResearchVault 项目文件检索` 触发严格模式；综述型问题有 paper-level 候选池状态机（最低 15 篇 / 默认 20 篇）。 | 外部可用；逻辑最完整的一个。含 5 个逻辑测试用例，可直接当验收标准。 |
| `zotero-data-fetcher` | 取一篇 Zotero 条目的元数据 / 附件 / 标注 / 全文缓存；优先 Zotero connector，无 connector 时回退 `tools/zotero_readonly_fetch.py`。 | 外部可用；回退脚本用 SQLite `mode=ro` + `PRAGMA query_only`，**只读**，本机实测可跑（Zotero 开着时 DB 被锁属预期的保护行为，不是缺陷）。 |
| `zotero-analytical-writer` | 写单篇精读笔记；vault 自有精读模板为结构权威（本机为融合版 `模板/论文精读模板.md`），bundled fallback 章节序仅在该模板缺失时生效。新笔记只写 `论文笔记/<collection>/<paper>.md`。 | 外部可用；本地化后章节序冲突已消解，7 个结构化字段支持 frontmatter 或 Dataview 内联两种位置。 |
| `zotero-fulltext-archiver` | 把 PDF 转成 `论文全文/<collection>/<zotero_key>.md`，图片归到同目录 `images/<zotero_key>/`，记 PDF 的 SHA-256。后端无关设计，本机用 `tools/run_pymupdf_markdown.py`（pymupdf4llm）。 | 外部可用；**本机全量实测通过**（20 页 / 34 图 / 0 缺失 / `page_mapping: direct`），MinerU 不再是硬依赖；机翻源 PDF 会被 `source_warning` 标记并禁止作为原文证据层。 |
| `zotero-collection-manager` | 批量 / 小批量调度器，带状态模型（`COMPLETE` / `PARTIAL_FULLTEXT_MISSING` / `PARTIAL_NOTE_MISSING` / `IMAGES_INVALID` / `PDF_NOT_FOUND` / `MINERU_FAILED` / `KEY_CONFLICT` / `PERMANENTLY_IGNORED`）。 | 外部可用；与 orchestrator 共用同一套身份与增量规则。 |

**入库形态（与常规单 Skill 不同，需注意）**：这套包不是「一个目录一个 SKILL.md」的形态。7 个 Skill 本体放在 `other-Skills/<name>/`，而它们**共用**的 `templates/`（论文精读模板 + 6 个知识库模板）、`tools/`（5 个 Python 工具）、`config.example.toml` 放在**仓库根**——因为 Skill 正文用 `../../templates/`、`tools/xxx.py` 这类相对路径引用它们，只有保持 `other-Skills/` 同层才能解析。已程序化核验：全部相对链接 0 断链。

**入库时的适配改动**：

- `tools/check_environment.py` 第 45 行原本硬编码上游布局 `skills/<name>/scripts/...`，改为 `other-Skills/<name>/scripts/...`；否则该检查项恒为 FAIL。
- 剥离了 `tests/test_portability.py`（274 行）与 `tools/check_retrieval_sync.py`：两者都断言上游 `skills/` 目录结构（`sys.path.insert(... skills/research-vault-.../scripts)`、`ROOT / "skills/..."`），扁平入库后必然 ImportError / 断言失败；它们属于上游 CI 与 release 同步资产，不是 Skill 运行所需。
- 其余剥离：`.github/`、`INSTALL.md`、`README.md`（上游宣传/安装说明）、`config.example.toml` 之外的配置样例、`.gitignore`。
- `.gitignore` 增补 `config.toml` 与 `.venv/`：`init_vault.py` 会生成含本机绝对路径的 `config.toml`，不能提交。

**适配要点（2026-10-03 已完成本地化 local-1.0，详见 [docs/localize-researchvault-2026-10-03.md](docs/localize-researchvault-2026-10-03.md)）**：

用户选定方案 B：**改造 Skill 适配自有 vault**（`E:\DocumentMark\笔记一号`），不迁移 vault 目录。已完成的本地化：

- **目录映射**：`01knowledge→知识库`、`02vault→论文笔记`（现有 2 篇笔记原地不动）、`03fulltext→论文全文`（已入 vault `.gitignore`）、`模板→模板`。Skill 正文 + 4 个 Python 工具共 74 处重映射，改后零残留。
- **逃逸路径绝对化**：skill 以 Junction 挂载到 `C:\Users\funnyWang\.zcode\skills\` 后 `../../templates/`、`tools/` 无法相对解析，5 处改为 `D:/SkillsStorege/...` 绝对路径。
- **章节序冲突消解**：writer 的强制章节序改为仅 bundled fallback 生效；vault 自有模板为结构权威。vault 侧新增融合模板 `模板/论文精读模板.md`（用户 Zotero笔记模板 的正文骨架 + 10 个内联字段 + 上游模板的方法分析/数据来源/结论引用配对 + `zotero_key`/`pdf_key`/`fulltext_path` 身份字段）。
- **转换后端落地**：MinerU 未安装不再阻塞——新增 `tools/run_pymupdf_markdown.py`（pymupdf4llm 1.28.2，无网络无 GPU，逐页 `<!-- page N -->` 标记 → `page_mapping: direct`，图片抽取核验，SHA-256 溯源，机翻源 PDF 检测）。实测 20 页论文 `PYMUPDF_COMPLETED_CLEAN`、34 图 0 缺失。
- **验证**：`check_environment.py` 真实 vault 配置下 `PASS (0 failures)`；两个 validator 对真实 vault 全 PASS。
- **遗留**：MPSI 的 Zotero 附件是 GPT-Academic 机翻版且原文件已不在存储目录，需从 arXiv 补回英文原版后才能做正式全文归档；上游更新需按 docs 文件的改动清单重新移植。

### 其他外部 Skill

| Skill | 作用 | 来源 | 可用程度 |
|---|---|---|---|
| `aihot` | 查询 AI HOT 中文 AI 资讯、日报、精选条目和关键词动态。 | [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills) | 外部可用；当前上游版本 **v1.5.4**（2026-08-26 同步），frontmatter 含 `metadata.version` 与 License (MIT)；SKILL.md 新增「安全边界」「用途许可边界」两节；仓库附 `install.sh`、`agents/openai.yaml`、`manifest.sha256`、`references/{api,errors,sync}.md`。依赖 `aihot.virxact.com` 公共 v1 API。 |
| `anatomy` | 把技术概念做成「真实存在的机器」的交互式等轴测 SVG 插图：几十个小实体零件 + 四色调明暗 + 正确遮挡顺序 + 带标题/提示/实时读数的卡片 + 缓动动效；可在同一等轴测相机内叠加 WebGL 着色器（火焰、尾焰、水面、聚焦光），也支持打印 A4 PDF 与发布到社区画廊。 | [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy)；MIT；作者 `wheresryan22`；27,205 stars / 2,301 forks；**仓库根即真实 Skill**（含 `SKILL.md`）；当前上游 HEAD `1482e84`（2026-10-18，`Printable sheets: A4 and Letter PDFs from any figure (#126)`）；2026-11-14 入库。 | 外部可用（已实测构建）；**零依赖**，只用 Node 内置模块，要求 Node ≥ 20.10（本机 v22.16.0 ✓）与 Chrome/Chromium（自检与导 PDF 用，本机已装 ✓）。**入库时剥离了可再生构建产物**：上游提交的 16 个示例 `.html` 与 9 个 `.pdf`（共约 25.7 MB / 整仓 27.6 MB）未入库；需要时用 `node examples/<name>/build.mjs`（加 `--light` 出浅色版）重建页面、`node scripts/print.mjs` 重新导出 PDF。 |
| `autoresearch` | 自主实验研究循环：agent 反复「改一个变量 → commit → 跑 → 读指标 → keep/discard → advance/reset」，直到预算耗尽或达标。适用于有单一自动指标、可自动运行、可 git 版本化的多轮优化任务（模型评测、仿真调参、超参/架构搜索）。 | 本地 SKILL.md 泛化自 [karpathy/autoresearch](https://github.com/karpathy/autoresearch)（上游 HEAD `228791f`）。2026-07-24 入库时引用源为 [letsgetai/agent-skills](https://github.com/letsgetai/agent-skills)，但该仓库 GitHub 当前仍返回 404，作者与 License 无法核验；上游血缘以 `karpathy/autoresearch` 为准。 | 外部可用（未实测）；要求项目内有可自动测量的单一指标和可 git 化的代码。**已本地化（local-0.2.0）**：删除 `experiment-hygiene`、`eval-harness` 等缺失配套 skill 引用，并补 `results/` git 口径、中断恢复协议、baseline 抓取验证、平台执行说明；修改记录见 `other-Skills/autoresearch/LOCAL-EDIT.md`。 |
| `hv-analysis` | 横纵分析法深度研究，用纵向历史和横向竞品/同类对比生成系统性研究报告。 | [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills) | 外部可用，偏长报告工作流。 |
| `khazix-writer` | 按“数字生命卡兹克”公众号风格写长文。 | [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills) | 外部可用，风格强，不适合通用写作。 |
| `neat-freak` | 会话结束后对项目文档、AGENTS/CLAUDE 规则和记忆做同步清理。 | [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills) | 外部可用，适合阶段收尾。当前上游版本 **v3.0**（2026-08-26 同步，commit `2b4a645 neat-freak v3.0`），description 改为 "Knowledge and governance closeout"，新增 middle-tier triggers、light path for small projects、generic platform fallback；附带 `evals/` 完整评测套件（11 个 fixture project）与 `scripts/audit-inventory.sh`。 |
| `storage-analyzer` | macOS/Windows 只读存储扫描，生成可操作的 HTML 清理报告。 | [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills) | 外部可用；涉及删除建议时需要人工确认。 |
| `beautiful-article` | 把 URL/PDF/DOCX/Markdown/纯文本等素材编辑设计成可离线分享的单文件 HTML 网页文章。 | [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills) | 外部可用；流程含多次确认和审阅，适合长文网页化。 |
| `gpt-image-2` | GPT Image 2 图像生成/编辑提示与本地调用工作流。 | [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills) | 外部可用；依赖图像模型/API 或宿主生图能力。 |
| `kb-retriever` | 本地知识库渐进式检索与问答，支持 PDF/Excel 等文件处理规则。 | [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills) | 外部可用；效果依赖知识库索引质量。 |
| `web-design-engineer` | 生成高质量网页、仪表盘、原型、交互演示和数据可视化。 | [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills) | 外部可用；适合视觉前端产物。当前上游版本 **v1.3.0**（2026-08-26 同步，commit `0886299 docs(readme): sync download links for web-design-engineer v1.3.0`），manifest 1.2.2 → 1.3.0；新增 five-dial Design Read、preservation-aware redesigns、contextual failure patterns；`references/` 增 5 个文档（block-library / browser-acceptance / design-calibration / failure-patterns / redesign-protocol）。 |
| `web-video-presentation` | 把文章/口播稿做成点击驱动的 16:9 网页演示，可用于录屏视频。 | [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills) | 外部可用；适合视频化演示，流程较重。 |
| `ppt-master` | 多角色协作式 PPT 生成系统，把 PDF/DOCX/URL/Markdown 转为 SVG 页面并导出 PPTX。 | [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master)；MIT；作者 `hugohe3`；**真实 Skill 路径为 `skills/ppt-master/SKILL.md`（不在仓库根）**；首次入库 commit `4e57f2f7`（2026-03-20，refactor: migrate to skill-based architecture）；当前上游 HEAD `ebd74d1f`（2026-08-25），版本 **v5.0.0**。 | 外部可用；能力完整但体量较大（~95M / 12,925 文件），使用前应按其依赖和流程做实测。**v5.0.0 架构变化（2026-08-26 同步）**：从 v2 串行 pipeline（542 行 SKILL.md）改为路由式架构（79 行 SKILL.md + `workflows/routing.md` + `workflows/profiles/*` + `workflows/stages/*` + `workflows/governance/*`）。SKILL.md 第 2 步强制调用 `scripts/attribution_guard.py`（已随同步入库）；新增 `pptx-shape-authoring`、`pptx-effects`、`pptx-gradients`、`pptx-transitions` 等原生 PPTX 能力；`templates/` 增 `styles/`、`decks/`、`scaffolds/`、`schemas/`、`sounds/` 5 类；`brands/` 从 12 增至 18。**架构变更**：v2 时代的 8 个工作流文件（create-brand、customize-animations、generate-audio、live-preview、resume-execute、topic-research、verify-charts、visual-review）在 v5 中被路由表替代，调用方式显著变化。 |
| `video-shotcraft` | 用 104 张镜头配方卡、Remotion demo/模板、真实页面截图、2.5D 运镜、节奏卡点和音频素材制作电影感产品/宣传视频；v3 起含剪映工程导出能力。 | 作者 Yihao；[Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)；Apache-2.0。 | 外部可用；2026-08-26 同步到上游 HEAD `d9ffa6d3`，副本 ~53M / 889 文件（已排除上游 `.git/` 184M）。新增 `demos/` 镜头参考实现、`gallery/` 海报与源码、`jianying-export/` 剪映工程导出（5 文件）、`assets/lib/ClipCard.tsx`、`assets/scripts/smoke-render-demos.py`、`package.json`/`package-lock.json`。依赖 Node/Remotion/浏览器等运行环境。音频授权和仍需核验的素材见 `assets/audio/ATTRIBUTION.md`。 |
| `xiaohongshu-skills` | RedBookSkills：小红书图文/视频自动发布 + 内容检索与互动（搜索、详情、评论/回复、点赞收藏、主页快照、内容数据看板）。基于 Chrome DevTools Protocol 驱动浏览器。 | [white0dew/XiaohongshuSkills](https://github.com/white0dew/XiaohongshuSkills)；MIT（Copyright 2026 angiin）；仓库根即 Skill 本体，`SKILL.md` 中 `metadata.name=RedBookSkills` / `metadata.source=Angiin/Post-to-xhs` 与 GitHub 仓库名/作者不一致，实际以 GitHub 仓库为准。 | 外部可用（未实测）；**平台风控风险高**，建议只在测试号、小流量、人工复核标题/正文/素材后再发布；仅在 Windows + Python 3.10+ + Chrome 上验证过。剥离了 `README.md`/`LICENSE`/`AGENTS.md`/`.github`/`docs`/`images`/`public`/`assets`/`todo.md` 等外层仓库壳，只保留 `SKILL.md`、`requirements.txt`、`config/accounts.json.example`、`scripts/`。 |

## 登记未入库的 Skill

这一节登记**存在于本机但不在本仓库**的 Skill，分两类：**按需拉取**（本体带自更新通道或体积远超本体，不入库，用时从上游拉）与**来源待确认**（本机有副本、公开上游未定位，因此没有可登记的拉取命令）。

### 按需拉取（本体不入库）

本体带自更新通道、或真实本体与大量非 Skill 内容混在同一仓库、体积远超本体时，入库快照会持续与上游漂移，因此改为按需从上游 URL 拉取。核验证据见 [docs/source-verify-archify-2026-09-19.md](docs/source-verify-archify-2026-09-19.md)。

| Skill | 作用 | 来源 | 按需拉取方式 |
|---|---|---|---|
| `archify` | 把代码库或系统描述编译成可交互系统图（architecture / workflow / sequence / dataflow / lifecycle 五类），输出自包含 HTML（内联 SVG），支持深浅主题、有限动效、Before/Delta/After 快照对比，可导出 PNG/SVG/WebM 与 1200×630 分享卡。 | [tt-a1i/archify](https://github.com/tt-a1i/archify)；MIT；作者 `tt-a1i`；项目页 <https://tt-a1i.github.io/archify/>；**真实本体在上游 `archify/` 子目录**（`SKILL.md` + `package.json` + `bin/` + `schemas/` + `renderers/` + `delta/` + `references/` + `recipes/` + `brand-marks/` + `migrations/` + `test/`），仓库根另有 `docs/`、`viewer/`、`benchmarks/`、`experiments/`、`integrations/`、`scripts/` 等非 Skill 内容，整仓 ≈224 MB。 | 全局安装：`npx skills add tt-a1i/archify -g`；非交互指定 agent：`npx -y skills add tt-a1i/archify --skill archify --agent cursor --global --copy --yes`；免安装试用：`npx skills use tt-a1i/archify@archify --agent codex`；离线 ZIP：取仓库根 `archify.zip` 解压到目标 skills 目录，得到 `archify/`。要求 Node.js >= 18。 |

登记详情（2026-09-19 核验）：

- **上游定位**：`main` HEAD `72c750bb`（2026-09-16），当前开发版 `v2.17.0-dev.1`；仓库创建 2026-04-15，MIT，66,939 stars / 4,464 forks。
- **不入库本体的理由**：上游走 development 通道并自带更新清单（`archify/skill-release.json` 的 `updateManifestUrl` → `https://tt-a1i.github.io/archify/skill-updates/archify/stable.json`），入库快照会被上游更新覆盖并持续漂移；本体分散在子目录、整仓体积远超本体，整仓入库会污染本仓库。
- **本机已装副本**：`C:\Users\c\.zcode\skills\archify`（79 文件 / 6.4M）。按 git blob 哈希与上游 HEAD 比对：63 个文件字节一致、**16 个共有文件内容落后于 HEAD**（含 `bin/archify.mjs`、`delta/architecture-delta.mjs`、`renderers/shared/*`、`renderers/workflow/workflow-compiler.mjs`、`references/{authoring,delivery}-contract.md`、`assets/template.html`、5 个 rendered example、`package.json`），`test/`（136 文件）与 `package-lock.json` 属发行裁剪；`SKILL.md`、`skill-release.json` 与 HEAD 字节一致。`package.json` 的 `overrides.fast-uri` 本机仍为 `3.1.5`，上游 HEAD 已改为 `^3.1.7`（上游记录 3.1.5 被 4 条 advisory 覆盖）。
- **使用注意**：本机副本不是上游最新版，需要当前实现时重跑上面的安装命令，不要以本机副本当基准；上游版本号在 development 通道下不保证随内容更新而变化，判断是否最新以 `main` HEAD 为准。

### 来源待确认（本机有副本、无公开来源）

这两个 Skill 是本机唯一存在、又没有可核验上游的一类，因此只登记位置与状态。核验过程见 [docs/source-verify-grill-me-2026-09-19.md](docs/source-verify-grill-me-2026-09-19.md)。

| Skill | 作用 | 来源 | 本机位置与状态 |
|---|---|---|---|
| `grill-me` + `grilling` | 一次只问一个问题地把计划、决策或想法盘问到底，逐条解开决策树上的依赖，直到双方达成一致理解；每个问题都附带推荐答案，能用环境查证的事实自己查、只把决策留给用户。`grill-me` 是入口（正文只有一句「Run a `/grilling` session」），`grilling` 是实际逻辑。 | **来源待确认**：两个 `SKILL.md` 的 frontmatter 都没有作者、来源或 License 字段；仅凭本机文件无法判定是自用还是外部下载。 | 本机位置 `C:\Users\c\.codex\skills\grill-me` 与 `C:\Users\c\.codex\skills\grilling`（实体目录，各含 `SKILL.md` + `agents/openai.yaml`，合计 <1.5 KB）；`C:\Users\c\.zcode\skills\grill-me` 是指向 Codex 目录的**符号链接**，ZCode 侧没有链接 `grilling`，因此在 ZCode 中 `grill-me` 指向的 `/grilling` 是悬空引用，Codex 侧两个都在。**未入库、也没有拉取命令**——本机这两份副本是当前唯一副本。 |

- **后续处置选项**：定位到公开上游后转为「按需拉取」；或确认属自用后移入 `my-Skills/`，由本仓库托管并去掉对 `~/.codex/skills/` 的依赖。

## 他人 / 外部 MCPs

| MCP | 作用 | 来源 | 可用程度 |
|---|---|---|---|
| `slepp-ssh-mcp` | stdio MCP server，包装本机 OpenSSH（ssh/scp/rsync），给 Agent 17 个工具：一次性远程执行（`ssh_exec`）、持久交互会话（PTY + transcript + 可选 tmux 实时旁观，支持 `session_name` 跨调用/跨会话复用）、端口转发（独立工具便于权限门控）、远程文件读/建/改/搜（`ssh_view`/`ssh_create`/`ssh_edit`/`ssh_grep`/`ssh_glob`，对齐本地文件工具语义）。零第三方运行时依赖（纯 Python 标准库实现 JSON-RPC/MCP），直接复用本机 `~/.ssh/config`、密钥、ProxyJump。 | [slepp/ssh-mcp](https://github.com/slepp/ssh-mcp)（作者 Stephen Olesen，加拿大，GitHub 2008 年注册）；MIT；PyPI 包名 `slepp-ssh-mcp`，v0.2.0，拉取 commit `28834a8`。 | 外部可用（已实测）：**仅 POSIX**——在 WSL Ubuntu（Python 3.14）114/114 测试全过 + stdio 握手/`tools/list` 冒烟通过；Windows 原生不可用（会话依赖 `os.openpty`/进程组信号，本机直跑 83 errors + 5 failures），Windows 上须经 WSL 运行。要求 Python 3.10+、本机 `ssh`/`scp`，`rsync` 仅 `ssh_sync` 需要，`tmux` 可选。**已确认安全缺陷**：`extra_ssh_args` 黑名单与 README 声明不符——`ssh -F <恶意config>`（config 内 `ProxyCommand` 可致本机命令执行）与 `scp -S <恶意程序>` 均未被拦截，已在本地复现；利用前提是 Agent 已能控制本机文件/二进制，若 MCP client 只暴露 SSH 工具做权限隔离则该缺口有意义，拟向上游提 issue。其他注意：serve 循环单线程串行（无 timeout 的长 `ssh_exec` 会阻塞其他工具调用，会话本体在后台线程不受影响）；transcript 可能含密码/密钥（0600 权限但不自动清理）；`ssh_edit` 为非原子两次往返读写。完整审查记录（来源核验、实测数据、绕过复现）见 `other-MCPs/slepp-ssh-mcp/LOCAL-REVIEW.md`。入库保留 `README.md`/`LICENSE`/`pyproject.toml`/`src/`/`tests/`，剥离 `.github/` CI 与发布脚本。 |

## 已剥离的外层来源

- `slepp/ssh-mcp`：来源为 [slepp/ssh-mcp](https://github.com/slepp/ssh-mcp)，仓库根即 MCP 本体，只保留 `README.md`/`LICENSE`/`pyproject.toml`/`src/ssh_mcp/`/`tests/` 到 `other-MCPs/slepp-ssh-mcp/`；外层 `.github/`（CI/发布 workflow）与 `.gitignore` 已剥离。

- `hugohe3/ppt-master`：来源为 [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master)，只保留 `skills/ppt-master/` 到 `other-Skills/ppt-master/`。
- `white0dew/XiaohongshuSkills`：来源为 [white0dew/XiaohongshuSkills](https://github.com/white0dew/XiaohongshuSkills)，仓库根即真实 Skill，只保留 `SKILL.md`/`requirements.txt`/`config/accounts.json.example`/`scripts/` 到 `other-Skills/xiaohongshu-skills/`；外层 `README.md`/`LICENSE`/`AGENTS.md`/`.github`/`docs`/`images`/`public`/`assets`/`todo.md` 已剥离。
- `khazix-skills/`：来源为 [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills)，只保留其中 `aihot`、`hv-analysis`、`khazix-writer`、`neat-freak`、`storage-analyzer` 到 `other-Skills/`。
- `garden-skills/`：来源为 [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills)，只保留其中 `beautiful-article`、`gpt-image-2`、`kb-retriever`、`web-design-engineer`、`web-video-presentation` 到 `other-Skills/`。

- `cheneternity/Zotero-Analytical-Workflow-Skills`：来源为 [cheneternity/Zotero-Analytical-Workflow-Skills](https://github.com/cheneternity/Zotero-Analytical-Workflow-Skills)；**上游无 LICENSE 文件**。真实 Skill 位于 `skills/<name>/`（共 7 个），只保留这 7 个子目录到 `other-Skills/<name>/`；`templates/`、`tools/` 是这 7 个 Skill 的共享运行时依赖（正文用 `../../templates/`、`tools/` 相对路径引用），因此保留到**仓库根**而非任一 Skill 目录内。已剥离：`.github/`（CI）、`INSTALL.md`、`README.md`（上游安装与宣传说明）、上游 `.gitignore`、`tests/test_portability.py`（274 行，断言上游 `skills/` 布局，扁平入库后必失败）、`tools/check_retrieval_sync.py`（同样是上游 release 同步资产）。`config.example.toml` 保留在根，作为 `tools/init_vault.py` 生成 `config.toml` 的模板。

- `wheresryan22/anatomy`：来源为 [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy)，仓库根即真实 Skill，保留 `SKILL.md`、`LICENSE`、`CHANGELOG.md`、`kit/`、`references/`、`scripts/`、`agents/`、`evals/`、`tests/` 与 `examples/` 下全部源码到 `other-Skills/anatomy/`（132 文件 / 1.9 MB）；剥离 `.github/`（CI + 宣传截图）、`README.md`、`CONTRIBUTING.md`、`CODE_OF_CONDUCT.md`、`SECURITY.md`、`.gitignore`、`.gitattributes`，以及 `examples/` 下上游已提交的 16 个构建产物 `.html` 与 9 个 `.pdf`（约 25.7 MB）——两者分别由 `build.mjs` 与 `scripts/print.mjs` 重新生成，保留源码即可完整复现。

## 外部来源刷新记录

| 日期 | 来源 | 拉取 commit | 入库内容 |
|---|---|---|---|
| 2026-06-14 | [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | `4e57f2f7`（2026-03-20，`refactor: migrate to skill-based architecture` — **首次入库 commit，已修正历史错误 `a0d6243`**） | `ppt-master`（v2 时代串行 pipeline；542 行 SKILL.md） |
| 2026-06-14 | [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills) | `9c315d7` | `aihot`、`hv-analysis`、`khazix-writer`、`neat-freak`、`storage-analyzer` |
| 2026-06-14 | [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills) | `fbd6453` | `beautiful-article`、`gpt-image-2`、`kb-retriever`、`web-design-engineer`、`web-video-presentation` |
| 2026-07-24 | 来源待确认（[letsgetai/agent-skills](https://github.com/letsgetai/agent-skills)，入库时 GitHub 返回 404） | 无法核验 | `autoresearch` |
| 2026-08-02 | 作者 Yihao；[Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)；Apache-2.0 | `d491544`（2026-07-28） | `video-shotcraft`；仓库根目录即真实 Skill，未保留外层仓库壳 |
| 2026-08-08 | [white0dew/XiaohongshuSkills](https://github.com/white0dew/XiaohongshuSkills)；MIT（Copyright 2026 angiin） | `8536136`（2026-08-08） | `xiaohongshu-skills`；仓库根即真实 Skill，仅保留 `SKILL.md`/`requirements.txt`/`config/accounts.json.example`/`scripts/` |
| 2026-08-24 | [slepp/ssh-mcp](https://github.com/slepp/ssh-mcp)；MIT；PyPI 名 `slepp-ssh-mcp`（本仓库首个 MCP 入库） | `28834a8`（v0.2.0，2026-07-09） | `slepp-ssh-mcp` 入 `other-MCPs/`；保留 `README.md`/`LICENSE`/`pyproject.toml`/`src/`/`tests/`，剥离 `.github/` |
| 2026-08-26 | [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills) | `7a5c493`（HEAD） | `neat-freak` 升至 v3.0（+evals/ 11 fixture、`references/{governance,verification}.md`、`scripts/audit-inventory.sh`）、`aihot` 升至 v1.5.4（+`README.md`/`LICENSE`/`install.sh`/`manifest.sha256`/`references/{api,errors,sync}.md`、`agents/openai.yaml`，frontmatter 加 `metadata.version`） |
| 2026-08-26 | [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills) | `aaf9a82`（HEAD） | `web-design-engineer` 升至 v1.3.0（manifest 1.2.2 → 1.3.0；+`agents/openai.yaml`；`references/` 增 5 个文档：block-library / browser-acceptance / design-calibration / failure-patterns / redesign-protocol） |
| 2026-08-26 | [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)；Apache-2.0 | `d9ffa6d3`（HEAD） | `video-shotcraft` 同步到上游 HEAD；新增 `demos/` 镜头参考实现、`gallery/` 海报与源、`jianying-export/` 剪映工程导出（5 文件）、`assets/lib/ClipCard.tsx`、`assets/scripts/smoke-render-demos.py`、`package.json`/`package-lock.json`；副本 ~53M / 889 文件（已排除上游 `.git/` 184M） |
| 2026-10-02 | [cheneternity/Zotero-Analytical-Workflow-Skills](https://github.com/cheneternity/Zotero-Analytical-Workflow-Skills)；**无 LICENSE 文件**（README 未声明许可） | `6b3202cfb74b9221c3b8048b1dab99e0a294a496`（2026-09-30，`Merge pull request #4 from cheneternity/fix/portable-public-release`） | 7 个 Skill 入 `other-Skills/`（`research-vault-{ingest-orchestrator,knowledge-maintainer,literature-retrieval}`、`zotero-{analytical-writer,collection-manager,data-fetcher,fulltext-archiver}`）+ 共享 `templates/`、`tools/`、`config.example.toml` 入仓库根；剥离 `.github/`、`INSTALL.md`、`README.md`、上游 `.gitignore`、`tests/`、`tools/check_retrieval_sync.py` |
| 2026-08-26 | [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master)；MIT；作者 `hugohe3` | `ebd74d1f`（HEAD，v5.0.0） | `ppt-master` 全目录同步到上游 `skills/ppt-master/` 子目录；**架构级重写**：v2 串行 pipeline（542 行 SKILL.md）→ v5 路由式（79 行 + `workflows/routing.md` + `profiles/` + `stages/` + `governance/`）；新增 `scripts/attribution_guard.py`（SKILL.md 第 2 步硬性 gate）、15 个 references、5 类新模板（styles/decks/scaffolds/schemas/sounds）、6 个 brand；副本 ~95M / 12,925 文件（仅拷贝 Skill 子目录，未拷上游仓库根） |
| 2026-11-14 | [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy)；MIT；作者 `wheresryan22` | `1482e84`（HEAD，2026-10-18） | `anatomy` 入 `other-Skills/`；仓库根即真实 Skill；剥离外层壳与 25.7 MB 可再生构建产物，入库 132 文件 / 1.9 MB；zcode / codex(ChatGPT) / minimax code 三处 junction 挂载 |

## 后续待办

- 后续每新增一个外部 Skill/MCP，都先记录来源再删除外层仓库壳。
- `anatomy` 的示例页面（`.html`）与 PDF 未入库（上游已提交且可由 `build.mjs` / `scripts/print.mjs` 重新生成，入库时按仓库规则剥离以避免 25.7 MB 生成物入 git）；使用示例前先跑 `node examples/<name>/build.mjs`（加 `--light` 出浅色版）重建页面。证据与复现命令见 [docs/source-verify-anatomy-2026-11-14.md](docs/source-verify-anatomy-2026-11-14.md)。
- `archify` 按「按需拉取」管理：本体不入库，需要时重跑登记里的 `npx skills add tt-a1i/archify -g`；本机副本当前落后上游 `main` HEAD（16 个文件），以 HEAD 为最新判据。若后续改主意要入库本体，先在 `doing/` 建工作副本并按发行裁剪规则定保留范围。
- `grill-me` / `grilling` 未入库且上游未定位：本机唯一副本在 `C:\Users\c\.codex\skills\`。要长期使用就先定位公开上游转为「按需拉取」，或确认属自用后移入 `my-Skills/`；同时解决 ZCode 侧只链接了 `grill-me`、导致 `/grilling` 悬空的问题。
- 仓库每次更新 `other-Skills/` 后，手动同步刷新 `C:\Users\c\.codex\skills\` 的对应实体副本（Codex 侧不随仓库自动更新）；2026-09-19 已同步 `aihot`、`neat-freak`、`web-design-engineer`、`ppt-master`。备份 `C:\Users\c\.codex\skills-backup-2026-09-19\`（65M）确认无误后可删除，删前若需要 v2 时代的 `招商银行` / `重庆大学` 等品牌模板需先取出。
- `slepp-ssh-mcp` 的 `extra_ssh_args` 黑名单绕过（`ssh -F` / `scp -S`）拟向上游提 issue，提交后在此登记链接。
- 在 `doing/paper-deep-analyse/` 中继续优化 `paper-deep-analyse`，满意后再替换正式目录。
- 持续评估 `paper-deep-analyse` 的满意度，尤其是报告质量、执行成本和自检流程。
- 2026-08-26 已完成 `docs/others-skills-version-check-2026-08-26.md` 中建议的优先级刷新（`neat-freak` v3.0、`web-design-engineer` v1.3.0、`aihot` v1.5.4、`video-shotcraft` HEAD）；同步证据与残留风险见 `docs/sync-others-skills-2026-08-26.md`。
- `doing/.env` 违规已消解（2026-09-19 复查）：`doing/` 当前只含 `paper-deep-analyse/`，磁盘与 git 历史中都没有 `.env`；`git log --all --name-only` 显示本仓库从未提交过 `.env`，仓库内仅有上游 Skill 自带的 `.env.example`。当时记录的 7 个「与上游 HEAD 字节相同」的 Skill 结论保留在 [docs/others-skills-version-check-2026-08-26.md](docs/others-skills-version-check-2026-08-26.md)。`ppt-master` 入库 commit 重核已完成（已修正为 `4e57f2f7`，2026-03-20）。
- 2026-08-26 已完成 `ppt-master` v5.0.0 架构级同步（1740 文件 / +207k -37k 行），下游调用方需按 routing.md + profiles/* 重新对照流程；v2 时代的 8 个 workflows（create-brand/customize-animations/generate-audio/live-preview/resume-execute/topic-research/verify-charts/visual-review）在 v5 中被路由表替代，调用方式变化。
