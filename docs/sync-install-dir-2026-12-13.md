# 同步：安装目录首次落地与外部 Skill 评估（27 个条目）

- **日期**：2026-12-13
- **触发原因**：用户给了 3 个 GitHub 仓库（`ConardLi/garden-skills`、`elvarofficial/teardown`、`wheresryan22/anatomy`）和一张「AI Agent 核心开源 Skills 全景记忆图」（14 个 skill，来自 `cursor/plugins` 的 pstack 与 `mattpocock/skills`），要求下载分析、与仓库已有 skill 去重对比、更新过时项、功能重复的选更合适或更新的版本。同时仓库改为安装目录模式，见 [decision-install-dir-2026-12-13.md](decision-install-dir-2026-12-13.md)。
- **执行**：ZCode main session（`sess_c3033a6d-92b0-4aa2-a319-b816536eda8b`）

## 结论

**已同步，已核验通过**。安装目录 `other-Skills/` 现有 27 个条目：14 个是原有条目更新为上游完整版，13 个是新增。逐文件校验 27 个全部通过。

- 现有 14 个里**没有发现过时项**：它们来自 6 个上游仓库，全部在活跃维护，没有一个被归档或废弃，也没有被别的 skill 取代。
- 图片的 14 个 skill：**8 个原样安装，1 个换了同名的新版，5 个因约束过重或耦合过强不装**。

## 安装目录清单

全部用 `python -I tools/install_skill.py` 安装，`--from` 指向 `/tmp/upstream-check/` 下的浅克隆。

| 条目 | 上游与路径 | commit | 文件数 | 变化 |
|---|---|---|---|---|
| `aihot` | KKKKhazix/khazix-skills `aihot` | `d7d6b2b` | 7 | v1.5.4 → v2.0.0 |
| `hv-analysis` | 同上 `hv-analysis` | `d7d6b2b` | 3 | 更新 |
| `khazix-writer` | 同上 `khazix-writer` | `d7d6b2b` | 4 | 更新，+`references/quality-check.md` |
| `neat-freak` | 同上 `neat-freak` | `d7d6b2b` | 6 | v3.0 → v4.0.0，上游移除了 `evals/` |
| `storage-analyzer` | 同上 `storage-analyzer` | `d7d6b2b` | 8 | 更新，+`references/linux.md` |
| `anatomy` | wheresryan22/anatomy `.` | `1482e84` | 173 | HEAD 未变；补全 41 个此前剥离的文件 |
| `beautiful-article` | ConardLi/garden-skills `skills/beautiful-article` | `9830193` | 58 | 0.1.0 → 0.1.1（仅 README、manifest） |
| `gpt-image-2` | 同上 `skills/gpt-image-2` | `9830193` | 103 | 1.0.4 → 1.0.5（仅 README、manifest） |
| `kb-retriever` | 同上 `skills/kb-retriever` | `9830193` | 8 | 1.0.1 → 1.0.2（仅 README、manifest） |
| `web-design-engineer` | 同上 `skills/web-design-engineer` | `9830193` | 39 | 1.3.0 → 1.3.1（仅 README、manifest） |
| `web-video-presentation` | 同上 `skills/web-video-presentation` | `9830193` | 95 | 1.2.2 → 1.2.3；`templates/src/App.tsx` 与 `hooks/useStepper.ts` 修了空格键同时触发自动播放和跳步的 bug |
| `ppt-master` | hugohe3/ppt-master `skills/ppt-master` | `0bb7e2c` | 13103 | 5.0.0 → **6.11.0** |
| `video-shotcraft` | Vincentwei1021/video-shotcraft `.` | `904cc60` | 1229 | 889 → 1229 个文件；新增 `workbench/`、`videos/`、`shot-polish/`、`publish/` |
| `xiaohongshu-skills` | white0dew/XiaohongshuSkills `.` | `b1878cd` | 22（+1 本地缓存） | 内容未变；补全此前剥离的 README、LICENSE 等 |
| `figure-studio` | ConardLi/garden-skills `skills/figure-studio` | `9830193` | 295 | **新增**，v0.1.0 |
| `motion-showreel` | 同上 `skills/motion-showreel` | `9830193` | 115 | **新增**，v0.2.1 |
| `teardown` | elvarofficial/teardown `.` | `a91262a` | 73 | **新增**，v1.0.0 |
| `in-your-own-words` | cursor/plugins `pstack/skills/in-your-own-words` | `67f6abc` | 1 | **新增** |
| `reframe` | 同上 `pstack/skills/reframe` | `67f6abc` | 1 | **新增** |
| `sharpen` | 同上 `pstack/skills/sharpen` | `67f6abc` | 1 | **新增** |
| `bro` | 同上 `pstack/skills/bro` | `67f6abc` | 1 | **新增** |
| `correct` | 同上 `pstack/skills/correct` | `67f6abc` | 1 | **新增** |
| `tdd` | 同上 `pstack/skills/tdd` | `67f6abc` | 1 | **新增**（pstack 版，取舍见下） |
| `grilling` | mattpocock/skills `skills/productivity/grilling` | `8497ce4` | 2 | **新增** |
| `handoff` | 同上 `skills/productivity/handoff` | `8497ce4` | 2 | **新增** |
| `retro` | 同上 `skills/engineering/retro` | `8497ce4` | 2 | **新增** |
| `writing-for-agents` | 同上 `skills/productivity/writing-for-agents` | `8497ce4` | 3 | **新增**，`retro` 的依赖 |

## 图片 14 个 skill 的评估

逐个通读了上游 `SKILL.md`（含附带的 reference）。判断「约束是否过重」看五点：

1. 是否依赖同系列其他 skill 或一次性配置才能跑完整；
2. 是否写死某个 harness 的路径或专有功能；
3. 是否有强制的人工确认门或多轮审批循环；
4. 是否要求重型流程（多轮隔离实验、多模型评审、指定格式的报告）；
5. 约束本身是不是产出物的一部分（模板、检查清单、优先级阶梯）——这类约束有价值，不算过重。

| skill | 体量 | 约束评估 | 结论 |
|---|---|---|---|
| `/in-your-own-words` | 7 行 / 322 B | 一句提示词，没有流程约束。 | 装 |
| `/reframe` | 16 行 / 1346 B | 有数量要求（8~12 个术语、2~3 个邻近领域）和逐个打开链接核验；属于输出格式，需联网。 | 装 |
| `/sharpen` | 16 行 / 832 B | 四个自问加一次重写，轻量。 | 装 |
| `/bro` | 7 行 / 274 B | 一句提示词。 | 装 |
| `/correct` | 32 行 / 2510 B | 约束是修复优先级阶梯（架构 → 类型 → lint → 测试 → 文档），约束本身就是方法论。 | 装 |
| `/no-prose` | 46 行 / 4378 B | **过重**。第 3 步盲测消融：3 种条件 × 3 次隔离重复、审计原始 transcript 找泄漏、再用另一家厂商的模型盲评；并要求先应用 `principle-encode-lessons-in-structure`、按 `poteto-mode` 的 eval playbook 执行。 | 不装 |
| `/create-verification-skill` | 44 行 / 6577 B + `references/` | 写死 `.cursor/skills/verify-<app>/`，收尾指向同系列的 `/maintain-verification-skill`。本机已有官方 browser-use 插件的 `web-gui-tester`。 | 不装 |
| `/grilling` | 30 行 / 1951 B | 交互本身就是目的；事实自己查、决策留给用户的分工清楚。 | 装 |
| `/to-spec` | 75 行 / 3118 B | 正文两处写明 tracker 与标签「应由 `/setup-matt-pocock-skills` 提供，否则让用户去跑」；要求用户故事「extremely extensive」；发布前要与用户确认测试 seam。与已装的 `openspec-propose` 功能重复。 | 不装 |
| `/to-tickets` | 105 行 / 5880 B | 同样依赖 tracker 配置；第 4 步「Quiz the user」要求逐条审批、迭代到用户同意。与 openspec 的任务拆分重复。 | 不装 |
| `/tdd`（mattpocock） | 39 行 / 3965 B + `tests.md` + `mocking.md` | 「No test is written at an unconfirmed seam」是一道硬门；需要调用同系列的 `codebase-design`；description 用 `red-green-refactor` 作触发词，正文却写明重构不属于这个循环、归评审阶段。 | 换成 pstack 的同名 `tdd` |
| `/handoff` | 18 行 / 1154 B | 零依赖，写到系统临时目录。 | 装 |
| `/improve-codebase-architecture` | 71 行 / 6038 B + `HTML-REPORT.md` | **耦合过重**。要调用 `codebase-design`、`grilling`、`domain-modeling` 三个同系列 skill，依赖 `GLOSSARY.md` 与 `docs/adr/`，强制生成 Tailwind + Mermaid 的 HTML 报告并打开。 | 不装 |
| `/retro` | 44 行 / 4423 B | 七类改进维度的清单本身就是价值；只依赖 `writing-for-agents` 提供文风，已一并安装。 | 装 |

`tdd` 的同名取舍：pstack 版（3185 B）是「修 bug 先写会失败的回归测试」，明确写了「测试不划算时不硬凑」「宁可不写也不写坏测试」，且只在用户显式要求时触发。按「约束更少」的原则选它。mattpocock 版的四类反模式清单（实现耦合、同义反复、mock 漂移、水平切片）有参考价值，登记为备选。

## 去重结果

- **`grilling` 与本机的 `grill-me`**：功能相同。本机 `~/.codex/skills/grill-me` 是 49 行的自包含版本（一次问一个问题），与 mattpocock 的同名 skill 不是同一份文件（`diff` 全不同）。mattpocock 的 `grilling` 是新版（2026-07-16 起按轮次批量提问），选它。
- **「来源待确认」的 `grill-me` + `grilling`**：2026-09-19 的记录（[source-verify-grill-me-2026-09-19.md](source-verify-grill-me-2026-09-19.md)）引用的 843 B 正文，与 `git show 170ad48:skills/productivity/grilling/SKILL.md`（2026-07-13）字节数相同，记录第 37、43 行引用的句子逐句一致。来源判定为 mattpocock/skills（MIT）。那对副本在另一台机器上，本次未能做完整逐字节比对。
- **`to-spec` / `to-tickets` 与 `openspec-*`**：功能重复，保留已装的 openspec。
- **`create-verification-skill` 与 browser-use 插件**：功能重复，保留官方插件。
- **khazix-skills 的两个新 skill**（`agent-cast`、`leader`）：不在用户给的范围内，只登记未安装。
- **`archify`**：上游 HEAD 已到 `e49d268`（2026-12-12），仍按「仅登记」处理。

## 事实证据

- **上游状态**（GitHub API，`curl -x http://127.0.0.1:7890 https://api.github.com/repos/<repo>`）：

  | 仓库 | 许可 | stars | HEAD |
  |---|---|---|---|
  | mattpocock/skills | MIT | 345,791 | `8497ce4` 2026-12-12 |
  | cursor/plugins | 见 pstack（MIT） | 23,730 | `67f6abc` 2026-12-13 |
  | ConardLi/garden-skills | MIT | 16,642 | `9830193` 2026-12-09 |
  | elvarofficial/teardown | MIT | 5,075 | `a91262a` 2026-10-31 |
  | wheresryan22/anatomy | MIT | 31,345 | `1482e84` 2026-10-18 |
  | KKKKhazix/khazix-skills | MIT | 23,672 | `d7d6b2b` 2026-12-09 |
  | hugohe3/ppt-master | MIT | 84,205 | `0bb7e2c` 2026-12-13 |
  | Vincentwei1021/video-shotcraft | Apache-2.0 | 26,737 | `904cc60` 2026-12-12 |
  | white0dew/XiaohongshuSkills | MIT | 3,669 | `b1878cd` 2026-12-12 |
  | karpathy/autoresearch | 无 | 102,127 | `228791f` 2026-03-26（未变） |
  | cheneternity/Zotero-Analytical-Workflow-Skills | 无 | 752 | `6b3202c` 2026-09-30（未变） |
  | slepp/ssh-mcp | MIT | 43 | `37381dd` 2026-10-15（本地 `28834a8`） |
  | tt-a1i/archify | Apache-2.0 | 109,131 | `e49d268` 2026-12-12 |

  13 个仓库 `archived` 均为 `false`。

- **逐文件校验**：对每个条目，`find` 列出全部文件后用 `git hash-object --no-filters --stdin-paths`（传绝对路径）算原始字节哈希，与 `git ls-tree -r HEAD -- <path>` 的 blob id 逐一比对。27 个条目全部一致，唯一多出的文件是 `xiaohongshu-skills/tmp/login_status_cache.json`（脚本保留的本地登录缓存）。
- **残留物**：安装目录内 `.git` 0 个、`__pycache__` 0 个、`node_modules` 0 个、`.pyc` 0 个、`.staging-*` / `.previous-*` 0 个。
- **链接连通性**：`~/.zcode/skills/anatomy`、`~/.codex/skills/anatomy`、`~/.minimax/skills/anatomy`、`~/.zcode/skills/xiaohongshu-skills`、`~/.codex/skills/video-shotcraft` 的 `SKILL.md` 均可读。
- **换行符**（`tr -cd '\r'` 计数）：`aihot/install.sh`、`video-shotcraft/package.json`、`grilling/SKILL.md`、`motion-showreel/SKILL.md`、`teardown/sims/build.mjs`、`xiaohongshu-skills/scripts/cdp_publish.py`、`ppt-master/SKILL.md` 的 CR 字节数均为 0。
- **安装脚本测试**（在 `/tmp` 的临时目录，未碰仓库）：基本安装、重复安装保留 `tmp/` 与 `.env`、丢弃 `node_modules` 并提示、稀疏克隆的 `ppt-master`（13103 个文件，12 秒）、仓库根即 skill、路径没有 `SKILL.md` 时报错并原样恢复目标、`--dry-run` 不改动安装目录、真实联网下载（3.9 秒）。

## 测量方法上的两个坑

- 本机 `grep` 是一个包装 ugrep 的 shell 函数，`grep -c $'\r'` 的结果不可靠（同一个 LF 文件时而报 0 行、时而报全部行）。数字节改用 `tr -cd '\r' | wc -c`。
- `git hash-object --stdin-paths` 在仓库内部运行时，把传入的相对路径按仓库**根目录**解析。校验安装目录时要传绝对路径。

## 残留风险与下一步

- `ppt-master` 从 5.0.0 跨到 6.11.0，`video-shotcraft` 也有大幅变动，本次只核验了文件与上游一致，没有实测运行。
- `teardown` 首次使用前要在条目里 `npm install && npx playwright install chromium`。
- `video-shotcraft` 上游的符号链接 `workbench/demosrc` 在 Windows 上存成了普通文件。
- `ppt-master` 的稀疏克隆只含 `skills/ppt-master/`，安装脚本对它成立；真实 Skill 在子目录的其他仓库未经同样验证。
- 新装的 13 个都没有链接到任何 harness，装了不等于已启用。
- 上游各自的官方安装命令（`npx skills add`、插件市场）摘自 README，没有执行过。
