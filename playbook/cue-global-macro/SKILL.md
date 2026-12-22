---
name: cue-global-macro
description: >
  用 Cue 跑「全球宏观」场景的深度研究：多源公开数据交叉、结论带来源。
  Run Cue deep research for the "Global Macro" scenario.
  触发 Triggers: 全球宏观、宏观与日历 / global macro, central bank policy, inflation comparison
license: MIT
metadata:
  source: cuecue.cn/playbook
  scene: "全球宏观"
  generated_from: /api/playbook
---

# Cue「全球宏观」研究 skill

加载本 skill 后，你可以用 Cue 跑这个场景的深度研究（多源公开数据交叉、结论带来源链接）。

## 何时用
全球宏观：宏观与日历。

## 当前可用搭子（仅供理解；运行时以 live 为准）
  - 跨国宏观对比：用世界银行官方跨国年度指标,横向对比多国的 GDP 规模与增速、通胀、人口与贸易开放度,看清各经济体在全球版图中的相对位
  - 港新枢纽宏观：把香港与新加坡两大亚洲金融与贸易枢纽的通胀、实际 GDP、就业与对外贸易官方读数并排对照,供跨境配置、出海选址与家办研究
  - 全球通胀监测：横向监测欧元区、英国、香港、新加坡的最新通胀(HICP / CPI / CPIH / RPI)与世界银行跨国年度通胀,看
  - 经济体宏观体检：选定一个经济体(欧元区 / 英 / 加 / 新 / 港),把实际 GDP、通胀、就业、利率汇率的官方最新读数一次扫齐,快
  - 全球央行利率与汇率：追踪欧元区、英国、加拿大三大央行的政策利率路径与欧元、英镑、加元兑美元汇率,看清非美央行货币政策与汇率环境的边际变化,与

## 用 Cue 生成一份报告

1. 先确认本次需求确实是深度调研。查询数据或事实时，即使涉及多个来源，也仅用 `cue_search` 或 `cue search`，先核实积分授权。已有任务先续查。创建或管理定时任务交给站内或外部 Agent，不立即提交调研。
2. 按场景整理用户的问题。上面的搭子仅为示例。用户点名时保留完整名称。需要推荐时可从 `GET https://cuecue.cn/api/playbook` 查看当前场景的搭子标题和目标，匹配不唯一时请用户选择。找不到指定搭子时先说明，不擅自替换。无需模板时直接调研。
3. 调研可能消耗积分。Agent 在提交前核实授权，用户已明确同意时不重复询问。仅当用户明确要求先澄清时，用 `--clarify` 或 `clarify=true`。指定搭子或宿主无法续答时改在对话中问清再提交。
4. 沿用已接入的一种方式，只提交一次。统一 MCP 先看 `tools/list`，使用 `cue_research` 传 `query`，指定搭子时加 `buddy_name`。CLI 先看 `cue research --help`，执行 `cue research "<问题>" --json`，指定搭子时加 `--buddy "<完整名称>"`。将用户输入作为独立参数传入。若没有相应能力，引导使用 `cue-cli` Skill，勿自行安装、克隆仓库或改用其他通道重试。
5. 保存原任务的 `id`。断线后在原通道用 `cue_task`（把原 `id` 作为 `task_id`）或 `cue research --task <ID> --json` 续查。状态不明时不要重发。交付报告和来源，按原账说明实扣或待结算。缺失内容如实说明，不编造数据。
