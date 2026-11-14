# 2026-11-14 `anatomy` 三端安装（ZCode / ChatGPT-Codex / MiniMax Code）

- **日期**：2026-11-14
- **触发原因**：`wheresryan22/anatomy` 入库到 `other-Skills/anatomy/` 后，用户要求安装到本地仓库并软链接到 zcode / chatgpt / minimax code 三个 harness
- **会话**：main session（本机 `C:\Users\funnyWang\`，仓库 `D:\SkillsStorege\`）
- **结论**：三处 junction 已建立并逐处验证可读；仓库改动即时生效

## 安装方式

统一使用**目录 junction**（Windows 目录级链接，无需管理员权限、无需开发者模式），与本仓库既有做法一致（`research-vault-*` / `zotero-*` 在 ZCode 侧同样是 junction）。

| Harness | 链接路径 | 目标 |
|---|---|---|
| ZCode | `C:\Users\funnyWang\.zcode\skills\anatomy` | `D:\SkillsStorege\other-Skills\anatomy` |
| ChatGPT / Codex | `C:\Users\funnyWang\.codex\skills\anatomy` | `D:\SkillsStorege\other-Skills\anatomy` |
| MiniMax Code | `C:\Users\funnyWang\.minimax\skills\anatomy` | `D:\SkillsStorege\other-Skills\anatomy` |

## 验证

对三处链接逐个检查链接类型、目标与 `SKILL.md` 可读性：

```
C:\Users\funnyWang\.zcode\skills\anatomy
  linkType=Junction target=D:\SkillsStorege\other-Skills\anatomy
  SKILL.md=33589B  name-line: name: anatomy
C:\Users\funnyWang\.codex\skills\anatomy
  linkType=Junction target=D:\SkillsStorege\other-Skills\anatomy
  SKILL.md=33589B  name-line: name: anatomy
C:\Users\funnyWang\.minimax\skills\anatomy
  linkType=Junction target=D:\SkillsStorege\other-Skills\anatomy
  SKILL.md=33589B  name-line: name: anatomy
```

`SKILL.md` 字节数 33,589 与上游 blob 一致（见 `docs/source-verify-anatomy-2026-11-14.md` §5）。

## 与既有拓扑的关系

- `C:\Users\funnyWang\.minimax\skills\` 此前为空目录（2026-11-14 前 count=0），本次是它的第一个 Skill。
- `C:\Users\funnyWang\.codex\skills\` 主体是**实体副本**（`aihot`、`neat-freak`、`web-design-engineer`、`ppt-master` 等），不随仓库自动刷新；本次 `anatomy` 走 junction，是该目录下少数几个「随仓库更新」的一项（另一个是 `video-shotcraft` 的符号链接）。
- `C:\Users\funnyWang\.zcode\skills\` 已是混合形态，仓库来源的 Skill 在此均为 junction。
- 根 `Readme.md` 的「本机安装拓扑」小节已按本机事实（`C:\Users\funnyWang\`）改写，不再沿用另一台机器的 `C:\Users\c\` 路径。

## 残留风险与下一步

- 各 harness **已开的会话不会热加载新 Skill**，需新开会话（或重启 harness）后 `/anatomy` 才可见。
- MiniMax Code 侧未验证是否读取 `~/.minimax/skills/`（与 `~/.minimax/AGENTS.md` 同类问题，见 `docs/sync-harness-installs-2026-10-02.md`）；路径取自上游 README 的官方安装表（`~/.minimax/skills/anatomy`），但未做运行期实证。
- 后续 `other-Skills/` 更新时，Codex 侧实体副本仍需手动重同步；`anatomy` 走 junction 不受影响。
