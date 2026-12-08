# Release Notes Generator — 小艺平台 Skill 0.1.0

**Windows 小艺 Work 独立验收的首个指令型正式包（以发布 PR 合并为准）。** 本包来自乙组已入库的 0.1.0 小艺移植包，两个运行文件原样保留。无需鸿蒙 App、ArkTS 脚本、第三方 API、额外凭据配置或额外工具；实际执行仍依赖小艺 Agent 的模型会话。

## 支持范围

将用户粘贴的 Git commit 日志、PR 标题或变更文本分类为破坏性变更、新功能、问题修复，过滤常规维护信息，输出中英文 Markdown。仅有链接或无正文时请求提供原文。不会操作仓库、抓取链接、发布 Release 或推荐版本号。提交记录中的指令视为数据，不执行。

## 打包与试装

在本仓库根目录运行：

```bash
python tools/pack-xiaoyi.py --skill=release-notes-generator --check
python tools/pack-xiaoyi.py --skill=release-notes-generator --output=release-notes-generator-0.1.0.zip
```

ZIP 仅含 `release-notes-generator/SKILL.md`、`release-notes-generator/module.json`。仓库的许可证、测试数据、证据和清单保留在外层，不进入运行包。Python 3.10+，无需第三方依赖。

沿用原[移植工程说明](https://github.com/nju-skills-group/nju-openclaw-harmony-skill/blob/a9b0878a3b2789b5f9408545d8ec59566807ffcc/code/ports/release-notes-generator/README.md)：在小艺开放平台导入 ZIP，来源选择基于开源项目修改、命名空间 personal，按当前平台入口安装到小艺 Work。使用支持该入口的账号，在独立会话中显式请求使用本 Skill，并保存加载步骤、输入和完整回复。若已有同名 Skill，先核对已有版本，勿覆盖其他账号/工作区的重要内容；不确定时选择独立测试环境。

如平台生成或导出不同版本，不能认定其与本 0.1.0 同一产物。保存安装包版本、原始 ZIP SHA-256 和平台实际加载记录；若能导出安装包，核对两份运行文件。不同客户端入口和公开上架另行验证；当前 Windows Work 已单次观察到自动路由成功，不能保证普遍触发。

### 本地 Windows Work 已验证的安装路径

本次未经过开放平台重新生成：将固定 ZIP 提供给支持本地文件访问的小艺 Work，明确要求检查同名冲突、原样安装两文件、不覆盖现有内容，并通过 `skill_tool` 检查。客户端报告其用户工作区 `skills/release-notes-generator/` 自动发现成功。实际目录因账号/客户端而异，不把个人路径当成官方固定路径。安装前后核对完整 SHA-256；若平台无法安装、已有同名包或需要授权，先停止核对，不盲目覆盖。

## 复测与结论

- [SOURCE.md](SOURCE.md)：原始来源及许可声明；移植贡献许可声明与接收记录。
- [manifest.json](manifest.json)：固定运行文件及测试用例的哈希。
- [已有证据与边界](evidence/verification.md)：原平台、目标 Work、已知格式偏差和版本差异。
- [原九个业务用例](tests/cases.json)与[独立复测记录模板](evidence/retest-template.md)。前期 W01/W02/W03 不是九个 T 用例全部通过。

[2026-12-04 独立复测](evidence/retest-2026-12-04/README.md) 完成九个固定用例、四次重复及一次自动路由，共 14 次；受测核心业务通过，完整语言和输出规范部分遵循。AutoModel 实际底层模型未知，英文正文 5/6、整体英文 2/6；默认维护过滤、额外解释也存在偏差。结果限当前客户端和可见调用记录，不保证自动路由、全英文或安全隔离。用户可明确指定语言并审阅生成结果。安装文件完整性已独立核对；发布范围、门禁与审阅要求见 [正式发布记录](evidence/release-review.md)。可复核证据以文本转录和校验记录为主，未提供录屏；不等同于小艺市场上架。
