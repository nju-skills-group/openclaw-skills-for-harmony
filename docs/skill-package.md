# Skill 接收与发布包约定

这是本仓库的工程约定，不是官方平台规范。目标接口与实际验收需按对应渠道核对。参考[研究仓库移植指南（固定版本）](https://github.com/nju-skills-group/nju-openclaw-harmony-skill/blob/a9b0878a3b2789b5f9408545d8ec59566807ffcc/docs/05-protocols/openclaw-to-harmonyos-skill-porting-guide.md)。

## 1. 两种目标形态分开

| 形态 | 运行包 | 验收 |
| --- | --- | --- |
| 小艺平台 Skill `xiaoyi-platform` | `SKILL.md`、`module.json`，必要时资源/工具（本轮仅支持纯指令两文件包） | 对应小艺渠道实际安装、技能加载、模型输出与功能对照 |
| HarmonyOS ArkTS 应用 Skill | `SKILL.md`、ArkTS 入口、目标工程配置 | 对应工程构建、安装、系统智能体调度与回包 |

小艺 Work 测试不等同于鸿蒙设备或 ArkTS 系统调用；平台公开上架、其他账号可搜索安装、自动路由分别验证。

## 2. 小艺平台候选结构（首批纯指令型）

```text
candidates/xiaoyi-platform/<slug>/
  README.md
  SOURCE.md
  LICENSE
  manifest.json
  package/
    SKILL.md
    module.json
  tests/cases.json
  evidence/verification.md
  evidence/retest-template.md
```

正式发布时经独立 PR 迁入 `skills/<slug>/`，保留同一结构及固定运行文件，清单状态由 `candidate` 改为 `published`。若修改运行文件需重新生成哈希、区分版本并按新包补测。

- `manifest.json` 是**仓库元数据而非小艺 module.json**。记录 `schema_version: 1`、`type: xiaoyi-platform`、`status`、`slug`、`version`、`license`、来源及 `files`（运行文件的 SHA-256、字节数）。
- `<slug>` 小写字母、数字、单连字符分段，最多 64 字符。目录、`SKILL.md` 的 name 一致；版本与 `module.json` 一致。
- `SOURCE.md` 保存上游版本、许可、移植来源和差异。不得把第三方 Skill 重授权为仓库 MIT。
- `package/` 仅放本轮允许打包的两份运行文件；许可证、来源、测试及证据在外层保留。若第三方许可要求随再分发包附带额外文件，不适用本轮两文件打包规则，需先扩展经审核的格式。输出 ZIP 的顶层目录为 `<slug>/`。
- `tools/pack-xiaoyi.py` 校验清单、哈希和保守的简单字段，生成可重复 ZIP。它不是通用 YAML 解析器、官方平台验证器或安全审计器。`--candidate` 显式选择候选；缺少该参数只查正式包。文件中 `status` 声明不能代替 Review。

## 3. 原 ArkTS 正式包约定（保留）

```text
skills/<slug>/
  SKILL.md
  scripts/<Entry>.ets
  README.md
  SOURCE.md
  LICENSE (原许可要求时)
  evidence/verification.md
  evidence/demo.mp4 (或长期可访问的演示链接)
```

`tools/import.mjs` 仍为原文件级导入器，不支持平台包，也不完成 `skillProfiles`、Ability 绑定或构建。真实注册结构、权限及调用需另行验证。

## 4. 验收等级

1. **接收预审**：来源、许可声明、版本、实际包、哈希、功能范围和已知证据可追溯；合法再分发是前提，不以未经授权内容作为候选。
2. **静态打包**：结构、字段、校验和与归档内容一致；不计作目标运行。
3. **目标验证**：独立使用固定包安装并记录对应客户端/设备、模型或宿主、真实加载与业务结果，检查关键正常/异常/边界用例和差异。不确认的版本与渠道不得合并证据。
4. **正式发布**：完成许可审查、功能范围和回归验收、可复核演示、非作者 Review；在发布 PR 中记录批准及包版本，再进入 `skills/`。不要求用虚假的 `.ets` 包装平台 Skill。

原任务的五个 Skill、三步以内导入成功调用未完成。具体移植属于研究结项之外的延伸；不得把数量目标、自动导入或运行状态提前标成通过。
