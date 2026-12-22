# Cue Playbook Scene Skills

**[English](README.md) · [中文](README.zh-CN.md)**

Each subdirectory here is an **agent skill for one playbook scene** (`<slug>/SKILL.md`). Loaded into an external coding agent (Claude Code / third-party), it runs that scene's deep research with Cue and returns a source-cited report.

## Running a scene

Install one scene as needed. Use the existing Cue MCP connection or Cue CLI. The scene helps select a buddy and frame the question. Submit once with spending permission. Resume the same task for results, citations and charges. No checkout required.

```sh
npx skills add sensedeal/cue-skills --full-depth --skill cue-equity-research
```

Run `python3 scripts/gen_scene_skills.py` to preview refreshes. Cue supplies scene content and examples. The generator keeps the execution instructions consistent.
