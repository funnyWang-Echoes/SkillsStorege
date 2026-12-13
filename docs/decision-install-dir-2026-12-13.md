# 决策：仓库按 git 追踪拆分，`other-Skills/` 改为不追踪的安装目录

- **日期**：2026-12-13
- **触发原因**：用户要求把仓库按 git 追踪分类——下载来的他人 Skill 完整保留在一个安装目录里，供本机多个 agent 指向，今后不再作为 git 追踪的一部分；自己的 Skill 保持不变，继续追踪与上传。
- **执行**：ZCode main session（`sess_c3033a6d-92b0-4aa2-a319-b816536eda8b`）

## 决策内容

1. 仓库按 git 是否追踪分成两类。**追踪**：自研 Skill、深度改造的 Skill、共享依赖、规则与登记表。**不追踪**：下载来的他人 Skill 本体。
2. `other-Skills/` 作为安装目录，内容不入 git；只有一份说明用的 `README.md` 被追踪。
3. 今后他人 Skill 一律用 `tools/install_skill.py` 完整下载到安装目录，不再剥离外层仓库壳，也不提交。来源、功能与下载方式登记在根 `Readme.md`。
4. 带本地化改动的 8 个 Skill（ResearchVault 系列 7 个、`autoresearch`）必须继续追踪，因此从 `other-Skills/` 迁到 `my-Skills/`。
5. 安装目录沿用原名 `other-Skills/`、条目原地更新，使既有链接的目标路径不变。

## 决策依据

- **安装目录不能改名**：本机有 12 处链接直接指向 `other-Skills/` 内的目录。改名或挪动条目会让已安装的 Skill 静默失效。核对命令：PowerShell `Get-ChildItem <skills 目录> | Where LinkType`。

  | 位置 | 类型 | 条目 |
  |---|---|---|
  | `~/.zcode/skills/` | Junction | `anatomy`、`research-vault-*`（3）、`zotero-*`（4） |
  | `~/.zcode/skills/` | 符号链接 | `xiaohongshu-skills` |
  | `~/.codex/skills/` | Junction / 符号链接 | `anatomy` / `video-shotcraft` |
  | `~/.minimax/skills/` | Junction | `anatomy` |

- **本地化的 Skill 不能脱离 git**：ResearchVault 系列做过 local-1.0 本地化（Skill 正文加 4 个工具共 74 处目录重映射、5 处绝对路径、新增 `tools/run_pymupdf_markdown.py`），`autoresearch` 有 `LOCAL-EDIT.md` 记录的两轮改动。这些改动只存在于 git 里，放进不追踪的目录就失去备份。仓库规则原本就规定 `my-Skills/` 放“自己维护或深度改造”的 Skill。
- **搬迁成本低**：Skill 与工具正文中只有 `tools/check_environment.py:45` 一处引用 `other-Skills` 路径（`git grep -n "other-Skills"`）；共享的 `templates/`、`tools/` 留在仓库根，`../../templates/` 这类相对引用在 `my-Skills/` 下同样成立。
- **安装目录必须用原始字节**：本机 git 是 `core.autocrlf=true`（`C:/Program Files/Git/etc/gitconfig`）。没有 `eol=lf` 属性的仓库，普通克隆的工作区是 CRLF（用 `tr -cd '\r'` 实测：mattpocock 的 `tdd/SKILL.md` 39 行 39 个 CR）。安装目录脱离 git 后，带 CRLF 的 shell 脚本在 bash 下会出错。`git checkout-index` 在实验中出现过两次静默不导出，原因未查明，因此安装脚本改为 `git ls-tree` + `git cat-file --batch` 直接写 blob。

## 落地

| 提交 | 内容 |
|---|---|
| `99e94e3` | 8 个 Skill `git mv` 到 `my-Skills/`；`tools/check_environment.py` 路径改为 `my-Skills/...` |
| `f462df8` | `git rm -r --cached other-Skills`（14,378 个文件离开索引，磁盘保留）；`.gitignore` 增加 `/other-Skills/*` 与 `!/other-Skills/README.md`；加入 `tools/install_skill.py` 与占位 `other-Skills/README.md` |

追踪的文件数从 14,518 降到 140。

junction 重指：用 `[System.IO.Directory]::Delete` 只删链接本身，再 `New-Item -ItemType Junction` 指向 `D:\SkillsStorege\my-Skills\<name>`。脚本先校验全部前置条件（链接类型是 Junction、旧目标符合预期、新目标有 `SKILL.md`），全部通过才执行。重指后 7 个链接的 `SKILL.md` 字节数与搬迁前一致（9739 / 17074 / 15431 / 7208 / 4357 / 4294 / 5601 B）。

## 结论

**已同步**。`check_environment.py` 搬迁前后均为 `RESULT: PASS (0 failures)`；知识层校验器 `PASS (0 pages, 0 errors, 1 warning)`，链接校验器 `PASS (2 notes, 1 fulltexts, 0 errors)`。

## 残留风险与下一步

- git 历史里仍保留此前追踪的他人 Skill 本体。缩小仓库体积需要改写历史，未获授权，不做。
- `AGENTS.md` 新增了一条默认：新下载的 Skill 只放进安装目录，不自动链接到 harness。这是本次采用的保守做法，不是用户明确提出的规则，可按需调整。
- `other-MCPs/` 维持追踪入库，未按安装目录模式改造；用户的要求只涉及 Skill。
- 本机 `~/.codex/skills/` 下的 10 个实体副本不指向仓库，不随安装目录更新，目前全部落后。
