# 2026-10-02 本机四端 AGENTS.md 同步

- **日期**：2026-10-02
- **触发原因**：拉取远端 `a2d677d`（协议精简版，-319/+219 行重写）后，本机四处安装副本落后于仓库版本，用户要求同步 zcode / codex / claude / minimaxcode 四端
- **会话**：main session（本机 `C:\Users\funnyWang\`，仓库 `D:\SkillsStorege\`）
- **结论**：4 处副本已与 `myAgentsMD/AGENTS.md`（`a2d677d` 版，md5 `779607dc`）逐字节一致

## 同步明细

| 目标 | 同步前状态 | 动作 |
|---|---|---|
| `C:\Users\funnyWang\.zcode\AGENTS.md` | 12,697 B（2026-08-26 同步的旧版，md5 `e164827a`） | 覆盖为 10,278 B 新版 |
| `C:\Users\funnyWang\.codex\AGENTS.md` | 同上旧版 | 覆盖为新版 |
| `C:\Users\funnyWang\.claude\AGENTS.md` | 同上旧版 | 覆盖为新版 |
| `C:\Users\funnyWang\.minimax\AGENTS.md` | **不存在**（MiniMaxCode 数据目录从未放过全局指令） | 新建，MiniMaxCode 首次纳入同步范围 |

## 校验

```
779607dc709d0ac63e568de89e3dda67  ~/.zcode/AGENTS.md
779607dc709d0ac63e568de89e3dda67  ~/.codex/AGENTS.md
779607dc709d0ac63e568de89e3dda67  ~/.claude/AGENTS.md
779607dc709d0ac63e568de89e3dda67  ~/.minimax/AGENTS.md
779607dc709d0ac63e568de89e3dda67  myAgentsMD/AGENTS.md   (源)
```

## 备注

- 本机 minimaxcode 的数据目录是 `~/.minimax`（含 `agents/`、`auth/`、`skills/`、`memory/`、`codex-auth.json` 等）；其 `config.yaml` 未声明指令文件位置，`memory/user.md` 是追加式记忆而非全局指令，故按其余三端惯例把 `AGENTS.md` 放目录根
- `docs/sync-harness-installs-2026-09-19.md` 记录的是另一台机器（`C:\Users\c\`、仓库在 `E:\SkillsStorege\`）的安装拓扑，其结论（符号链接 vs 实体副本）不适用于本机；本机四处 AGENTS.md 均为实体副本，仓库更新后需手动重同步
- 与远端 `53ef865 docs: simplify personal agent protocol and sync three harnesses` 的差异：本机同步范围是四端（含 minimaxcode），该提交覆盖的是三端

## 残留风险

- MiniMaxCode 是否实际读取 `~/.minimax/AGENTS.md` 未验证（无配置项与文档佐证，纯按约定放置）；若后续发现其指令入口在别处（如 `config.yaml` 某字段），需迁移并更新本记录
- 各 harness 已开的会话不会热加载新协议，重启会话后生效
