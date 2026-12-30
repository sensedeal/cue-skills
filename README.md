# Cue Skills

**English** · [中文](README.zh-CN.md)

Use [Cue](https://cuecue.cn) with Codex, Claude Code, OpenClaw and other agents. Start with one Skill, **cue-cli**.

## Install

```sh
npx skills add sensedeal/cue-skills --skill cue-cli -g
```

Choose your host. Omit `-g` for the current project. Installing the Skill does not install the CLI or sign you in.

**In WorkBuddy**, prefer Cue CLI when terminal commands are available. Run `cue --version` inside WorkBuddy to check. Cue CLI 2.x includes the Bridge, so `cue reader "/path/to/report.pdf"` uploads and parses the local file you select without a separate installation. If only unified Cue MCP is connected, use it for search, research and public URLs. Never send local paths to the remote connector.

- Already connected to unified Cue MCP? Use the tools your host exposes without installing a CLI. See [MCP setup](https://cuecue.cn/hub#mcp) for Streamable HTTP clients.
- For terminal use, choose [Cue CLI](https://github.com/sensedeal/cue-cli) 2.x. The agent checks version and available commands and asks before installation or upgrades. Keep your existing API Key or run `cue login`.
- For an existing server integration see [API requests and recovery](cue-cli/references/api.md). Use one connection per task.

## Examples

These commands may consume credits. Check `cue --help` and the connected tool list first. Older versions support fewer options.

| Intent | CLI | Unified MCP |
| --- | --- | --- |
| Let Cue choose how to answer | `cue "What changed in the latest earnings report from BYD?"` | `cue_ask` |
| Look up a buyback announcement with sources | `cue search "Find the latest Tencent share buyback amount and cite the filing."` | `cue_search` |
| Research profitability over three years | `cue research "Compare profitability at BYD and CATL over the past three years."` | `cue_research` |
| Parse a public web page | `cue reader "https://www.iana.org/help/example-domains"` | `cue_reader` |
| Resume original work | The Skill retains the task ID | `cue_task` |

Use `cue reader "<path>"` for local files. Never pass a local path to a remote URL tool. Automatic questions may start research. The agent checks spending permission before submission and respects prior approval. Research starts directly by default. Use `--clarify` only when requested. Manage recurring reports on the Cue website or with an external agent. Run one task per trigger and read its actual charge.

## Skills

| Skill | Purpose | Version |
| --- | --- | --- |
| [**cue-cli**](cue-cli/SKILL.md) | Ask, search, research, parse, sign in and check credits | Host dependent |
| [**cue-buddy**](cue-buddy/) | Author, validate and maintain templates | v0.3.9 |
| [**cue-research**](cue-research/) | Legacy Python runner, mimic and conversation replay | v0.3.9 |
| [**cue-omni-reader**](cue-omni-reader/) | Standalone official MCP connector and operation recovery, no custom parser | v0.5.8 |
| [**cue-data-mcp**](cue-data-mcp/) | Migrate existing split connections to quick search | v0.4.0 |

Choose [scene skills](playbook/) as needed. For ready-made scene workflows on top of Cue (A-share disclosure analysis, annual reports, company profiles, due-diligence checklists and more), see [huhoo/cue-awesome](https://github.com/huhoo/cue-awesome). The [DSH bundle](dsh/) uses unified Cue MCP by default. The [WorkBuddy 1.1 connector](cli/) guide covers existing installations. Resume existing work on the original connection to avoid duplicate charges.

## Contributing

Bug reports and skill suggestions: [open an issue](https://github.com/sensedeal/cue-skills/issues).

Pull requests welcome. Each skill has its own hard-rules / validator; see the skill's README for contribution guidelines.

## License

MIT — see [LICENSE](./LICENSE). Skill content is free to use, modify, and redistribute.
