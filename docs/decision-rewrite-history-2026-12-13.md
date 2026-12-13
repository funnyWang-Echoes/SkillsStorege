# 改写 git 历史，清除他人 Skill 的旧版本

- **日期**：2026-12-13
- **类型**：decision
- **触发原因**：用户要求改写 git 历史；中途明确口径为“该删就删，仓库保留干净内容”。
- **执行**：main session（ZCode，`sess_c3033a6d`），仓库 `D:\SkillsStorege`

## 事实证据

### 改写前的状态

- `master` 可达 42 个提交，时间 2026-06-14 至 2026-12-13。
- 引用 6 个：`refs/heads/master`（`638351e`）、`refs/heads/chore/check-others-skills-versions`（`087ab16`）、`refs/heads/chore/workspace-bootstrap-skill`（`d194013`）、`refs/remotes/origin/master`（`88bd01e`）、`refs/remotes/origin/chore/check-others-skills-versions`（`087ab16`），以及 Codex CLI 留下的一个检查点引用 `refs/codex/turn-diffs/checkpoints/…`，指向一棵工作区快照树 `bcb03a3a…`（不是提交）。
- `.git` 111 MB，对象 16,287 个。历史里的 blob 共 136.5 MB（未压缩），其中 `other-Skills/` 下 14 个未本地化的他人 Skill 占 132.44 MB：`ppt-master` 81.28 MB、`video-shotcraft` 46.86 MB，其余 12 个合计约 4.3 MB。

### 清除范围怎么定的

**清除**：`other-Skills/` 下 14 个路径的全部历史——`aihot`、`anatomy`、`beautiful-article`、`gpt-image-2`、`hv-analysis`、`kb-retriever`、`khazix-writer`、`neat-freak`、`ppt-master`、`storage-analyzer`、`video-shotcraft`、`web-design-engineer`、`web-video-presentation`、`xiaohongshu-skills`。

**保留**：其余全部，包括 ResearchVault 系列与 `autoresearch` 还在 `other-Skills/` 旧位置时的历史、`my-Skills/`、`doing/`、`docs/`、`Readme.md`、`AGENTS.md`、`tools/`、`templates/`、`other-MCPs/`、`myAgentsMD/`、`other-Skills/README.md`。

**有没有漏掉该清的东西**：历史里一共出现过 15,175 个不同路径，排除 14 个清除路径后按可疑模式筛查（`.env`、`*.pem` / `*.key` / `id_rsa`、`secret` / `credential` / `token` / `password`、`__pycache__`、`*.pyc`、`node_modules`、`.venv`、`*.log`、`*.sqlite`、`cookies`、`config.toml`、压缩包），零命中。保留的历史里超过 200 KB 的 blob 只有 4 个，都是 `paper-close-reading` 的精读示例 HTML，属于自有内容。历史顶层没有出现过整仓下载目录。

### 备份（`D:\SkillsStorege-history-backup-2026-12-13\`，212 MB）

| 内容 | 说明 | 验证 |
|---|---|---|
| `dot-git-pre-rewrite\` | 整个 `.git` 的原样复制 | 3,472 个文件、文件清单与原目录一致；16,287 个对象 id 逐一相同；`git fsck --no-dangling` 退出码 0；6 个引用一致 |
| `SkillsStorege-pre-rewrite.bundle` | 分支与远程跟踪引用的 bundle（105 MB） | `git bundle verify` 通过；克隆恢复测试通过，恢复出的 `master` 树为 `4e60d9e6…`，与改写前相同 |
| `filter-repo-maps\` | `commit-map`、`ref-map` 的副本 | 42 行旧→新提交映射 |

备份目录的路径比原路径长，那个 Codex 检查点引用的全路径超过 260 字符，所以给副本设了 `core.longpaths=true`，否则 git 在副本里读不到它。

### 排练

先在 `git clone --mirror --no-local` 的临时镜像上走了一遍相同流程。结果：`master` 的树不变，42 → 37 个提交，保留路径的历史深度逐一不变，镜像 102 MB → 3.3 MB，`git fsck` 通过。filter-repo 对快照树引用打印 `Unexpected object of type tree, skipping`，不会处理它，所以那个引用要在改写前单独处理。

### 执行步骤（真仓库）

1. **删除两个已并入 `master` 的本地分支** `chore/check-others-skills-versions`（`087ab16`）和 `chore/workspace-bootstrap-skill`（`d194013`）：`git rev-list --count master..<branch>` 都是 0，`git merge-base --is-ancestor` 都是 yes。连带删除远程跟踪引用 `refs/remotes/origin/chore/check-others-skills-versions` 和对应的 `branch.*` 配置节。
2. **删除 Codex 检查点引用**。删之前核对了它的快照：13,165 个文件，其中 blob 不在任何分支提交里的有 0 个，删掉不丢内容。
3. `git filter-repo 2.47.0 --force --invert-paths --path <上述 14 个路径>`。filter-repo 随后自己完成了：移除 `origin` 远程、过期 reflog、`git reset --hard`、`git gc --prune=now`。
4. 重新添加 `origin`（同一个 URL 与 fetch refspec），恢复 `branch.master.remote` / `branch.master.merge`。

git-filter-repo 装在临时目录（`pip install --target`），没有改动系统 Python 环境。

### 结果

| 指标 | 改写前 | 改写后 |
|---|---|---|
| `master` 的树 | `4e60d9e6cee1c622b840b2475d245ab386e493bd` | `4e60d9e6cee1c622b840b2475d245ab386e493bd`（相同） |
| `master` 可达提交 | 42 | 37 |
| 对象数 | 16,287 | 417（228 blob、152 tree、37 commit；没有不可达对象） |
| 历史 blob 未压缩大小 | 136.5 MB | 4.83 MB |
| `.git` 大小 | 111 MB | 2.3 MB（单个 pack 2.06 MiB） |
| 引用 | 6 个 | 1 个：`refs/heads/master`（`c2c0b08`） |
| 追踪的文件 | 146 | 146，`git status` 为空 |
| `git fsck --no-dangling` | — | 退出码 0 |

- 14 个清除路径从任何引用都不再可达（`git rev-list --all --objects` 的路径列里没有）。
- 保留路径在 `master` 上的历史深度逐一不变：`my-Skills` 7 → 7、`docs` 16 → 16、`doing` 4 → 4、`tools` 5 → 5、`templates` 2 → 2、`myAgentsMD` 4 → 4、`other-MCPs` 3 → 3、`other-Skills/README.md` 1 → 1、`Readme.md` 29 → 29、`AGENTS.md` 5 → 5。
- 安装目录（不追踪）没有动：`other-Skills/` 下仍是 27 个条目加 `README.md`，15,358 个文件。

### 被移除的 5 个提交

它们只改过被清除的他人 Skill，改写后变空，被 filter-repo 自动去掉。全部是 2026-08-26 的同步提交，内容记录在 [sync-others-skills-2026-08-26.md](sync-others-skills-2026-08-26.md)：

| 旧哈希 | 标题 |
|---|---|
| `047de35` | `chore(sync): neat-freak v3.0 from khazix-skills 7a5c493` |
| `78b2d6c` | `chore(sync): web-design-engineer v1.3.0 from garden-skills aaf9a82` |
| `b671c7b` | `chore(sync): aihot v1.5.4 from khazix-skills 7a5c493` |
| `e898ed8` | `chore(sync): video-shotcraft upstream from d9ffa6d3` |
| `7d5eeda` | `chore(sync): ppt-master v5.0.0 from hugohe3/ppt-master ebd74d1f` |

### 新旧哈希对照

所有保留下来的提交哈希都变了。完整的 42 行映射在 `.git/filter-repo/commit-map`（备份里也有一份）。常用的几个：

| 旧 | 新 | 提交 |
|---|---|---|
| `2d14ad8` | `6ca6ec2` | `init: organize skill repository`（2026-06-14，现在的根提交） |
| `089f648` | `d620cb5` | `chore: refresh external skills from upstream` |
| `6057c7e` | `44f429e` | `docs: sync Codex install copies and record harness install topology` |
| `dffce29` | `53ef865` | `docs: simplify personal agent protocol and sync three harnesses` |
| `88bd01e` | `a2d677d` | `docs: drop harness-specific subagent roles from protocol`（改写前远端 `master` 的位置） |
| `5756c4f` | `64bef6a` | `feat: import 7 ResearchVault/Zotero skills …` |
| `090623d` | `498ce24` | `fix: zotero_readonly_fetch attachment query …` |
| `99e94e3` | `f21e34f` | `refactor: move locally maintained ResearchVault and autoresearch skills to my-Skills` |
| `f462df8` | `528cc78` | `chore: make other-Skills an untracked install directory` |
| `1f930ea` | `6c97553` | `docs: register external Skills by name, link, function and install command` |
| `6c7a4be` | `06be1d1` | `chore(mcp): update slepp-ssh-mcp to upstream 37381dd` |
| `638351e` | `c2c0b08` | `docs: link same-named harness skill copies and mount new skills to this repo` |

提交说明里引用到的本仓库旧哈希由 filter-repo 自动改成了新哈希。提交说明里的上游哈希（如 `7a5c493`、`4e57f2f7`）不是本仓库的提交，原样保留。

### 文档里的哈希引用

- `docs/` 与 `Readme.md` 里引用本仓库旧提交的地方共 32 处。其中 20 处对应的提交还在，已按 `commit-map` 换成新哈希（9 个文件）。核对方法：把每个文件新旧版本里的十六进制串打码并统一换行符后比较，9 个文件全部相同。
- 另外 12 处指向上面 5 个被移除的提交，哈希无从替换，原样保留；在 `docs/README.md` 里加了一条统一说明。
- 上游仓库的哈希（如 `d7d6b2b`、`9830193`、`28834a8`）不是本仓库的提交，没有动。

## 结论

**已完成（本地与远端）**。他人 Skill 的旧版本已从 git 历史清除，`.git` 从 111 MB 降到 2.3 MB；`master` 的内容逐字节不变，自有内容的历史完整保留；仓库里只剩 `master` 一个分支，没有其他引用。改写后的历史已于同日强推到远端（用户明确授权后执行），过程见下一节。

### 推送（2026-12-13）

- 推送前 `git ls-remote origin`：远端只有两个引用，`master` 在 `88bd01e`（改写前的位置，这期间远端没有新提交），`chore/check-others-skills-versions` 在 `087ab16`。
- 两条命令都先跑 `--dry-run`；并用错误的期望值试过，`--force-with-lease` 会拒绝（`! [rejected] … (stale info)`）。
- 执行的命令和输出：

  ```bash
  git push --force-with-lease=master:88bd01e537a14f94be5200f49d0333c261d984d3 origin master
  git push --force-with-lease=chore/check-others-skills-versions:087ab162d8af3cb89d141f155089cc6aa2d09d6a origin --delete chore/check-others-skills-versions
  ```

  ```text
   + 88bd01e...76ec76b master -> master (forced update)
   - [deleted]         chore/check-others-skills-versions
  ```

  期望值是推送前远端各自引用的提交；如果远端在这期间有新提交，命令会拒绝执行。
- 推送后 `git ls-remote origin` 只剩 `refs/heads/master`（`76ec76b`）。本地 `master` 与 `origin/master` 一致，38 个提交、431 个对象，`.git` 2.3 MB，旧对象没有被拉回来。本次更新的提交在其后普通推送。

## 残留风险与下一步

1. **其他机器上的旧克隆要重新克隆**（例如 `C:\Users\c\` 那台）。旧克隆里的历史与新的不兼容，从那里推送或合并会把旧历史带回来。
2. GitHub 在强推之后不会立即回收旧对象，仓库体积统计可能要一段时间才更新；界面上通过旧提交哈希在一段时间内仍可能访问到。这次清除的是体积问题，不涉及密钥。
3. 两个备份在确认一切正常后可以删除：`D:\SkillsStorege-history-backup-2026-12-13\`（212 MB，改写前的完整历史）和 `C:\Users\funnyWang\skills-backup-2026-12-13\`（84 MB，被替换的 harness 实体副本，见 [sync-harness-repoint-2026-12-13.md](sync-harness-repoint-2026-12-13.md)）。
4. `.git/filter-repo/` 里的元数据（`already_ran`、`commit-map` 等，共几 KB）保留着；Codex 以后开新会话可能再建检查点引用，那类快照只包含当时被追踪的文件，不会再带进安装目录。
