# ResearchVault 系列本地化（local-1.0）——适配 笔记一号 vault

日期：2026-10-03　　基础：commit `5756c4f`（上游 `cheneternity/Zotero-Analytical-Workflow-Skills` @ `6b3202cf`，2026-10-02 入库）　　决策：用户选 B（改造 Skill 适配自有 vault 布局，不迁移 vault 目录）

## 目录映射（本次本地化的核心）

| 上游 canonical | 本机 vault（`E:\DocumentMark\笔记一号`） | 说明 |
|---|---|---|
| `01knowledge/` | `知识库/` | 新建（含 `.meta/claims`、`.meta/gaps`、`_index`） |
| `02vault/` | `论文笔记/` | 已有目录，现有 2 篇笔记原地不动；新增 `_index/` |
| `03fulltext/` | `论文全文/` | 新建；已加入 vault `.gitignore`（机器产物可再生） |
| `模板/` | `模板/` | 原本同名；新增 `知识库模板/`（6 个模板）与融合版 `论文精读模板.md` |

`学习笔记/`、`项目笔记/`、`测试/` 与流水线无关，未触碰。

## Skill 正文与工具的改动

1. **目录名重映射 74 处**（`01knowledge→知识库`、`02vault→论文笔记`、`03fulltext→论文全文`），覆盖 14 个文件：7 个 SKILL.md、orchestrator 的 system-architecture/validation-contract、knowledge-maintainer 的 knowledge-schema、retrieval 的 retrieval-routing、knowledge validator 脚本、`tools/check_environment.py`、`tools/init_vault.py`、`tools/validate_research_vault_literature_links.py`、`templates/知识库模板/README_知识库模板说明.md`。改后 `rg "01knowledge|02vault|03fulltext"` 零残留。
2. **逃逸路径绝对化**（skill 以 Junction 挂到 `C:\Users\funnyWang\.zcode\skills\` 后，`../../templates/`、`tools/` 相对引用无法解析）：writer 的 fallback 模板、knowledge-maintainer 及 knowledge-schema 的模板目录、orchestrator 的 runner/validator 位置、data-fetcher 的 fetch 脚本，共 5 处改为 `D:/SkillsStorege/...` 绝对路径。skill 内部引用（`references/...`）保持相对。
3. **zotero-analytical-writer 语义编辑**：强制章节序（`基本信息→…→我的判断`）改为**仅在 bundled fallback 作为结构权威时生效**；vault 自有精读模板为权威时按该模板的章节序与字段位置走。frontmatter 规则同步放宽：7 个结构化字段（theme 等）在 fallback 里是 frontmatter、在 vault 模板里是 Dataview 内联 `[key:: value]`，两种位置都算 machine-readable，保留所选模板的既有位置。
4. **zotero-fulltext-archiver 增加本地后端说明**：`tools/run_pymupdf_markdown.py`（pymupdf4llm，无网络无 GPU，`page_mapping: direct`）；检测到机翻源 PDF（GPT-Academic 横幅等标记）时 status 带 `source_warning`，此类 PDF 不得作为原文证据层归档。
5. **新增 `tools/run_pymupdf_markdown.py`**：镜像 `run_mineru_production.py` 契约——单只读 PDF 进、新输出目录（拒绝覆盖）、SHA-256 溯源、逐页 `<!-- page N -->` 标记、图片抽到 `images/` 并核验引用可解析、`production-status.json`。实测 MPSI（20 页机翻版）：`PYMUPDF_COMPLETED_CLEAN`，34 图 0 缺失，`source_warning` 正确触发。
6. **仓库 `config.toml`**（gitignored）：`vault_root = "E:/DocumentMark/笔记一号"`、`zotero_data_dir = "C:/Users/funnyWang/Zotero"`。

## vault 侧改动（E:\DocumentMark\笔记一号）

- `模板/论文精读模板.md`：**融合模板**（本次新增）。结构 = 用户 Zotero笔记模板 的正文骨架（精读卡片 10 个内联字段含 strength/weakness/credibility、摘要、关键数据与图示、我的笔记）+ 上游模板的分析深度（方法概述/方法分析、数据来源、主要发现-原文引用配对）+ 身份交接字段（`zotero_key`/`pdf_key`/`fulltext_path`）。与 fallback 同名，消除「vault 自己的精读模板」发现歧义；`Zotero笔记模板.md`（nunjucks 导入模板）原样保留，两者职责不同。
- `知识库/`、`论文笔记/_index/`、`论文全文/`、`模板/知识库模板/`（6 文件）：`init_vault.py` 创建（只补缺）。
- `.gitignore` 追加 `论文全文/`。

## 挂载

7 个 skill 以 **Junction** 挂到 `C:\Users\funnyWang\.zcode\skills\<name>` → `D:\SkillsStorege\other-Skills\<name>`（SymbolicLink 需管理员权限，本机策略下 Junction 等效且免提权；与目录内既有 JUNCTION 条目一致）。全部 `SKILL.md` 经链接可达。

## 验证记录（2026-10-03）

- `python tools/check_environment.py`：**RESULT: PASS (0 failures)**（仅 MinerU 两项 WARN——本地用 pymupdf4llm 后端，属预期）。
- `validate_research_vault_literature_links.py --vault <真实 vault>`：PASS（5 notes, 0 errors）。
- `validate_research_vault_knowledge.py --vault <真实 vault>`：PASS（0 pages + NO_PAGES 警告，知识层尚空，符合预期）。
- runner 全量转换实测见上。
- `py_compile` 全部工具通过。

## 首次真实单篇 ingest（2026-10-03，MPSI）

- **上游脚本 bug 修复**：`tools/zotero_readonly_fetch.py:71` 的附件查询 `SELECT a.key ... FROM items i JOIN itemAttachments a USING(itemID)` 在 Zotero 7 schema 上必然抛 `no such column: a.key`（key 在 `items` 表，不在 `itemAttachments`）。改为 `JOIN items i ON i.itemID = a.itemID` 取 `i.key`。修复后 `--key E477MS92` 完整返回身份/收藏夹/附件字段。
- **源 PDF 修复**：查明附件 `9RH9NS8J` 是**链接型附件**（path=`attachments:_originals/MPSI_....pdf`，基目录 `E:\MyWorkSpace\PaperSpace`），链接目标即机翻版。已把 arXiv 2412.07222 英文原版（18 页，4.77MB，sha256 `053bc476...`）写入同一路径，机翻版保留为同目录 `... - 中文机翻版.pdf`。**数据库零写入**。
- **最小闭环实测**：fetch（脚本）→ fulltext（`run_pymupdf_markdown.py`：18 页 11 图 0 缺失，无 source_warning）→ 归档 `论文全文/01 图像超分辨率 SR/E477MS92.md`（含 pdf_sha256）→ 笔记加法式补 `zotero_key`/`pdf_key`/`fulltext_path` + 全文链接 → `validate_research_vault_literature_links.py` PASS（1 fulltext, 0 errors）。
- **证据核对**：笔记中 ×4 DAT/MPSI 全行数字（26.64/26.71 等）与 ×2 Manga109（DAT 39.49 > MPSI 39.47）在英文原版全文中逐项命中。
- 注意：Zotero 重启后该附件即显示英文版；`.zotero-ft-cache` 内仍是旧机翻缓存，待 Zotero 重建全文索引后自愈。

## 已知边界与遗留

- **源 PDF 卫生问题（最重要遗留）**：MPSI 的 Zotero 附件 `9RH9NS8J` 存储目录里已无 PDF 文件，`.zotero-ft-cache` 与 `_originals` 副本都是 **GPT-Academic 机翻版**（glm-4-air）。英文原版（arXiv:2412.07222）需拉回 Zotero 后才能做正式全文归档；其余论文入库前同样应确认是原版。runner 的 `source_warning` 是防线，但根治靠补原版。
- 上游更新需重新移植本文件的改动清单（上游活跃，2026-09-30 刚合 PR #4）；移植时对照本文第 1–4 条。
- "MinerU Fulltext" 作为层概念名保留在 skill 措辞中；本地实际后端是 pymupdf4llm，两者语义等价（该层 = 转换后的全文 Markdown）。将来需要公式级还原或处理扫描件时，可再加 MinerU API runner，接口与现有 runner 一致。
- 现有 2 篇笔记（MPSI、CATANet）未加 `zotero_key`/`fulltext_path` 身份字段，未改一字；需要时由 writer 按更新路径补。
