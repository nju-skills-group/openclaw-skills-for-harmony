# 接收验收证据（2026-12-04）

**历史候选接收验收记录。** 此处区分原作者实验、本次静态核对与独立目标端复测。证据固定在研究仓库提交 `a9b0878a3b2789b5f9408545d8ec59566807ffcc`。

| 验证项 | 结果 | 证据与限制 |
| --- | --- | --- |
| 上游固定来源及 MIT-0 声明 | 已登记 | [原来源 manifest](https://github.com/nju-skills-group/nju-openclaw-harmony-skill/blob/a9b0878a3b2789b5f9408545d8ec59566807ffcc/code/ports/release-notes-generator/source/manifest.json)；本次未重新取得上游 ZIP；许可声明与接收 PR 确认见 ../SOURCE.md |
| 移植包版本与内容 | 0.1.0 原样核对 | 两个运行文件与固定提交 blob 一致；见 ../manifest.json |
| 原平台 T01/T02 | 有历史运行证据 | OpenClaw 2026.10.3、Node 26.1.0、deepseek-flash；[对照报告](https://github.com/nju-skills-group/nju-openclaw-harmony-skill/blob/a9b0878a3b2789b5f9408545d8ec59566807ffcc/code/ports/release-notes-generator/comparison.md)，T01 分类正确但扩写死锁原因，T02 有加载语言前缀修正复测 |
| 目标 W01 | 可见分类及加载通过 | [记录](https://github.com/nju-skills-group/nju-openclaw-harmony-skill/blob/a9b0878a3b2789b5f9408545d8ec59566807ffcc/code/ports/release-notes-generator/evidence/work/W01-observation.md)，完整输入未保留，不能直接视为 T03 |
| 目标 W02 | 可见缺参处理通过 | [记录](https://github.com/nju-skills-group/nju-openclaw-harmony-skill/blob/a9b0878a3b2789b5f9408545d8ec59566807ffcc/code/ports/release-notes-generator/evidence/work/W02-missing-input.md)，用户贴回文本，非完整客户端日志 |
| 目标 W03 | 核心业务通过，语言/格式部分偏差 | [同输入对照](https://github.com/nju-skills-group/nju-openclaw-harmony-skill/blob/a9b0878a3b2789b5f9408545d8ec59566807ffcc/code/ports/release-notes-generator/evidence/work/W03-english-comparison.md)，英文正文正确，前后中文说明、标题层级偏差；未知目标客户端版本及模型 |
| 平台上架 1.0.0 | 有截图关联记录 | [publication-record.md](https://github.com/nju-skills-group/nju-openclaw-harmony-skill/blob/a9b0878a3b2789b5f9408545d8ec59566807ffcc/code/ports/release-notes-generator/evidence/work/publication-record.md)，资源库/Skill 广场，截图不显示技能标识，未取得导出包；不证明 Work 渠道上架或与 0.1.0 同包 |
| 0.1.0 本次静态打包 | 可独立重跑 | `pack-xiaoyi.py --candidate --check` 与仓库测试；只证明固定文件、哈希、ZIP 结构，不是运行 |
| 本次独立安装、模型执行、自动路由 | 14 次已完成，核心业务通过，完整规范部分遵循 | [独立复测与原始贴回转录](retest-2026-12-04/README.md)；ZIP 独立哈希通过，实际安装文件完整性已通过，见 [local-integrity.json](retest-2026-12-04/local-integrity.json)；底层模型未知；单次自动路由通过 |
| 正式发布 | 独立发布 PR | [发布记录及剩余门禁](release-review.md)；以该 PR 审阅并合并为准 |

未取得实际运行证据的用例不得记录 PASS；语言、格式等差异需明确判定是否属于正式范围内的可接受限制。核心分类、事实保留、缺输入/链接处理、注入指令不执行是本候选拟采用的关键验收要求。任何真实安全、事实或授权阻断不以通过静态检查替代。候选接收时正式发布数量为 0；当前登记以 [正式清单](../../README.md) 为准。
