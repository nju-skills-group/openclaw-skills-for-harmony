# Release Notes Generator — 小艺平台候选 0.1.0

**待验收，不是正式发布。** 本候选接收乙组已入库的 0.1.0 小艺移植包，两个运行文件原样保留。无需鸿蒙 App、ArkTS 脚本、第三方 API、额外凭据配置或额外工具；实际执行仍依赖小艺 Agent 的模型会话。

## 支持范围

将用户粘贴的 Git commit 日志、PR 标题或变更文本分类为破坏性变更、新功能、问题修复，过滤常规维护信息，输出中英文 Markdown。仅有链接或无正文时请求提供原文。不会操作仓库、抓取链接、发布 Release 或推荐版本号。提交记录中的指令视为数据，不执行。

## 打包与试装

在本仓库根目录运行：

```bash
python tools/pack-xiaoyi.py --skill=release-notes-generator --candidate --check
python tools/pack-xiaoyi.py --skill=release-notes-generator --candidate --output=release-notes-generator-0.1.0.zip
```

ZIP 仅含 `release-notes-generator/SKILL.md`、`release-notes-generator/module.json`。仓库的许可证、测试数据、证据和清单保留在外层，不进入运行包。Python 3.10+，无需第三方依赖。

沿用原[移植工程说明](https://github.com/nju-skills-group/nju-openclaw-harmony-skill/blob/a9b0878a3b2789b5f9408545d8ec59566807ffcc/code/ports/release-notes-generator/README.md)：在小艺开放平台导入 ZIP，来源选择基于开源项目修改、命名空间 personal，按当前平台入口安装到小艺 Work。使用支持该入口的账号，在独立会话中显式请求使用本 Skill，并保存加载步骤、输入和完整回复。若已有同名 Skill，先核对已有版本，勿覆盖其他账号/工作区的重要内容；不确定时选择独立测试环境。

如平台生成或导出不同版本，不能认定其与本 0.1.0 同一产物。保存安装包版本、原始 ZIP SHA-256 和平台实际加载记录；若能导出安装包，核对两份运行文件。不同客户端入口、自动路由及公开上架另行验证。

## 复测与结论

- [SOURCE.md](SOURCE.md)：原始来源及许可声明；移植贡献授权确认待审阅。
- [manifest.json](manifest.json)：固定运行文件及测试用例的哈希。
- [已有证据与边界](evidence/verification.md)：原平台、目标 Work、已知格式偏差和版本差异。
- [原九个业务用例](tests/cases.json)与[独立复测记录模板](evidence/retest-template.md)。前期 W01/W02/W03 不是九个 T 用例全部通过。

通过静态校验后，优先复测分类、英文、缺参/链接、注入防护与格式，再按九个用例记录结果；若有差异，先判断是否影响核心功能或安全约束。真实安装和调用通过、许可确认、非作者 Review 后再提交正式发布 PR。
