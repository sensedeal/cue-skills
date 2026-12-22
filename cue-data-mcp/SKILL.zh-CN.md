---
name: cue-data-mcp
description: "仅在用户点名 cue-data-mcp 或迁移旧数据连接时使用。"
license: MIT
metadata:
  version: "0.4.0"
  requires: {}
  envOptional: ["CUE_API_KEY"]
---

# Cue 数据快查（完整中文翻译）

保留旧技能名方便迁移。新用户用 `cue-cli`。仅做数据快查，不启动深度调研。

1. 先检查已连接的统一 Cue MCP 的 `tools/list`。仅有 `cue_task` 时只能查原任务。缺少 `cue_search` 时说明当前能力，勿自行连接各数据域。
2. 在 Agent 内核实本次积分授权。用 `cue_search` 传 `query`，保留原问题，由 Cue 选源。若用户选择 CLI，改用 `cue search "<问题>" --json`。只提交一次，不能两边都跑。
3. 用 `cue_task` 和原 `task_id` 续查，CLI 任务用 `cue search --task <ID> --json`。回执丢失时先恢复原任务，勿换通道重发。
4. 交付回答与来源，注明缺项、无数据和重放结果。按原账展示积分，待结算不等于零。不要把旧工具单价套用到整轮快查。

沿用宿主凭据。不要在聊天、日志或配置示例中写入密钥。密钥管理见 <https://cuecue.cn/hub/api-key>。只有明确维护旧分域连接时才参考 [旧连接说明](references/setup.md)。
