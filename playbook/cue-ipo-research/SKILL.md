---
name: cue-ipo-research
description: >
  用 Cue 跑「IPO研究」场景的深度研究：多源公开数据交叉、结论带来源。
  Run Cue deep research for the "IPO Research" scenario.
  触发 Triggers: IPO研究、信披与监管、财务与业绩 / ipo pipeline, prospectus review, ipo inquiry, pre-ipo equity, fundraising plan
license: MIT
metadata:
  source: cuecue.cn/playbook
  scene: "IPO研究"
  generated_from: /api/playbook
---

# Cue「IPO研究」研究 skill

加载本 skill 后，你可以用 Cue 跑这个场景的深度研究（多源公开数据交叉、结论带来源链接）。

## 何时用
IPO研究：信披与监管、财务与业绩、公司事件与资本运作。

## 当前可用搭子（仅供理解；运行时以 live 为准）
  - IPO项目进度雷达：按行业、板块与审核状态筛选 A 股在审 IPO 项目，逐项目还原从受理到发行的关键节点与最新动态，为投行项目储备、机构打
  - 问询焦点追踪：追踪 A 股 IPO 审核问询的焦点事项与监管关注方向：按主体还原其收到的审核问询内容（问询焦点/问询函/审核问询），按
  - 招股书穿透底稿：按章节穿透目标公司的招股说明书，形成可复核的尽调底稿：业务与技术、收入与财务、募投项目、风险因素四大板块逐项提取，并区分
  - 股权演变与激励核验：按主体还原上市前股权演变与员工持股安排：从设立至今的历次增资历史与股权转让历史（时点/金额/入股价格/交易方）、当前股权
  - 募投与可比公司分析：梳理拟上市主体的募集资金投向与同行业可比公司：募投项目构成与募集资金运用安排（项目名/总投资/拟用募集资金/投向）、可比

## 用 Cue 生成一份报告

1. 先确认本次需求确实是深度调研。查询数据或事实时，即使涉及多个来源，也仅用 `cue_search` 或 `cue search`，先核实积分授权。已有任务先续查。创建或管理定时任务交给站内或外部 Agent，不立即提交调研。
2. 按场景整理用户的问题。上面的搭子仅为示例。用户点名时保留完整名称。需要推荐时可从 `GET https://cuecue.cn/api/playbook` 查看当前场景的搭子标题和目标，匹配不唯一时请用户选择。找不到指定搭子时先说明，不擅自替换。无需模板时直接调研。
3. 调研可能消耗积分。Agent 在提交前核实授权，用户已明确同意时不重复询问。仅当用户明确要求先澄清时，用 `--clarify` 或 `clarify=true`。指定搭子或宿主无法续答时改在对话中问清再提交。
4. 沿用已接入的一种方式，只提交一次。统一 MCP 先看 `tools/list`，使用 `cue_research` 传 `query`，指定搭子时加 `buddy_name`。CLI 先看 `cue research --help`，执行 `cue research "<问题>" --json`，指定搭子时加 `--buddy "<完整名称>"`。将用户输入作为独立参数传入。若没有相应能力，引导使用 `cue-cli` Skill，勿自行安装、克隆仓库或改用其他通道重试。
5. 保存原任务的 `id`。断线后在原通道用 `cue_task`（把原 `id` 作为 `task_id`）或 `cue research --task <ID> --json` 续查。状态不明时不要重发。交付报告和来源，按原账说明实扣或待结算。缺失内容如实说明，不编造数据。
