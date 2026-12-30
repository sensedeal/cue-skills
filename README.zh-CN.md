# Cue Skills

[English](README.md) · **中文**

给 Codex、Claude Code、OpenClaw 等 Agent 使用的 [Cue](https://cuecue.cn) 技能。第一次使用，安装 **cue-cli** 一个技能即可。

## 安装

```sh
npx skills add sensedeal/cue-skills --skill cue-cli -g
```

选择正在使用的宿主。只在当前项目使用可去掉 `-g`。安装技能不会安装 CLI，也不会自动登录。

**WorkBuddy 用户**在能运行终端命令时，建议优先使用 Cue CLI。先在 WorkBuddy 终端运行 `cue --version` 检查版本。CLI 2.x 内置 Bridge，可用 `cue reader "/路径/年报.pdf"` 上传并解析你指定的本地文件，无需另装 Bridge。如果只接入了统一 Cue MCP，可直接快查、调研或解析公开链接。本地路径不能传给远程连接器。

- 已连接统一 Cue MCP 时直接使用宿主提供的工具。无需再装 CLI。支持 Streamable HTTP 的宿主可参考[集成中心](https://cuecue.cn/hub#mcp)，可用工具以当前连接为准。
- 想在终端运行时，使用 [Cue CLI](https://github.com/sensedeal/cue-cli) 2.x。Agent 先检查版本和命令，征得同意后再安装或升级。已有 API Key 可继续使用，也可运行 `cue login`。
- 已有服务端集成可查阅 [API 请求与恢复](cue-cli/references/api.md)。同一个任务只走一个入口。

## 可以怎么问

以下命令可能消耗积分。先看 `cue --help` 和宿主的工具列表，旧版本可能只支持部分能力。

| 需求 | CLI | 统一 MCP |
| --- | --- | --- |
| 只说问题，让 Cue 判断 | `cue "平安银行最近一期财报里有哪些重要变化？"` | `cue_ask` |
| 数据快查，查最近一次回购公告并附出处 | `cue search "腾讯控股最近一次回购的金额是多少？附公告原文。"` | `cue_search` |
| 深度调研，比较三年盈利变化 | `cue research "对比宁德时代与比亚迪近三年的盈利能力。"` | `cue_research` |
| 内容解析，提取网页正文 | `cue reader "https://www.iana.org/help/example-domains"` | `cue_reader` |
| 续查原任务 | 由技能保留任务号 | `cue_task` |

本地文件可用 `cue reader "<文件路径>"`。不要把本地路径传给远程 URL 工具。自动提问可能进入深度调研。Agent 在调用前核实付费授权，已有授权不重复询问。调研默认直接执行，明确希望先澄清才使用 `--clarify`。定时早报在 Cue 站内或外部 Agent 管理，每次触发只提交一次。按实际账单展示费用。

## 技能目录

| 技能 | 用途 | 版本 |
| --- | --- | --- |
| [**cue-cli**](cue-cli/SKILL.md) | 日常提问、快查、调研、解析、登录与查账 | 按当前宿主能力 |
| [**cue-buddy**](cue-buddy/) | 创作、校验和维护搭子模板 | v0.3.9 |
| [**cue-research**](cue-research/) | 旧版 Python 调研、仿写与会话回放 | v0.3.9 |
| [**cue-omni-reader**](cue-omni-reader/) | 独立官方 MCP 连接及原操作恢复，不含自定义解析器 | v0.5.8 |
| [**cue-data-mcp**](cue-data-mcp/) | 从旧分域连接迁移到数据快查 | v0.4.0 |

[场景技能](playbook/README.zh-CN.md)按需选装；基于 Cue 的通用心技能合集（A 股披露分析、年报、公司研究、尽调清单等）见 [huhoo/cue-awesome](https://github.com/huhoo/cue-awesome)。[DSH 组合包](dsh/README.zh-CN.md)默认使用统一 Cue MCP。[WorkBuddy 1.1 连接器](cli/)保留兼容说明。请在原连接续查已提交的任务，避免重复扣费。

## 贡献

Bug / skill 建议:[开 issue](https://github.com/sensedeal/cue-skills/issues)。

欢迎 PR。每个 skill 有自己的 hard-rules / validator;贡献指引看具体 skill 的 README。

## License

MIT — 见 [LICENSE](./LICENSE)。skill 内容可自由使用、修改、再分发。
