---
name: cue-data-mcp
description: "Use when the user names cue-data-mcp or wants to migrate a legacy data connector to Cue search."
license: MIT
metadata:
  version: "0.4.0"
  requires: {}
  envOptional: ["CUE_API_KEY"]
---

# Cue data lookup

This compatibility name helps existing users migrate. Use the `cue-cli` Skill for new integrations. Keep explicit data requests in quick search.

1. Check the connected Cue server's `tools/list`. A server exposing only `cue_task` is read-only. If `cue_search` is missing, explain the limitation. Never connect individual data domains automatically.
2. Check spending permission in the agent. Call `cue_search` with the user's original `query`. Cue selects data sources. If the user chooses CLI instead, use `cue search "<question>" --json`. Submit once through one connection. Never escalate to research.
3. Resume with `cue_task` and the original `task_id` or `cue search --task <ID> --json` for CLI work. A lost response is not permission to resubmit.
4. Preserve sources, missing items, no-data and replay status. Report the original charge. Pending is not zero. Never infer task cost from a per-tool price.

Use the host's secret facility. Never paste the API key into chat, logs or generated JSON. If exposed, rotate it before continuing. Manage keys at <https://cuecue.cn/hub/api-key>. Only consult [legacy setup](references/setup.md) for explicitly requested maintenance of an existing split connector.
