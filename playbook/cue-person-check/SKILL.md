---
name: cue-person-check
description: >
  用 Cue 跑「人物核查」场景的深度研究：多源公开数据交叉、结论带来源。
  Run Cue deep research for the "Person Background Check" scenario.
  触发 Triggers: 人物核查、企业尽调、全网检索 / person background check, executive history, related entities
license: MIT
metadata:
  source: cuecue.cn/playbook
  scene: "人物核查"
  generated_from: /api/playbook
---

# Cue「人物核查」研究 skill

加载本 skill 后，你可以用 Cue 跑这个场景的深度研究（多源公开数据交叉、结论带来源链接）。

## 何时用
人物核查：企业尽调、全网检索、信披与监管。

## 当前可用搭子（仅供理解；运行时以 live 为准）
  - 个人背调底稿：穿透人物的全生命周期工商与司法轨迹，剥离当前在册与历史风险、映射其商业控制版图，产出可用于 IPO 或重大交易的背调底稿
  - 基金经理言行核查：他嘴上说的，和实际操作一致吗？把基金经理公开宣称的选股逻辑、换手与风控，和真实持仓、集中度、回撤归因逐项对账，揪出言行偏
  - 企业管理层风险体检：批量穿透企业董监高与实控人的对外任职、失信、限高与被执行，逐人定级排序，产出尽调前可用的管理层风险清单。
  - 实控人关联穿透：从一家企业穿透到实控人与最终受益人，画出其关联企业网络、对外担保圈、资金占用与隐性代持线索，识别关联交易与利益输送风险，
  - 关键人物批量核查：给一批人名，批量核查每人的失信、限高、被执行、行政处罚、股权冻结等公开风险，逐人定级、按风险排序，产出合作或准入前可用的

## 用 Cue 生成一份报告

1. 先确认本次需求确实是深度调研。查询数据或事实时，即使涉及多个来源，也仅用 `cue_search` 或 `cue search`，先核实积分授权。已有任务先续查。创建或管理定时任务交给站内或外部 Agent，不立即提交调研。
2. 按场景整理用户的问题。上面的搭子仅为示例。用户点名时保留完整名称。需要推荐时可从 `GET https://cuecue.cn/api/playbook` 查看当前场景的搭子标题和目标，匹配不唯一时请用户选择。找不到指定搭子时先说明，不擅自替换。无需模板时直接调研。
3. 调研可能消耗积分。Agent 在提交前核实授权，用户已明确同意时不重复询问。仅当用户明确要求先澄清时，用 `--clarify` 或 `clarify=true`。指定搭子或宿主无法续答时改在对话中问清再提交。
4. 沿用已接入的一种方式，只提交一次。统一 MCP 先看 `tools/list`，使用 `cue_research` 传 `query`，指定搭子时加 `buddy_name`。CLI 先看 `cue research --help`，执行 `cue research "<问题>" --json`，指定搭子时加 `--buddy "<完整名称>"`。将用户输入作为独立参数传入。若没有相应能力，引导使用 `cue-cli` Skill，勿自行安装、克隆仓库或改用其他通道重试。
5. 保存原任务的 `id`。断线后在原通道用 `cue_task`（把原 `id` 作为 `task_id`）或 `cue research --task <ID> --json` 续查。状态不明时不要重发。交付报告和来源，按原账说明实扣或待结算。缺失内容如实说明，不编造数据。
