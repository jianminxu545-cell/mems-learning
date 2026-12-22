# 设计一个可独立检验的估计模块

> MEMS Learning 改编说明　此处以原创 MEMS 教学示例替换[上游例文](https://github.com/Yuan1z0825/nature-skills/blob/bbfb140bf5ce6172eac39a92f705cd187d0402bf/skills/nature-writing/references/examples/method/module-design-instant-ngp.md)，保留原路径以兼容模块索引。示例描述假设场景，不代表已有实验结果。

To test sensitivity to the fitting window, we fix the measured trace and refit it over nested spans centred on the same preliminary frequency. The output is a curve of the estimated pole frequency against window width.

**使用建议**　说明中心的选择和每个窗口包含的采样点数。
