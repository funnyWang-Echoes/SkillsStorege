# 2026-11-14 `wheresryan22/anatomy` 来源核验与入库

- **日期**：2026-11-14
- **触发原因**：用户要求把 https://github.com/wheresryan22/anatomy 加入本仓库（若体积过大则只做来源登记），并安装到本地 harness
- **会话**：main session（本机 `C:\Users\funnyWang\`，仓库 `D:\SkillsStorege\`）
- **结论**：来源核验通过；**入库**（非「只登记」），本体剥离可再生构建产物后 132 文件 / 1.9 MB

## 1. 来源核验（GitHub API 实证）

`GET https://api.github.com/repos/wheresryan22/anatomy`：

| 字段 | 值 |
|---|---|
| `full_name` | `wheresryan22/anatomy` |
| `id` | 1410124849 |
| `owner.login` / `owner.id` | `wheresryan22` / 96392276 |
| `description` | An agent skill for creating detailed, interactive isometric illustrations of real-world machines and complex systems. Generates polished SVGs with optional WebGL shaders and 3D effects. |
| `license.spdx_id` | `MIT`（有独立 `LICENSE` 文件，1061 B） |
| `stargazers_count` / `forks_count` | 27,205 / 2,301 |
| `default_branch` | `main` |
| `created_at` / `pushed_at` | 2026-10-08 / 2026-10-18 |
| `size` | 12,817 KB（GitHub 打包后的仓库大小） |
| `homepage` | https://skills.wheresryan.sh/anatomy |
| `topics` | agent-skill, open-source, svg, vizualization |

- 拉取 commit：`1482e8469b0a9e0d8cc18ea2740a01423d29ae80`
  （`Printable sheets: A4 and Letter PDFs from any figure (#126)`，2026-10-18，上游 HEAD）
- 仓库根**直接包含 `SKILL.md`**（33,589 B），符合「真实 Skill 目录」判定标准，无需再剥外层壳找子目录。
- `SKILL.md` frontmatter：`name: anatomy`、`license: MIT`、`compatibility: Written for Claude Code; also runs in Antigravity, OpenCode, Codex and MiniMax Code. Needs Node.js 20.10+, and Chrome or Chromium for the checks.`

## 2. 体积实测（浅克隆 `git clone --depth 1` 后统计）

```
total files: 173          （不含 .git/）
total bytes: 27,648,351   （≈27.6 MB）
```

按一级目录拆分：

| 目录 | 体积 | 文件数 | 性质 |
|---|---|---|---|
| `examples/` | 26,014,480 B | 63 | 8 个示例；其中 25.3 MB 是已提交的构建产物 `.html` / `.pdf` |
| `kit/` | 704,017 B | 16 | kit 本体（iso-kit / lathe / tube / turn / gl / audit…） |
| `references/` | 310,151 B | 10 | 参考文档（craft / kit / verify / webgl / 3d / motion / print / publish / react / walkthrough） |
| `scripts/` | 329,308 B | 59 | 构建、打印、截图、CDP 驱动与测试 |
| `.github/` | 162,907 B | 10 | CI + issue 模板 + 宣传截图 |
| `tests/` | 27,143 B | 4 | React 渲染 fixture |
| `evals/` | 8,226 B | 1 | eval 定义 |
| `agents/` | 120 B | 1 | `openai.yaml` |
| 根文件 | 90,704 B | 7 | `SKILL.md`、`LICENSE`、`CHANGELOG.md`、`README.md`、`CONTRIBUTING.md`、`CODE_OF_CONDUCT.md`、`SECURITY.md`、`.gitignore`、`.gitattributes` |

## 3. 入库判定：为什么不是「太大，只登记」

- 整仓 27.6 MB **不是**体积红线问题：本仓库既有先例 `ppt-master` ≈ 95 MB / 12,925 文件、`video-shotcraft` ≈ 53 MB / 889 文件，均已入库。
- 真正的体积来源是 `examples/` 下**已提交的构建产物**，而非 Skill 本体。剥离后本体仅 1.9 MB，与仓库其他 `other-Skills/` 量级一致。
- 因此按「入库」执行，而不是登记为「按需拉取」。

## 4. 剥离与保留清单

**保留**（132 文件 → `other-Skills/anatomy/`）：

`SKILL.md`、`LICENSE`、`CHANGELOG.md`、`kit/`、`references/`、`scripts/`、`agents/`、`evals/`、`tests/`、`examples/` 下全部源码（`.mjs` / `.js` / `.ts` / `.tsx` / `.css`）

**剥离**（41 文件 / 约 25.7 MB）：

- `.github/`（CI workflow + issue 模板 + 4 张宣传 webp）
- `README.md`（宣传/安装说明）、`CONTRIBUTING.md`、`CODE_OF_CONDUCT.md`、`SECURITY.md`
- `.gitignore`、`.gitattributes`
- `examples/` 下上游已提交的 **16 个 `.html`** 与 **9 个 `.pdf`**

剥离 `.html` / `.pdf` 的依据（可再生，非本体）：

- `examples/arcade-cabinet/build.mjs:711-712`、`examples/dial-indicator/build.mjs:274-275`、`examples/desk-computer/build.mjs:433-434` 均以 `writeFileSync` 写出同名 `.html`；
- `scripts/print.mjs:197-204` 的 `printPdf()` 通过 `chrome --print-to-pdf` 生成 `.pdf`；
- 上游 CI 有 "Committed pages are unchanged" 步骤，说明提交进仓库的页面就是 `build.mjs` 的输出，源码即充分条件。

## 5. 校验

**逐文件 SHA-256 比对（入库副本 vs 上游浅克隆）**：

```
checked=132  mismatch=0
```

**重建一致性**（在浅克隆内跑 `node examples/dial-indicator/build.mjs` 与 `node examples/desk-computer/build.mjs`，随后 `git status --short`）：

```
(空输出 —— 重建产物与上游已提交页面逐字节一致)
```

**构建冒烟**：

```
node examples/dial-indicator/build.mjs   → wrote dial-indicator.html      exit=0
node examples/desk-computer/build.mjs    → wrote desk-computer.html       exit=0
dial-indicator.html 133.3 KB（6 个 <svg>、2 个 <script>）
desk-computer.html  231.8 KB
```

## 6. 运行前提（本机实测）

| 要求 | 来源 | 本机 | 结论 |
|---|---|---|---|
| Node.js ≥ 20.10 | SKILL.md `compatibility` | v22.16.0（npm 10.9.2） | ✓ |
| Chrome / Chromium | SKILL.md `compatibility` | `C:\Program Files\Google\Chrome\Application\chrome.exe` 存在 | ✓ |
| 第三方依赖 | README「No dependencies」/ 无 `package.json` | 无 `package.json`，kit 只用 Node 内置模块 | ✓ 零依赖 |

## 7. 上游测试套件实测（`node --test scripts/*.test.mjs`，45 个测试文件）

```
# tests 270
# pass 262
# fail 8
# duration_ms 100633
```

8 个失败全部是**环境原因，与本次入库无关**（入库文件与上游逐字节一致，见 §5）：

| 失败项 | 数量 | 原因 |
|---|---|---|
| `react-dots-opacity` / `react-readout-first-write` / `react-readout-target` / `react-solid-seamless` / `react-visibility-target` | 5 | `MODULE_NOT_FOUND: 'typescript'` / `'esbuild'`——上游 CI 会先 `npm install --prefix <tmp> react@19.3.0 react-dom@19.3.0 typescript@5.9.3 esbuild@0.28.2`，本机未装这些测试依赖 |
| `capture/drive/turn-check removes its profile when Chrome exits before startup` | 3 | `ENOENT ... profile.txt`——Windows 上 Chrome 启动竞态（上游 CI 只跑 `macos-latest`） |

其余 262 项（含 kit 几何审计、遮挡顺序、SVG 属性、线型等）全部通过。

## 8. 附带发现

- 本仓库同步核验：`git fetch origin --prune` 后 `git rev-list --left-right --count origin/master...HEAD` = `0	4`，即**本地内容不落后远端，但本地领先 4 个未推送的提交**（`090623d`、`a61532a`、`5756c4f`、`b3981dc`）。
- 工作区存在未跟踪目录 `.zcode/`（ZCode 的 plan 缓存），非仓库内容。

## 9. 残留风险与下一步

- **示例页与 PDF 未入库**：需要直接查看渲染结果时，先跑 `node examples/<name>/build.mjs`（加 `--light` 出浅色版）重建 `.html`，需要 PDF 时用 `node scripts/print.mjs`（走本机 Chrome 导出）。
- **上游更新需按 §4 清单重新移植**：保留清单未变时，重新浅克隆并重复「剥离 41 文件」即可；剥离规则固定，不依赖人工挑拣。
- 本机未安装 `typescript` / `esbuild`，React 相关 5 项测试无法本地跑通；如需全绿，按上游 CI 的方式在临时前缀安装这 4 个包后再跑 `node --test scripts/*.test.mjs`。
- 4 个未推送提交仍在本机，是否推送远端需用户决定。
