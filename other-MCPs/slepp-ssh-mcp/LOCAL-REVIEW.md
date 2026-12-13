# LOCAL-REVIEW.md — slepp-ssh-mcp 入库审查记录

本文件记录本仓库对 `slepp-ssh-mcp` 的来源核验、实测验证与已确认问题，不涉及对上游代码的修改（入库副本与上游 `37381dd` 逐 blob 一致，仅剥离 `.github/` CI/发布 workflow 与 `.gitignore`）。

## 来源信息

| 项 | 内容 |
|---|---|
| GitHub | [slepp/ssh-mcp](https://github.com/slepp/ssh-mcp) |
| PyPI 包名 | `slepp-ssh-mcp`（用户口头的 “sleep-ssh-mcp” 实为本包名的误记，全网无 `sleep-ssh-mcp`） |
| 版本 / commit | `37381dd`（2026-10-15，main）。`pyproject.toml` 仍写 0.2.0：这是 v0.2.0 发布之后尚未发版的提交，PyPI 最新版仍是 0.2.0（2026-07-09）。 |
| 上次入库 | 2026-08-24，`28834a8`（v0.2.0，2026-07-09）；2026-12-13 更新到 `37381dd` |
| License | MIT |
| 作者 | Stephen Olesen（slepp，加拿大埃德蒙顿；GitHub 2008 年注册；另有 AX25 等真实项目） |

## 2026-12-13 更新内容（`28834a8..37381dd`，共 2 个提交）

上游改动共 6 个文件 +239/−15，全部读过：

- `src/ssh_mcp/server.py`：`strict_host_key_checking` 的 schema 由 `oneOf` 改为 `anyOf`（OpenAI function schema 不接受 `oneOf`）。这是唯一的运行时代码改动，4 行。
- `pyproject.toml`：新增 `[project.optional-dependencies] test`（`jsonschema`、`openai`、`httpx`），只用于测试，运行时仍是零第三方依赖。
- `tests/`：新增 `test_tool_schemas.py`（4 个用例），`test_stdio_server.py` 新增 1 个用例。
- `README.md`：重写接入说明（各客户端配置、首次连接排查），新增「OpenAI function registration」一节，要求环境改为「POSIX 上的 Python 3.10+」。
- `.github/workflows/ci.yml`：安装测试依赖（本地已剥离）。

## 实测验证记录

### 2026-08-24（`28834a8`，上一台机器）

| 项目 | 环境 | 结果 |
|---|---|---|
| 测试套件（`python3 -m unittest discover -s tests`） | WSL Ubuntu，Python 3.14.4 | 114/114 通过（35.9s） |
| 测试套件 | Windows 原生，Python 3.12.10 | 83 errors + 5 failures（根因：`os.openpty` 在 Windows 不存在，另有 fake-ssh 脚本 shebang/chmod 机制不兼容） |
| stdio 冒烟（`initialize` → `tools/list` → 关流退出） | WSL Ubuntu | 通过：`serverInfo={'name':'ssh-mcp','version':'0.2.0'}`，17 个工具，退出码 0 |

### 2026-12-13（`37381dd`，本机 `C:\Users\funnyWang`）

**本机没有安装 WSL，也没有 Docker / MSYS2 / Cygwin，所以 POSIX 下的完整套件这次没有重跑。** 能做的验证如下，全部在 Windows 原生、Python 3.12.6 下完成；测试依赖装在临时 venv 里（`jsonschema` 4.26.0、`openai` 1.109.1、`httpx` 0.29.0），没有改动系统 Python。

| 项目 | 结果 |
|---|---|
| 新旧两版对照（同一台机器、同一调用方式，`unittest discover -s tests -t .`） | 旧版 `28834a8`：114 个用例，26 通过 / 86 errors / 2 failures（3.5s）。新版 `37381dd`（排除下述 1 个挂起用例）：118 个用例，30 通过 / 86 errors / 2 failures（3.9s）。原有用例的状态逐个比对零变化；新增的 4 个 schema 用例全部通过。errors/failures 是 Windows 无 PTY 的既有问题，不是本次更新引入的。 |
| **新增用例 `test_host_key_modes_through_tool_calls` 在 Windows 原生上挂起** | 前 3 个子用例（`True`/`False`/`"yes"`）立即报错，第 4 个（`"no"`）在 `_rpc` 等服务端响应处永久阻塞，用 `faulthandler` 在 45 秒处采样确认（停在 `tests/test_stdio_server.py` 第 61 行）。在 Windows 上直接跑 `python -m unittest discover -s tests` 会卡死，需要排除该用例。 |
| stdio 冒烟（`initialize` → `tools/list` → 关流退出） | 通过：`serverInfo={'name':'ssh-mcp','version':'0.2.0'}`，17 个工具且名字唯一，退出码 0。全部 schema 中 `oneOf` 0 处、`anyOf` 11 处，11 个带 `strict_host_key_checking` 的工具都是 `anyOf [boolean, string]`。 |
| 语法检查（`compileall src tests`） | 通过 |
| 上游 CI（POSIX 侧的证据） | 提交 `37381dd` 的 `test (3.10)`、`test (3.11)`、`test (3.12)`、`test (3.13)` 与 `build` 在 2026-10-15 全部成功（[run 38767403224](https://github.com/slepp/ssh-mcp/actions/runs/38767403224)，ubuntu-latest）；之后每周的 CodeQL `Analyze` 也是 success，最近一次 2026-12-13。 |

上游 CI 只测 ubuntu-latest + Python 3.10–3.13，与实测一致：**仅 POSIX 可用**。Windows 上须经 WSL 运行（如 `wsl -d Ubuntu -- uvx --from slepp-ssh-mcp ssh-mcp`）。

## 已确认的安全缺陷：`extra_ssh_args` 黑名单绕过

上游 README 的 Security 一节声称：`extra_ssh_args` 会拦截可触发**本机**命令执行的端口转发旗标（`-L`/`-R`/`-D`/`-W`）与危险 SSH 选项（`ProxyCommand`/`LocalCommand`/`LocalForward`/`RemoteForward`/`DynamicForward`）。代码中的黑名单为 `src/ssh_mcp/ssh.py` 的 `_BLOCKED_SSH_OPTIONS` / `_BLOCKED_SSH_SHORT_FLAGS` / `_BLOCKED_RSYNC_FLAGS`。

实测确认两条未覆盖的本机执行路径（2026-08-24 在 WSL 中复现，2026-12-13 在 `37381dd` 上复测）：

1. **`ssh -F <恶意config>`**：`-F` 不在黑名单，`extra_ssh_args=["-F","/tmp/evil_config"]` 通过校验并进入最终 argv。攻击者控制的 SSH config 可写 `ProxyCommand`/`LocalCommand`，由 ssh 在本机执行任意命令。
2. **`scp -S <恶意程序>`**：`-S` 不在黑名单，且 `ssh_scp` 把 `extra_ssh_args` 原样拼进 **scp** 的 argv（`build_transport_argv`）。scp 的 `-S program` 会用指定程序建立连接，即在本机直接执行该程序。复现输出：`['scp', '-S', '/tmp/evil_prog', ...]`。

**2026-12-13 复测结论：未修。** `src/ssh_mcp/ssh.py` 自 `28834a8` 起没有任何改动；在 `37381dd` 上只构造 argv（不执行）的结果是：

| `extra_ssh_args` | ssh | scp |
|---|---|---|
| `-o ProxyCommand=evil`（对照） | 拒绝：`ValidationError` | 拒绝：`ValidationError` |
| `-L 9999:h:22`（对照） | 拒绝：`ValidationError` | 拒绝：`ValidationError` |
| `-F /tmp/evil_config` | **接受**：`['ssh', '-F', '/tmp/evil_config']` | **接受**：`['scp', '-F', '/tmp/evil_config']` |
| `-S /tmp/evil_prog` | **接受**：`['ssh', '-S', '/tmp/evil_prog']` | **接受**：`['scp', '-S', '/tmp/evil_prog']` |

本轮 README 改动没有触及 Security 一节，声明与代码不符的问题依旧。

严重度评估：**中等**。利用前提是 Agent 已能控制本机文件或二进制（写恶意 config / 准备恶意程序）。若 MCP client 本来就把本地 shell 交给 Agent，此缺口无额外意义；但若 client 依赖工具白名单做权限隔离（只暴露 SSH 工具），黑名单就未兑现其声明的保护。

处置状态：尚未向上游提 issue（对外动作，待用户决定）。已登记在根 `Readme.md` 后续待办。

## 其他已确认的限制（与上游 README 一致，此处只列影响使用方式的）

- **serve 循环单线程串行**（`src/ssh_mcp/server.py` 的 `serve()` 逐行读取、同步派发）：一个不设 `timeout` 的长 `ssh_exec` 会阻塞其他工具调用；会话本体在后台线程不受影响，但“长命令运行中同时读另一会话”做不到。
- **会话随 server 重启丢失**：上游本轮在 README 里写明，会话名和 ID 只在运行中的 MCP server 内有效，server 重启后找不回。
- **transcript 可能含敏感内容**（sudo 密码、输出中的密钥）：文件权限 0600、目录 0700，但会话结束后不自动清理，位于 `~/.local/state/ssh-mcp/`。
- **`ssh_edit` 非原子**：读-改-写为两次 SSH 往返，期间外部并发写入可能被覆盖（上游 README 已声明）。
- 远程文件工具按 UTF-8 `errors="replace"` 解码，二进制文件会出现替换字符（上游 README 已声明）。

## 使用建议

- 在 WSL/Linux/macOS 上以 `uvx --from slepp-ssh-mcp ssh-mcp` 接入；不要期望 Windows 原生可用。
- 若依赖工具白名单做权限隔离，在上游修复 `-F`/`-S` 绕过前，不要把 `extra_ssh_args` 暴露给不受信的 Agent 输入（部分 client 无法按参数粒度控制时，需知晓此残余风险）。
- 给会话起名（`session_name`）以便跨调用复用；长任务用会话而非无 timeout 的 `ssh_exec`。
- 接到 OpenAI 兼容客户端时，把 `inputSchema` 原样拷到 `parameters` 并显式设 `strict: false`（上游 README 新增说明）。
