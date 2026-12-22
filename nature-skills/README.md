# Nature Skills 使用指南

[返回 MEMS 学习](../README.md) · [中文工科论文写作](../mems-thesis-zh/SKILL.md) · [上游项目](https://github.com/Yuan1z0825/nature-skills)

这套社区工具与 Nature 期刊没有官方隶属关系。下表收录 8 个模块，点击名称可读使用说明。只需阅读或改稿时，将目标模块和它引用的材料提供给所用工具即可。支持文件夹式技能的工具可按需复制所需目录及同级的 <code>nature-shared</code>，保留子目录结构。文件放在资料包中不会自动安装或运行。

## 从一篇论文到一段讨论

先用 [paper-xray](skills/nature-paper-xray/SKILL.md) 阅读正式发表的论文，标明输入、观测量和公式的假设。再用 [paper-card](skills/nature-paper-card/SKILL.md) 保留图号、页码及实验条件。英文投稿可用 [writing](skills/nature-writing/SKILL.md) 组织讨论，中文学位论文可接着读[模型与结果段写法](../mems-thesis-zh/references/模型与结果段写法.md)。最后用 [reviewer](skills/nature-reviewer/SKILL.md) 对照原图检查结论。

> 示例请求　请依据提供的原文，说明作者怎样区分谐振器的本征频率、实测反射谷频率与拟合极点。按原式号列出推导所用近似，用一段中文讨论扫距实验能支持的结论。缺少的数据单列，保留原单位和测试条件。

## 模块目录

| 模块 | 适合的任务 |
| --- | --- |
| [nature-reader](skills/nature-reader/SKILL.md) | 对照原文阅读，核对图、表和式号 |
| [nature-paper-xray](skills/nature-paper-xray/SKILL.md) | 追踪一篇论文的推导、实验选择和关键假设 |
| [nature-paper-card](skills/nature-paper-card/SKILL.md) | 把方法、数据和出处整理成可查的文献卡 |
| [nature-writing](skills/nature-writing/SKILL.md) | 组织论文的论点、结构、章节和投稿材料 |
| [nature-polishing](skills/nature-polishing/SKILL.md) | 润色已有稿件，检查单位、术语和结论强度 |
| [nature-reviewer](skills/nature-reviewer/SKILL.md) | 模拟审稿，按证据和重要性排列问题 |
| [nature-response](skills/nature-response/SKILL.md) | 逐条组织审稿意见、答复和修订位置 |
| [nature-shared](skills/nature-shared/SKILL.md) | 提供共用的写作原则、术语和核对规则，需与其他模块并列保存 |

## 来源和范围

取自 [Yuan1z0825/nature-skills 的固定版本](https://github.com/Yuan1z0825/nature-skills/tree/bbfb140bf5ce6172eac39a92f705cd187d0402bf)，提交号为 <code>bbfb140bf5ce6172eac39a92f705cd187d0402bf</code>。上游项目采用 [Apache License 2.0](LICENSE)。

本仓库保留上游模块的相对路径。写作模块中 25 个示例改为本项目原创的 MEMS 教学材料，文件名沿用上游以便索引使用。另修订了部分导航链接和措辞，改动在文件中标明。未附阅读器与文献卡的评测样本、其他模块及其第三方素材。需要额外工具时，请到上游固定版本查看依赖和使用条件。本指南由本项目另行编写。
