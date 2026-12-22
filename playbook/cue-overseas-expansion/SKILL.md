---
name: cue-overseas-expansion
description: >
  用 Cue 跑「出海企业线索」场景的深度研究：多源公开数据交叉、结论带来源。
  Run Cue deep research for the "Overseas Expansion Leads" scenario.
  触发 Triggers: 出海企业线索、企业尽调、信披与监管 / overseas expansion, sanctions screening, export control
license: MIT
metadata:
  source: cuecue.cn/playbook
  scene: "出海企业线索"
  generated_from: /api/playbook
---

# Cue「出海企业线索」研究 skill

加载本 skill 后，你可以用 Cue 跑这个场景的深度研究（多源公开数据交叉、结论带来源链接）。

## 何时用
出海企业线索：企业尽调、信披与监管、全网检索。

## 当前可用搭子（仅供理解；运行时以 live 为准）
  - 跨境法规调研：定向检索目标司法辖区法律法规原文与核心条款，提炼立法背景与适用边界，每个结论附原始出处可逐条回查。
  - 跨境制裁与海外执法筛查：跨境合作前，先看清对方的海外合规记录。对主体及关联名单做制裁名单、海外监管披露、经纪合规与执法记录筛查，产出一份可逐条回
  - 目的地国营商准入扫描：扫一遍目的地国的外商投资准入——负面清单、敏感行业审批、税务/劳动/数据合规要点，产出可回查的落地底稿。
  - 出海企业资质尽调底稿：ODI备案核实、海外实体关系梳理、海关AEO与海外涉诉筛查，产出可回查的出海资质底稿。
  - 出海企业跨境业务线索：锁定指定区域内有ODI备案、实际出海动作的跨境企业，按开户/结算/发债/并购等需求精准匹配商机，输出可派单的线索清单。

## 用 Cue 生成一份报告

1. 先确认本次需求确实是深度调研。查询数据或事实时，即使涉及多个来源，也仅用 `cue_search` 或 `cue search`，先核实积分授权。已有任务先续查。创建或管理定时任务交给站内或外部 Agent，不立即提交调研。
2. 按场景整理用户的问题。上面的搭子仅为示例。用户点名时保留完整名称。需要推荐时可从 `GET https://cuecue.cn/api/playbook` 查看当前场景的搭子标题和目标，匹配不唯一时请用户选择。找不到指定搭子时先说明，不擅自替换。无需模板时直接调研。
3. 调研可能消耗积分。Agent 在提交前核实授权，用户已明确同意时不重复询问。仅当用户明确要求先澄清时，用 `--clarify` 或 `clarify=true`。指定搭子或宿主无法续答时改在对话中问清再提交。
4. 沿用已接入的一种方式，只提交一次。统一 MCP 先看 `tools/list`，使用 `cue_research` 传 `query`，指定搭子时加 `buddy_name`。CLI 先看 `cue research --help`，执行 `cue research "<问题>" --json`，指定搭子时加 `--buddy "<完整名称>"`。将用户输入作为独立参数传入。若没有相应能力，引导使用 `cue-cli` Skill，勿自行安装、克隆仓库或改用其他通道重试。
5. 保存原任务的 `id`。断线后在原通道用 `cue_task`（把原 `id` 作为 `task_id`）或 `cue research --task <ID> --json` 续查。状态不明时不要重发。交付报告和来源，按原账说明实扣或待结算。缺失内容如实说明，不编造数据。
