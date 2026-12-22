# Cue Playbook 场景 Skills

**[English](README.md) · [中文](README.zh-CN.md)**

这里每个子目录是一个 **playbook 场景的 agent skill**（`<slug>/SKILL.md`）。加载后，外部编码 agent（Claude Code / 第三方）可以用 Cue 跑该场景的深度研究、取回带来源的报告。

## 使用方式

按需安装一个场景。沿用已连接的统一 Cue MCP 或 Cue CLI。场景负责整理问题和选择搭子，用户已授权后只提交一次。无需克隆仓库。用原任务号查报告、来源和费用。

```sh
npx skills add sensedeal/cue-skills --full-depth --skill cue-equity-research
```

维护时运行 `python3 scripts/gen_scene_skills.py` 预览变更。场景和示例来自 Cue，仓库统一维护执行说明。
