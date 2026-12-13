# slepp-ssh-mcp 更新到上游 `37381dd`

- **日期**：2026-12-13
- **类型**：version-check（含更新落地与安全复审）
- **触发原因**：用户要求更新 `slepp-ssh-mcp`。本地停在 `28834a8`（v0.2.0，2026-07-09），上游 main 已到 `37381dd`。
- **执行**：main session（ZCode，`sess_c3033a6d`），仓库 `D:\SkillsStorege`

## 事实证据

### 来源与基线

- 上游 <https://github.com/slepp/ssh-mcp>，MIT。`git clone` 后 HEAD = `37381ddc68a941b62ed8557dcbb5644dc3b6c5fd`（2026-10-15T09:15:05-07:00，`Fix OpenAI tool schema union compatibility (#7) (#11)`）。
- `28834a8..HEAD` 共 2 个提交（另一个是 `7aec854`，2026-10-13，`docs: clarify MCP client setup and first SSH command (#10)`）。版本号仍是 0.2.0：GitHub 最新 release 与 PyPI 最新版都是 v0.2.0（2026-07-09），`37381dd` 是发版之后 main 上的未发布提交。
- 更新前本地副本与 `28834a8` 逐 blob 比对：13 个共有文件 blob id 全部相同；本地少 `.github/workflows/ci.yml`、`.github/workflows/publish.yml`、`.gitignore`，多 `LOCAL-REVIEW.md`。

### 上游改动（`git diff --stat 28834a8..HEAD`：6 个文件，+239 / −15）

| 文件 | 改动 | 评价 |
|---|---|---|
| `src/ssh_mcp/server.py` | +2 / −2：`strict_host_key_checking` 的 schema 从 `oneOf` 改为 `anyOf` | 唯一的运行时代码改动，为兼容 OpenAI function schema |
| `pyproject.toml` | +3：`[project.optional-dependencies] test`（`jsonschema`、`openai`、`httpx`） | 只用于测试，运行时仍零第三方依赖 |
| `tests/test_tool_schemas.py` | 新增 110 行，4 个用例 | 已逐行读过：离线校验 schema 与 OpenAI SDK 序列化，用 `httpx.MockTransport`，不发真实请求 |
| `tests/test_stdio_server.py` | +16：1 个新用例 | 走 fake ssh 的端到端用例 |
| `README.md` | +118 / −15 | 重写接入说明；新增「OpenAI function registration」；要求环境改为 POSIX；**未触及 Security 一节** |
| `.github/workflows/ci.yml` | +3：安装测试依赖 | 本地剥离 |

`src/ssh_mcp/ssh.py` 在这个区间**没有任何改动**（`git diff --stat 28834a8..HEAD -- src/ssh_mcp/ssh.py` 输出为空）。

### 落地方式与一致性

- `git archive HEAD LICENSE README.md pyproject.toml src tests | tar -x -C other-MCPs/slepp-ssh-mcp`，再 `git add`。`git archive` 按本机 `core.autocrlf=true` 输出，工作区保持 `i/lf w/crlf`（15 个文件一致）。
- 更新后本地 15 个文件里 14 个与上游 `37381dd` 的 blob id 相同；上游独有 3 个（`.github/` 两个 workflow、`.gitignore`），本地独有 1 个（`LOCAL-REVIEW.md`）。
- 暂存区相对 HEAD：6 个文件，+277 / −19，其中 5 个来自上游、1 个是 `LOCAL-REVIEW.md`。

### 验证（本机 Windows 原生，Python 3.12.6）

**本机没有安装 WSL（`wsl -l -v` 返回“未安装适用于 Linux 的 Windows 子系统”），也没有 Docker / MSYS2 / Cygwin，所以 POSIX 下的完整套件这次没有重跑。** 2026-08-24 的 WSL 114/114 是上一台机器在 `28834a8` 上的结果。

测试依赖装在临时 venv（`jsonschema` 4.26.0、`openai` 1.109.1、`httpx` 0.29.0），没有改动系统 Python。调用方式统一为 `python -I -m unittest discover -s tests -t .`，新旧两版各跑一遍：

| 版本 | 用例数 | 通过 | errors | failures | 耗时 |
|---|---|---|---|---|---|
| `28834a8`（旧） | 114 | 26 | 86 | 2 | 3.5s |
| `37381dd`（新，排除下述 1 个挂起用例） | 118 | 30 | 86 | 2 | 3.9s |

- 两版共有的用例状态逐个比对：**零变化**。errors / failures 是 Windows 没有 PTY 的既有问题。
- 新增的 4 个 schema 用例在本机全部通过。
- **新增用例 `test_host_key_modes_through_tool_calls` 在 Windows 原生上挂起**：前 3 个子用例（`True` / `False` / `"yes"`）立即报错，第 4 个（`"no"`）在 `_rpc` 等服务端响应处永久阻塞。`faulthandler.dump_traceback_later(45)` 采样停在 `tests/test_stdio_server.py` 第 61 行。全套跑超过 10 分钟未结束，手动终止后单独复现。在 Windows 上直接跑 `unittest discover` 会卡死。
- stdio 冒烟（`initialize` → `tools/list` → 关流退出，Windows 原生）：通过。`serverInfo={'name':'ssh-mcp','version':'0.2.0'}`，17 个工具且名字唯一，退出码 0；全部 schema 中 `oneOf` 0 处、`anyOf` 11 处，11 个带 `strict_host_key_checking` 的工具都是 `anyOf [boolean, string]`。
- `compileall src tests`：通过（字节码重定向到临时目录，仓库里没有留下 `__pycache__`）。
- 上游 CI（POSIX 侧的证据）：`37381dd` 的 `test (3.10)`、`test (3.11)`、`test (3.12)`、`test (3.13)`、`build` 在 2026-10-15 全部 success（[run 38767403224](https://github.com/slepp/ssh-mcp/actions/runs/38767403224)，ubuntu-latest）。

### 安全复审：`extra_ssh_args` 绕过未修

在 `37381dd` 上只构造 argv、不执行（`ConnectionSettings.from_arguments(...).build_transport_argv(...)`）：

| `extra_ssh_args` | ssh | scp |
|---|---|---|
| `-o ProxyCommand=evil`（对照） | 拒绝 `ValidationError` | 拒绝 `ValidationError` |
| `-L 9999:h:22`（对照） | 拒绝 `ValidationError` | 拒绝 `ValidationError` |
| `-F /tmp/evil_config` | **接受** `['ssh', '-F', '/tmp/evil_config']` | **接受** `['scp', '-F', '/tmp/evil_config']` |
| `-S /tmp/evil_prog` | **接受** `['ssh', '-S', '/tmp/evil_prog']` | **接受** `['scp', '-S', '/tmp/evil_prog']` |

README 的 Security 声明这轮没有改，与代码不符的问题依旧。详见 `other-MCPs/slepp-ssh-mcp/LOCAL-REVIEW.md`。

## 结论

- **已更新**：`other-MCPs/slepp-ssh-mcp/` 从 `28834a8` 更新到 `37381dd`，保留的 14 个文件与上游逐 blob 一致；`LOCAL-REVIEW.md` 已同步重写。
- **已核验**：运行时代码只有一处 schema 关键字改动；新旧对照在原有用例上零变化；stdio 冒烟通过；上游 Linux CI 对该提交全绿。
- **已核验失败项**：`extra_ssh_args` 的 `-F` / `-S` 绕过在上游仍未修复。
- **未验证**：本机 POSIX 下的完整套件（没有 WSL）。上游 CI 的 Linux 通过结果是间接证据。

## 残留风险与下一步

- 上游新增的 `test_host_key_modes_through_tool_calls` 在 Windows 原生会挂起而不是报错；在 Windows 上跑测试要先排除它。
- `-F` / `-S` 绕过仍待向上游报告（对外动作，需用户决定）。
- 若要在本机补做 POSIX 实测，需要先安装 WSL 或改用任一 Linux 环境；命令见 `LOCAL-REVIEW.md`。
