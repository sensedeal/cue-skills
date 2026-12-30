# DSH 组合包

**中文** · [English](README.md)

## 新接入

仓库根目录只挂载一个[统一 Cue MCP](https://cuecue.cn/hub#mcp)。若当前会话已有可用连接，直接复用。否则在 DSH 的运行环境设置 `CUE_API_KEY`，不要把密钥发到聊天中。

在本仓库根目录临时试用，或将已审核的提交安装到指定配置中。两种方式选一种。

```sh
dsh web --patch ./cordis.patch.yml
```

```sh
dsh plugin --profile web add "github:sensedeal/cue-skills#<commit>"
```

把 `<commit>` 替换成实际提交号。重启后在新会话查看 Cue 工具。普通 API Key 应有 `cue_ask`、`cue_search`、`cue_research`、`cue_reader`、`cue_task`、`cue_credit`。先查余额验证连接，不必提交付费任务。

公开 HTTPS 网址用 `cue_reader`。用户指定的本机文件请在文件所在设备运行 [Cue CLI](../cue-cli/SKILL.md)，例如 `cue reader "./报告.pdf"`。远程连接无法读取本地路径。

## 已有连接

升级根组合包会替换旧数据分组和独立解析入口。已有任务先在原连接续查，保留原配置和结果，避免重复提交。以下独立包供已有环境使用。

| Bundle | 作用 | 包名 |
|---|---|---|
| [`cue-omni-reader/`](cue-omni-reader) | 接入审校版 **Cue Omni Reader** MCP server → 工具 `mcp__omni__parse`、`…read_result`、`…save_result` 等 | `@cueai/dsh-omni-reader` |
| [`cue-omni-reader-guard/`](cue-omni-reader-guard) | 可选加固:`tools/pre-execute` 护栏,拒绝 SSRF(私网/保留主机),并对 `mcp__omni__parse` 施加白名单/同意 | `@cueai/dsh-omni-reader-guard` |
| [`cue-data-mcp/`](cue-data-mcp) | 把 Cue 的**公开数据** MCP 服务(制裁/监管/宏观/披露/法规/持仓/主体/学术/IPO/ESOP/回购/脚注/事实索引…)以原生 `mcp__cue_<domain>__*` 暴露(15 域 / ~104 工具,streamable-http) | `@cueai/dsh-cue-data-mcp` |

**Omni Reader** 接线包固定审校版 Bridge `@cueai/omni-reader-mcp@1.9.0`(永不用隐式 `latest`)。要固定其他审校版,改该 bundle 的 `cordis.patch.yml`(见其 `README.md`)。

[旧版使用指南](usage.zh-CN.md)

## 新增一个 bundle

新建 `dsh/<name>/`,内含 `package.json`(声明 `dsh.bundle.patch` + server 插件作为依赖)与对应的 `cordis.patch.yml`。跑 `python3 scripts/verify_dsh_bundles.py`(及 CI 门禁)校验。
