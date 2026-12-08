# 来源与许可

- 原始 Skill：[`sunny0826/release-notes-generator@1.0.0`](https://clawhub.ai/sunny0826/skills/release-notes-generator)，原正文 name 为 `release-notes`。
- 上游许可声明：MIT-0，由固定版 `skill-card.md` 与 registry metadata 登记。源 ZIP 的原下载 URL、SHA-256 和解包清单见[原 manifest](https://github.com/nju-skills-group/nju-openclaw-harmony-skill/blob/a9b0878a3b2789b5f9408545d8ec59566807ffcc/code/ports/release-notes-generator/source/manifest.json)，[skill-card.md](https://github.com/nju-skills-group/nju-openclaw-harmony-skill/blob/a9b0878a3b2789b5f9408545d8ec59566807ffcc/code/ports/release-notes-generator/source/upstream-1.0.0/skill-card.md)。原 ZIP SHA-256：`6010a0729ba3c688a423d8397f1ca808603fb6fbb66599a5dbe68f4957cdc557`（原记录，本次未重新下载）。
- 移植人：娄懿（ue-fn）；研究仓库 [PR #36](https://github.com/nju-skills-group/nju-openclaw-harmony-skill/pull/36)，[固定提交目录](https://github.com/nju-skills-group/nju-openclaw-harmony-skill/tree/a9b0878a3b2789b5f9408545d8ec59566807ffcc/code/ports/release-notes-generator)。移植正文也明确声明 MIT-0，本包保留原声明及 MIT-0 文本，不改为仓库 MIT。移植者已在研究仓库 PR #36 提交该许可声明及可公开证据。接收仓库 [PR #1](https://github.com/nju-skills-group/openclaw-skills-for-harmony/pull/1) 正文勾选来源许可及移植贡献授权确认；仅记录此声明，不代签额外授权。正式发布前须在发布 PR 中复核。
- 本仓库接收版本为 0.1.0。`package/SKILL.md` 与 `package/module.json` 的字节和 Git blob 已与上述提交核对；原测试用例同样原样保留，见 manifest。没有改写业务提示、修复格式偏差或提高运行版本号。
- 原移植修改：统一名称，补小艺 module.json，明确破坏性变更优先、无正文时澄清、语言与缺少日期规则，删除不适用的默认署名；原端/目标端行为差异见[移植记录](https://github.com/nju-skills-group/nju-openclaw-harmony-skill/blob/a9b0878a3b2789b5f9408545d8ec59566807ffcc/code/ports/release-notes-generator/port-record.md)。运行包不包含上游 evals 与其他参考文件。

本次只接收固定版本及必要测试材料，不复制账号信息、数据库或未脱敏轨迹；不将小艺平台上架 1.0.0 等同于 0.1.0。许可文本以[SPDX MIT-0](https://spdx.org/licenses/MIT-0.html)为参考，发布门禁见 [正式发布记录](evidence/release-review.md)。
