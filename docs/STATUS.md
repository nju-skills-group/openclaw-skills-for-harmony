# 发布仓库进度与验收状态

> 2026-12-08 首个正式发布 PR；以合并至 main 为实际发布。研究结项独立于本仓库，具体移植发布不阻塞结项。

| 事项 | 当前成果 | 待办 |
| --- | --- | --- |
| 原基础设施 | MIT 自有代码、文档、Node.js 导入器、历史 CI | 保持原文件级能力与测试，不宣称系统注册通过 |
| 小艺平台包 | 两文件指令型打包器、固定内容清单、独立测试 | 已完成 Windows Work 本地安装与模型复测；其他渠道未验 |
| 首个 Skill | [Release Notes Generator 0.1.0](../skills/release-notes-generator/README.md)，研究仓库 PR #36 来源、接收 PR #1 已合并 | [14 次复测](../skills/release-notes-generator/evidence/retest-2026-12-04/README.md) 核心业务通过，实际安装文件完整性通过；[发布门禁](../skills/release-notes-generator/evidence/release-review.md) 由独立发布 PR 确认 |
| 正式 Skill | 1 个（以发布 PR 合并为准；原计划 5 个未达成） | 不将候选、合成夹具或平台 1.0.0 上架截图冒充本仓库正式发布 |
| ArkTS 系统调度 | 保留原文件级导入器；研究仓库另有独立工程验证 | 本仓库真实 ArkTS 包注册/导入/调用仍未完成 |

本仓库只接收或发布实际移植包；C1、C2 V2、C3 研究文档与历史实验仍以[研究仓库丙组目录](https://github.com/nju-skills-group/nju-openclaw-harmony-skill/tree/main/docs/04-methodology/group-c)为权威记录。现有 Windows Work 业务证据不能扩大到未测的鸿蒙设备、其他模型或普遍自动路由；单次不点名调用成功。正式发布仅按实际证据更新。
