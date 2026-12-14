# 来源核验与入库：diagram-design + lieflat-charts（2026-10-18）

> **2026-12-14 更新**：本文记录的是 2026-10-18 的裁剪入库形态。安装目录改为不追踪后，两个 Skill 已按 `tools/install_skill.py` 从上游完整重装，下文「剥离」与「入库判定」只作历史记录，当前形态见 [sync-install-dir-diagram-lieflat-2026-12-14.md](sync-install-dir-diagram-lieflat-2026-12-14.md)。

- **日期**：2026-10-18
- **触发原因**：用户要求安装 `https://github.com/cathrynlavery/diagram-design` 与 `https://github.com/larashero3-dotcom/lieflat-charts` 两个 Skill。
- **执行人**：main session（ZCode）。
- **结论**：两个 Skill 均已核验通过并入库 `other-Skills/`，已安装到 ZCode（junction）与 Codex（实体副本）。

## 来源证据（GitHub API，2026-10-18 查询）

### cathrynlavery/diagram-design

- URL：<https://github.com/cathrynlavery/diagram-design>，MIT License，官网 <https://diagramdesign.dev>。
- 仓库创建 2026-04-16，最新 push 2026-10-16，57,338 stars，仓库标称 size 37,010 KB。
- main HEAD：`550fd66edff058bc73056c3416b76d69cfe865ba`（2026-10-16T19:42:45Z，`chore(release): bump plugin manifests to 2.6.110`）。
- Skill 本体在 `skills/diagram-design/` 子目录（SKILL.md frontmatter `name: diagram-design`、`license: MIT`、`metadata.version: "2.6"`），仓库根是面向 Claude Code/Codex/Cursor 等多 harness 的发布壳（`.claude-plugin/`、`.codex-plugin/`、`commands/`、`prompts/`、`docs/`、CHANGELOG 等）。
- 自包含性核验：`grep '\.\./' skills/diagram-design/SKILL.md` 无结果，本体不引用子目录外文件。

### larashero3-dotcom/lieflat-charts

- URL：<https://github.com/larashero3-dotcom/lieflat-charts>，**PolyForm Noncommercial 1.0.0（仅非商业）**，GitHub API License 字段为 `Other/NOASSERTION`，实际以仓库 `LICENSE` 文件为准。
- 仓库创建 2026-07-16，最新 push 2026-10-15，6,195 stars。
- main HEAD：`ed436ba56b3cbeee20b9b9966b38a9a9689e239c`（2026-10-15T10:59:30Z，`chore: add UTM params to moxt.ai links in READMEs`）。
- 仓库根直接包含 `SKILL.md`，即真实 Skill 本体；moxt.ai 出品（作者署名「躺在废墟里」）。

## 下载过程与网络故障记录

1. `git clone --depth 1` 两个仓库均失败：`schannel: server closed abruptly (missing close_notify)`、`early EOF / invalid index-pack output`，重试无效。
2. `curl` 直连 codeload tarball 也失败：exit 56（connection reset）、exit 18（partial file）；同期 GitHub API 小请求正常。
3. 发现本机 `127.0.0.1:7890` 有代理监听（git/curl 均未配置走它），改用 `curl -x http://127.0.0.1:7890 -L https://codeload.github.com/<owner>/<repo>/tar.gz/refs/heads/main` 一次成功。
4. tarball 无 `.git`，HEAD commit 以 GitHub API `commits/HEAD` 为准（见上）。

## 入库判定与剥离

### other-Skills/diagram-design/（5.8M / 288 文件）

- 保留：`skills/diagram-design/` 全量（`SKILL.md`、`assets/` 4.7M 示例图库、`references/` 908K、`scripts/` 212K）+ 上游根 `LICENSE`（MIT）副本 1 个文件。
- 剥离：仓库根 README/CHANGELOG/CONTRIBUTING/PRIVACY/SECURITY/THIRD_PARTY_LICENSES、`commands/`+`prompts/`（多 harness 斜杠命令）、`docs/`、根 `assets/`+`scripts/`、`.claude-plugin/` 等发布清单与 CI。

### other-Skills/lieflat-charts/（2.6M / 79 文件，原仓库 23M）

- 保留：`SKILL.md`、`LICENSE`（PolyForm NC）、`THIRD_PARTY_NOTICES.md`（Chart.js/ECharts/Inter 经 jsDelivr/Google Fonts 加载的第三方声明）、`agents/openai.yaml`、`catalog.md`、`presentation-catalog.md`、`report-catalog.md`、`color-presets.js`、`mono-tokens.js`、`references/`、`templates/` 2.1M、`examples/` 369K、`scripts/{validate,smoke-new-charts}.mjs`。
- 剥离：`docs/`（20M，纯 README 宣传图/GIF，SKILL.md 与 references 零引用，README 引用 31 处）、`README.md`、`README.en.md`、`.gitignore`。
- `examples/` 被三个 catalog 引用（`catalog.md:7`、`report-catalog.md:35`、`presentation-catalog.md:42`），必须保留，未按 demo 剥离。

## 验证

- `python scripts/self_check.py ../assets/example-bar.html` → **OK**；`example-architecture.html` → **OK**（`--offline` 模式报 Google Fonts 远程字体，属校验器按设计报警，非副本缺陷）。
- `node scripts/validate.mjs` → 13 项失败全部是被剥离的发布清单文件（`README.md` + `docs/assets/reports/report-01..12.png`），核心模板/预设/示例校验无失败；该清单校验在本副本上会恒定报这 13 项，属预期。
- ZCode 安装：`C:\Users\c\.zcode\skills\diagram-design`、`lieflat-charts` 为指向仓库的 NTFS junction（`mklink /J`；本会话无符号链接权限，`ln -s`/`mklink /D` 均被拒，junction 与既有条目实际类型一致），SKILL.md 可读。
- Codex 安装：`C:\Users\c\.codex\skills\{diagram-design,lieflat-charts}` 实体副本，SKILL.md 可读。

## 残留风险与下一步

- `lieflat-charts` 为**非商业许可**，商用需先获授权；部分图表依赖 CDN（Chart.js/ECharts/Google Fonts），离线场景需内联依赖。
- 两个 Skill 均只做了冒烟验证，未跑真实生成任务；首次实际使用时按各自 SKILL.md 流程实测。
- `diagram-design` 首次生成有 style guide onboarding gate，属设计行为。
- 未来刷新这两个 Skill 时直接走 7890 代理 + codeload tarball，HEAD 以 GitHub API 为准。
