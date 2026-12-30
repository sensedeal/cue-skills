# DSH bundles

**English** · [中文](README.zh-CN.md)

## New connections

The repository root registers one [unified Cue MCP server](https://cuecue.cn/hub#mcp). Reuse an existing working connection. Otherwise set `CUE_API_KEY` in the DSH environment and keep it out of chat.

Choose one method. Try the patch from the repository root for one run, or install a reviewed commit in a profile.

```sh
dsh web --patch ./cordis.patch.yml
```

```sh
dsh plugin --profile web add "github:sensedeal/cue-skills#<commit>"
```

Replace `<commit>` with the commit hash. Restart and check the tools in a new session. An ordinary API key should show `cue_ask`, `cue_search`, `cue_research`, `cue_reader`, `cue_task` and `cue_credit`. Check the balance first without submitting a paid task.

Use `cue_reader` for public HTTPS URLs. For a user-selected local file, run [Cue CLI](../cue-cli/SKILL.md) on the device that holds the file, for example `cue reader "./report.pdf"`. The remote server cannot read local paths.

## Existing connections

Upgrading the root bundle replaces the grouped data servers and standalone reader. Finish existing tasks on their original connection and keep the old profile and results to avoid resubmission. These separate packages serve existing profiles.

| Bundle | Purpose | Package |
|---|---|---|
| [`cue-omni-reader/`](cue-omni-reader) | Wire the audited **Cue Omni Reader** MCP server → tools `mcp__omni__parse`, `…read_result`, `…save_result`, etc. | `@cueai/dsh-omni-reader` |
| [`cue-omni-reader-guard/`](cue-omni-reader-guard) | Optional hardening: a `tools/pre-execute` guard that denies SSRF (private/reserved hosts) and enforces an allow-list / consent for `mcp__omni__parse`. | `@cueai/dsh-omni-reader-guard` |
| [`cue-data-mcp/`](cue-data-mcp) | Expose Cue's **public data** MCP services (regulatory, macro, disclosures, statute, holdings, entity, academic, IPO, ESOP, buyback, footnote, fact index…) as native `mcp__cue_<domain>__*` tools (15 domains / ~104 tools) via streamable-http. | `@cueai/dsh-cue-data-mcp` |

The **Omni Reader** wiring bundle pins the audited Bridge `@cueai/omni-reader-mcp@1.9.0` (never an implicit `latest`). To pin another audited release, edit that bundle's `cordis.patch.yml` (see its `README.md`).

[Legacy setup guide](usage.md)

## Adding a bundle

Create `dsh/<name>/` with `package.json` (declaring `dsh.bundle.patch` and the
server's plugin as a dependency) + the referenced `cordis.patch.yml`. Run
`python3 scripts/verify_dsh_bundles.py` and the CI gate to validate it.
