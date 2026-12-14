# 安装目录重装：diagram-design + lieflat-charts（2026-12-14）

- **日期**：2026-12-14
- **类型**：sync
- **触发原因**：拉取远端改写后的 `master`（`a9fea53f`）后确认，本地独有提交 `0e80023` 不在新历史里。该提交把 `diagram-design` 与 `lieflat-charts` 以裁剪形态入库；按 2026-12-13 起的新规则，他人 Skill 只放安装目录 `other-Skills/`、不追踪、不剥离。用户选择按新规则完整重装这两个 Skill。
- **执行人**：main session（ZCode），仓库 `E:\SkillsStorege`。

## 执行

| Skill | 上游 | 上游 commit | 文件 / 大小 | 安装方式 |
|---|---|---|---|---|
| `diagram-design` | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) `skills/diagram-design/` | `049fc8b`（2026-12-13T23:02:43Z） | 342 / 6,226 KB | `python tools/install_skill.py cathrynlavery/diagram-design --path skills/diagram-design`，git HTTPS 走 `127.0.0.1:7890` 代理 |
| `lieflat-charts` | [larashero3-dotcom/lieflat-charts](https://github.com/larashero3-dotcom/lieflat-charts) 仓库根 | `4b4e75b`（2026-11-12T08:17:35Z） | 140 / 23,824 KB | 代理下 git HTTPS 握手失败（schannel / OpenSSL 均报 TLS EOF）；改用 `curl -x 127.0.0.1:7890` 拉 codeload tarball（`/tar.gz/4b4e75b…`），解包后 140/140 blob SHA 与上游一致，再建临时本地 git 仓库并以 `--from` 安装 |

- `lieflat-charts` 的 tarball 解包目录在系统临时目录，安装结束后未留在仓库内。`install_skill.py` 打印的 commit 是临时仓库的本地 commit `f51b141`；上游 commit 以 `4b4e75b` 为准，上表与 `Readme.md` 均记上游值。
- 重装前副本：`diagram-design` 288 文件、`lieflat-charts` 79 文件（均为 2026-10-18 的裁剪版）。重装后分别为 342、140 文件，包含上游 `docs/` 等此前被剥离的内容。

## 验证

- `diagram-design`：342/342 文件的 git blob SHA-1 与上游 `049fc8b` 的 tree 一致，0 缺失、0 不匹配。
- `lieflat-charts`：140/140 文件与上游 `4b4e75b` 的 tree 一致，0 缺失、0 不匹配。
- ZCode 侧 junction 仍指向本仓库，重装后直接读到新 `SKILL.md`：`C:\Users\c\.zcode\skills\{diagram-design,lieflat-charts}`。
- Codex 侧实体副本用 `/MIR` 同步：`diagram-design` 288 → 342 文件、`lieflat-charts` 79 → 140 文件，逐文件哈希复核同样 342/342、140/140 通过。
- `other-Skills/` 下没有 `.staging-*` / `.previous-*` 残留；`git status` 中两个目录按 `.gitignore` 的 `/other-Skills/*` 规则保持不追踪。

## 配套文档改动

- `Readme.md`：登记表「已安装」从 27 个更新为 29 个，`图示与可视化` 表新增两行，`使用注意` 增补两条，`来源说明` 表新增两个上游。
- 本文件与 [source-verify-diagram-design-lieflat-2026-10-18.md](source-verify-diagram-design-lieflat-2026-10-18.md)：后者保留 2026-10-18 的裁剪入库记录，并加一条指向本文的更新说明。
- `docs/README.md`：索引新增本文件。

## 残留风险与下一步

- `lieflat-charts` 仍是 **PolyForm Noncommercial 1.0.0**，商用需授权；部分图表依赖 CDN（Chart.js / ECharts / Google Fonts），离线需内联。
- 完整副本现在包含 20 MB 级的上游 `docs/` 宣传素材。这是新规则的直接结果；后续刷新仍应整体覆盖，不手工裁剪。
- 本次同步用本地备份分支 `backup/pre-sync-2026-12-14`（`0e80023`）保留了改写前的本地历史，`.git` 因此仍有约 118 MB 旧对象。确认无需再从旧历史取内容后，可删除该分支、过期 reflog 并 `git gc --prune=now`。
- 文档与登记已完成，但提交只落在本地，未推送。
