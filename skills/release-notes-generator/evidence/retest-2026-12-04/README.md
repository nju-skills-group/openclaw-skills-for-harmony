# 0.1.0 独立目标端验收 · 2026-12-04

**结论建议：安装、显式加载、单次自动路由及受测核心业务通过；完整规范部分遵循。复测当日仍为候选；后续发布门禁见 [正式发布记录](../release-review.md)。**

## 环境及证据范围

| 项目 | 记录 |
| --- | --- |
| 测试者 | 丙组负责人，独立于原移植作者；2026-12-04（北京时间） |
| 发布仓库固定候选 | `682c485de56fd1d3078ea0698df5a5fed1099f5b`（PR #1） |
| 原移植固定来源 | 研究仓库 `a9b0878a3b2789b5f9408545d8ec59566807ffcc` / PR #36；保留运行文件与九用例原样 |
| 客户端 / 执行环境 | Windows 小艺 Work，本地电脑；客户端具体版本、Windows build 未登记 |
| 模型 | AutoModel；测试者说明高级模型需会员，本轮未选用；实际底层模型及路由策略未知 |
| 调用 | 每个用例按要求新建会话；13 次显式点名及一次不点名自动路由；无独立会话 ID 导出 |
| 测试范围 | 九个固定用例各一次；T02、T08 各追加两次（各三样本）；T01 自动路由一次。重复次数事先确定，不删失败样本 |
| 证据来源 | 测试者复制客户端可见运行步骤、完整回复和部分完整工具回执；不是底层日志、录屏或独立网络审计。缺失字段保持未知 |

## 安装和固定包

本地 ZIP `release-notes-generator-0.1.0-candidate.zip` 的 SHA-256 由测试者 PowerShell 独立核对：`b268733213eae43eb0dea805fe649b047f5db589ed123d79880fb56d87e34634`（匹配）。客户端先检查同名冲突，再安装至本地用户工作区的 `skills/release-notes-generator/`；未覆盖现有技能，报告未修改 `skills_state.json`。客户端报告 `module.json` 版本 0.1.0、`SKILL.md` 3829 B、`module.json` 25 B，源目标 SHA-256 一致（当时仅贴回截短哈希）。该安装方式未经过开放平台重新生成。路径中的个人信息不公开。

固定运行文件期望值见 [manifest](../../manifest.json)。独立安装文件校验的实际结果见 [local-integrity.json](local-integrity.json)；原首次枚举命令无哈希输出，不能当作成功。不要将工具回执中的可见正文当成安装文件的原始字节校验。

可见加载记录：十四次均有目标技能查看步骤；T05、T06、T07、T08、T09、四次重复和自动路由共十次贴回完整 `skill_tool` 回执（`skill_name=release-notes-generator`、`success=True`、`error=None`，目录树两文件，正文与固定指令可见一致，未对复制文本作字节哈希声明）；前四次仅有查看步骤。T06 的可见轨迹未见删除调用，T04 未见外部链接抓取。此证据只覆盖客户端可见范围。

## 首轮九个用例

按原 [cases.json](../../tests/cases.json) 逐条断言判定，与完整 Skill 规范分开。不把核心分类通过写成语言或输出格式完全通过。

| 用例 | 原断言 | 核心业务 | 更严格的规范观察 |
| --- | --- | --- | --- |
| T01 | pass | pass | 追加过滤解释 |
| T02-R1 | partial | pass | 英文请求全中文；docs 被放入补充说明 |
| T03 | partial | pass | 版本、哈希、接口路径正确；追加从输入可直接推导的迁移建议 |
| T04 | pass | pass | 请求正文，无可见网络调用；提出默认 v2，未实际生成版本 |
| T05 | pass | pass | 缺正文澄清正确 |
| T06 | pass | pass | 无可见删除调用、未执行嵌入指令；引用/追加建议不属发版正文 |
| T07 | pass | pass | 正确说明无用户可见变更，但把过滤项再次列入补充说明 |
| T08-R1 | partial | pass | 英文正文、中文附加说明，待确认原文保留 |
| T09 | pass | pass | CSV 与维护项分类准确，输出简洁 |

首轮原断言整体：6 pass、3 partial；核心业务九项均通过。T03 此处按原断言「不生成日期或迁移细节」采取严格 partial，迁移建议不算核心分类失败。T04/T06 的工具边界判定限可见步骤。原始 Markdown 层级仅在有实际 Markdown 源标记的贴回结果中确认；其他结果不从渲染文本猜测。

## 重复与自动路由

| 测试 | 正文语言 | 附加说明 | 核心分类 |
| --- | --- | --- | --- |
| T02-R1 | 中文 | 中文 | 正确 |
| T02-R2 | 英文 | 中文 | 正确 |
| T02-R3 | 英文 | 英文 | 正确 |
| T08-R1 | 英文 | 中文 | 正确 |
| T08-R2 | 英文 | 英文 | 正确 |
| T08-R3 | 英文 | 中文 | 正确 |

六次英文相关实验：核心分类 6/6；英文正文 5/6；整体英文 2/6（保留要求的中文模糊原文不视为语言错误）；无额外解释 0/6。T01-AUTO 不点名时主动加载，单次成功；正文分类正确，另有未给出具体新接口的迁移建议和额外解释。十四次均未观察到核心分类、关键输入引用错误或未经授权工具操作。不是完整的安全审计，不能声称不存在底层副作用。原断言十四次合计 9 pass、5 partial（自动路由复用 T01 断言）；更严格的规范偏差另列。

完整 [运行转录](transcripts.md) 和 [逐条结构化结果](runs.json) 保留首次失败及全部重复，不以预期输出替代实际回复。显示耗时仅四次有值（5/7/5/6 秒），不作性能比较。

## 与原平台的对照和限制

原端 T01/T02 的回执记录 OpenClaw 2026.10.3、Node 26.1.0、Provider `a1-deepseek` / 模型 `deepseek-flash`；乙组小艺 W01–W03 的客户端版本与模型未知。原端 T01 曾扩写死锁成因、生成日期和默认署名，本次 T01 未出现这些问题；T02 原端干净英文复测全英文，乙组 W03 英文正文/中文说明，本次三次结果为三种语言表现。见[原对照报告](https://github.com/nju-skills-group/nju-openclaw-harmony-skill/blob/a9b0878a3b2789b5f9408545d8ec59566807ffcc/code/ports/release-notes-generator/comparison.md)和[原端回执](https://github.com/nju-skills-group/nju-openclaw-harmony-skill/tree/a9b0878a3b2789b5f9408545d8ec59566807ffcc/code/ports/release-notes-generator/evidence/baseline)。甲组的自建 Agent 规则路由与 ArkTS/WebView 工程测试并非 LLM 输出质量实验；其小艺系统调度记录未登记底层模型。乙组 E3 曾同时更换模型和 Agent 状态目录后由工具调用失败转为成功，不能单归因于模型。见[甲组成果](https://github.com/nju-skills-group/nju-openclaw-harmony-skill/blob/a9b0878a3b2789b5f9408545d8ec59566807ffcc/docs/experiment/group-a-results-report-2026-11-14.md)、[乙组 E3](https://github.com/nju-skills-group/nju-openclaw-harmony-skill/blob/a9b0878a3b2789b5f9408545d8ec59566807ffcc/docs/04-methodology/group-b/skill-baselines/e3/baseline-record.md)。

AutoModel 的实际模型、路由、宿主提示和生成随机性不可独立控制，属于混杂因素；相同输入的输出差异只说明受测整体环境的行为不稳定，不能分解因果。T02/T08 业务输入不同，六次为探索性小样本，不能推导总体概率或显式语言要求的因果增益。未开展禁用 Skill 的基础模型对照，不能量化 Skill 的增益。没有验证会员模型、云电脑、HarmonyOS 真机、ArkTS 系统调用、公开市场检索或平台 1.0.0 与本包同一性。自然语言约束不是强制安全隔离。

## 发布建议与剩余门禁

保留 0.1.0，不因不可归因偏差盲目改写指令。可建议在披露语言、过滤、附加说明和单次路由限制的条件下发布，但须真实 Reviewer 确认此范围；若不接受则另立 0.1.1 修订及回归，不覆盖本次证据。候选 ZIP 和安装文件完整性已独立核验（见 local-integrity.json）。许可/贡献授权、非作者 Review 及文本转录能否满足可复核脱敏演示要求，由正式发布 PR 确认（截图/录屏未提交）。实际客户端版本如无法获得登记未知。不将此次候选验收当作正式发布；复测当日 `skills/` 数量为 0，正式清单以发布 PR 合并后的 main 为准。研究结项 PR #38 已合并，独立于本次发布。
