# OpenClaw Skills for HarmonyOS

> OpenClaw Skill 向 HarmonyOS / 小艺生态迁移的成果发布仓库。正式发布和待验收候选分开管理；当前正式 Skill 为 **1 个**（以正式发布 PR 合并至 main 为准）。

研究报告、适配原型、SkillIR 与原始实验在[主研究仓库](https://github.com/nju-skills-group/nju-openclaw-harmony-skill)维护。具体移植发布是丙组研究结项之外的独立延伸工作，不改变 C2 V2 静态评估结论。

## 当前状态

| 路线 | 状态 |
| --- | --- |
| 小艺平台 Skill（`xiaoyi-platform`） | 首个指令型 Skill [`release-notes-generator@0.1.0`](skills/release-notes-generator/README.md)，独立安装及 14 次调用已完成，核心业务通过，行为规范部分遵循 |
| HarmonyOS 应用 Skill（ArkTS） | 原文件级导入器保留；未完成自动注册、构建和系统调用 |
| 正式发布 | 1 个；原计划五个 Skill 未达成 |

- [`skills/`](skills/README.md)：仅正式验收通过的 Skill。
- [`candidates/`](candidates/README.md)：待验收的移植包，不计为正式发布。
- [`docs/skill-package.md`](docs/skill-package.md)：分路线的结构与验收规则。
- [`CONTRIBUTING.md`](CONTRIBUTING.md)：接收、Review 和发布流程。

## 小艺平台 Skill 下载与安装

首个正式包：[Release Notes Generator](skills/release-notes-generator/README.md)。要求 Python 3.10+；打包器使用标准库，无需额外依赖。

```bash
python tools/pack-xiaoyi.py --skill=release-notes-generator --check
python tools/pack-xiaoyi.py --skill=release-notes-generator --output=release-notes-generator-0.1.0.zip
```

输出为顶层同名 Skill 目录及其中两份运行文件，供平台导入测试。`--candidate` 必须显式选择，省略时仅查找 `skills/` 下的正式平台包。当前原型仅支持不依赖脚本或工具的两文件包，不能自动登录、安装、审核上架或调用模型。请按 Skill README 与[复测表](skills/release-notes-generator/evidence/retest-template.md)记录真实安装和调用。若文件已经存在，改用新路径，不覆盖旧包。

## HarmonyOS 应用 Skill（保留原工具）

需要 Node.js 22+。原 ArkTS 文件级工具不接受小艺平台包：

```bash
node tools/import.mjs --skill=<name> --target=/path/to/harmony-project --dry-run
node tools/import.mjs --skill=<name> --target=/path/to/harmony-project --files-only
```

仅复制正式包中的 `SKILL.md` 和 `scripts/*.ets` 到 `entry/skills/<name>/`，不修改 `module.json5`，不注册 Ability，不构建或运行。当前无正式 ArkTS 包，真实导入命令失败属预期。

## 开发检查

```bash
npm test
python -m unittest discover -s test -p "test_*.py"
```

两组测试分别检查原 ArkTS 文件复制行为与平台包打包；不是平台运行、许可证法律审查或正式发布证明。不得将测试夹具或候选作为已发布成果统计。
