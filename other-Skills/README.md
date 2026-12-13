# other-Skills/ — 安装目录（不入 git）

这里存放从上游**完整下载**的他人 Skill，本机各 agent 的 skills 目录直接用 junction / 符号链接指向这里的条目。目录内容不纳入 git 追踪，换机器后按根目录 [Readme.md](../Readme.md) 的安装登记表重新下载。

- 每个条目一个 Skill，`SKILL.md` 直接位于条目根目录。
- 安装或更新：`python tools/install_skill.py <owner/repo> [--path <子目录>]`。脚本按上游原始字节写入，不做任何剥离，也不改换行符。
- 不要手工修改这里的文件：条目会整体更新覆盖。需要本地改动就复制到 `doing/` 改造，再放进 `my-Skills/`。
- 本文件是本目录唯一被 git 追踪的文件。
