# AGENTS.md

本仓库用于用 Git/GitHub 管理个人自写、深度改造的 Skill，以及从他人 GitHub 下载的 Skill 和 MCP server。仓库按 **git 是否追踪** 分成两类：

- **追踪并上传**：自己的 Skill、深度改造过的 Skill、它们的共享依赖，以及规则、记录和登记表。
- **不追踪**：下载来的他人 Skill 本体。它们完整地放在安装目录里，供本机各 agent 直接指向。

Agent 在这里工作时，目标不是收集整仓素材，而是维护一份可安装、可追溯来源、可持续更新的 Skill 与 MCP 库。

## 目录约定

- `my-Skills/`：自研或深度改造的 Skill，全部追踪。每个目录直接包含 `SKILL.md`。
- `other-Skills/`：**安装目录**，不追踪。只放用 `tools/install_skill.py` 下载的他人 Skill 完整副本，一个条目一个 Skill，`SKILL.md` 在条目根目录。
- `doing/`：只放正在优化中的 Skill 工作副本；优化完成并验证后，再替换回 `my-Skills/`。
- `other-MCPs/`：只放他人来源的 MCP server 本体，追踪。
- `myAgentsMD/`：自己的跨设备 Agent 指令文件，不是 Skill 目录，不要求 `SKILL.md`。
- `docs/`：仓库级变更与同步记录。
- `templates/`、`tools/`、`config.example.toml`：`my-Skills/` 里 ResearchVault 系列的共享运行时依赖，必须与 `my-Skills/` 同层。
- 仓库根目录：只放仓库级说明、规则、来源记录和管理文件，不保留整仓下载目录。

每个 Skill 目录必须直接包含 `SKILL.md`。`SKILL.md` 藏在上游仓库的子目录里时，用 `--path` 指向那个子目录。

每个 MCP 目录必须直接包含包清单与入口（如 `pyproject.toml`/`package.json` 加源码目录）。

## 他人 Skill：下载到安装目录并登记

每次从 GitHub 获取他人的 Skill：

1. **先分析来源**：GitHub 仓库 URL、作者、License、README 摘要，并确认真实 Skill 目录。
2. **先去重**：对照 `Readme.md` 的登记表和 `my-Skills/`，功能重复时选更合适或更新的那个，并在登记表写明取舍。
3. **用脚本下载**：`python tools/install_skill.py <owner/repo> [--path <子目录>]`，装到 `other-Skills/<name>/`。脚本按上游原始字节写入，不剥离任何内容、不改换行符。
4. **登记**：在 `Readme.md` 登记 **名字、链接、功能、下载方式**，以及脚本输出的 commit。评估后决定不装的也要登记并写明原因，避免重复评估。
5. 来源不是公开 GitHub 或暂时查不到链接时，标记“来源待确认”，不要假写链接。

安装目录的约束：

- 不要用 `cp`、`git clone` 或解压的方式手工往安装目录里放文件。本机 `core.autocrlf=true`，普通克隆的工作区是 CRLF，脱离 git 后上游的 shell 脚本会出错。
- 不要手工修改安装目录里的条目，更新是整体覆盖。需要本地改动就复制到 `doing/` 改造，再放进 `my-Skills/`。
- 移动、改名或移除 `other-Skills/` 或 `my-Skills/` 里的条目前，先查本机各 harness 的 skills 目录有没有链接指向它；有就同步处理，不要留下悬空链接。Junction 按路径解析，目标一动它就静默失效。要查的目录：`~/.zcode`、`~/.codex`、`~/.cc-switch`、`~/.claude`、`~/.minimax`、`~/.codebuddy`、`~/.lingma`、`~/.reasonix`、`~/.trae-cn`、`~/.agents` 下的 `skills/`（现状见 `Readme.md` 的「本机挂载拓扑」）。删除链接只用 `[System.IO.Directory]::Delete('<链接路径>')`，对 Junction 用 `Remove-Item -Recurse` 或 `rm -rf` 会删到仓库本体。
- 新下载的 Skill 默认只放进安装目录，不自动链接到 harness；是否启用由用户决定。

## 他人 MCP 下载规则

每次从 GitHub 下载他人的 MCP，流程与 Skill 相同，判定与记录标准换成 MCP 的等价物：

1. 记录 GitHub 仓库 URL、作者、License、README 摘要、下载日期、包发布名（如 PyPI/npm 名）与拉取版本/commit。
2. 找到真实 MCP 本体：以是否直接包含包清单（`pyproject.toml`/`package.json` 等）加可运行源码为准。
3. 只把真实 MCP 本体复制到 `other-MCPs/<mcp-name>/`，目录名优先用能唯一识别来源的名字（如 `<作者>-<项目名>` 或发布包名）。
4. 删除外层仓库壳、demo、website、release 脚本、CI 配置等非本体内容；源码自带的测试保留。
5. 入库前做基本验证（如跑测试、stdio 握手冒烟），并把来源、作用、可用程度、平台限制（如仅 POSIX）、安全注意事项写入根目录 `Readme.md`。
6. MCP 会执行命令、访问网络或凭据时，必须审查其安全声明是否与代码一致，发现不符要在 `Readme.md` 明确记录。

## 自己 Skill 管理规则

自己的 Skill 放入 `my-Skills/`，来源以本地维护路径或未来 GitHub 仓库为准。深度改造过的他人 Skill 也放在这里，并在 README 写明上游来源与本地改动。README 中要写：

- Skill 作用
- 当前可用程度
- 不满意或待重构之处
- 是否依赖外部 API、模型、浏览器或本地工具

自己 Skill 可以保留脚本、schema、reference、template 等运行必需内容，但不要提交缓存、临时输出、实验产物或论文分析结果。

## Doing 工作区规则

- `doing/<skill-name>/` 是优化工作副本，不是正式发布目录。
- 从正式目录复制到 `doing/` 后，在 `doing/` 内做重构、实验和规则改写。
- 优化完成后，先验证，再用 `doing/<skill-name>/` 替换正式目录，并在 README 记录状态变化。
- `doing/` 中也不能提交缓存、临时输出、`.env`、实验产物或大体积生成结果。

## 入库检查

每次整理后至少检查：

- `my-Skills/` 每个一级 Skill 目录都有 `SKILL.md`
- 每个一级 MCP 目录都有包清单与可运行源码
- `other-Skills/` 只有 `README.md` 被追踪，每个条目根目录都有 `SKILL.md`
- 没有外层整仓目录残留在根目录
- 没有 `__pycache__`、`.pyc`、`.env`、日志、构建产物
- `Readme.md` 的登记表与安装目录、`my-Skills/` 一致
- `git status` 能清楚展示本次整理范围

## 删除边界

- 不要删除 `my-Skills/` 或 `other-MCPs/` 中的本体，除非用户明确要求。
- 移除安装目录里的条目由用户决定；执行前确认没有链接指向它，并同步更新 `Readme.md` 的登记表。

## Git 规则

- 本仓库必须用 Git 管理。
- 重要整理完成后做一次 `git diff` 自查。
- 提交信息使用 Conventional Commits，例如 `docs: add skill repository rules`、`chore: organize imported skills`。
- 2026-12-13 改写过一次历史（清除了 `other-Skills/` 下 14 个他人 Skill 的旧版本），此后所有提交哈希都变了。改写后的历史推送之前不要 `git fetch` / `git pull`；其他机器上的旧克隆要重新克隆，不能从旧克隆合并或推送。背景见 `docs/decision-rewrite-history-2026-12-13.md`。
- 不把无关下载包、临时目录、缓存或密钥提交进仓库。
