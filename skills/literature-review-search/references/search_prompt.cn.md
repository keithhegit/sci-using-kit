# 文献综述检索提示词模板

## 标准四列表格版本

请围绕以下研究主题进行在线文献检索：

`[填写研究主题]`

请优先寻找：

- 近 5 年高相关文献；
- 高被引经典文献；
- 综述论文、顶级会议/期刊论文、权威机构技术报告；
- arXiv、IEEE、ACM、Elsevier、Springer、CVF、MDPI、Nature、NASA、ESA、CCSDS 等可核验来源。

请输出中文表格：

| 参考文献名称 | 研究方法和研究结论 | 期刊/会议/机构名称 | 发表时间 |
|---|---|---|---|

要求：

- 每条文献必须核验题名、期刊/会议/机构和年份。
- 方法和结论必须来自摘要、论文正文或权威页面。
- 不能把二手模型总结当作引用来源。
- 如果无法核验，请标注"待核"或"不建议引用"。

## SCI 论文写作增强版本

请围绕以下研究主题进行文献检索，并将文献直接映射到论文 claim：

`[填写研究主题、系统、数据集、方法和应用场景]`

请输出中文表格：

| 参考文献名称 | 研究方法和研究结论 | 期刊/会议/机构名称 | 发表时间 | 与本研究的关系 | 可支撑的论文 claim | 核验状态 |
|---|---|---|---|---|---|---|

检索时请覆盖：

- 研究问题背景；
- 现有方法与系统；
- 数据集与 benchmark；
- 工程部署与硬件约束；
- 实验指标和评估方法；
- 研究空白与本项目可贡献之处。

输出后请补充：

- 可直接引用文献；
- 候选引用文献；
- 疑似幻觉或暂不建议引用文献；
- 仍需补充检索的问题。

## 示例查询组

- `[domain] system implementation [application scenario]`;
- `[domain] edge/cloud/on-device control architecture`;
- `[method] hardware-in-the-loop evaluation`;
- `[metric] benchmark dataset field measurement`;
- `[standard or protocol] operational constraint`;
- `[application] deployment limitation reproducibility`.
