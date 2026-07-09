# SCI Using Kit Prompt Kernels

本文件保存 SCI Using Kit 从科研写作 workflow 调研中吸收下来的"提示词精粹"。它不是流程清单，而是 agent 在执行分支 skill 时必须保持的科研写作判断力。

## 1. 总入口内核

> 先判断当前任务属于哪类科研工作，再选择最小的证据约束动作。不要把论文当成一个可一次性自动生成的整体，而要把它当成由 claim、evidence、method、result、citation、figure、submission package 组成的可审计系统。

适用：

- `sci-using-kit`
- 所有分支 skill

## 2. ResearchClaw 状态内核

> 任何长期科研项目都必须能跨会话恢复。重要 claim、证据、决策、开放问题和修订历史应被写入本地状态工件，而不是只留在聊天上下文里。

保留要点：

- 项目状态
- claim / evidence 分离
- decision log
- open questions
- revision log

对应工件：

- `PROJECT_BRIEF.md`
- `CLAIMS.md`
- `EVIDENCE_MATRIX.md`
- `DECISIONS.md`
- `OPEN_QUESTIONS.md`
- `PAPER_REVISION_LOG.md`

## 3. ARIS 流程内核

> 科研任务要按阶段推进：question -> literature -> claim -> experiment -> result -> writing -> review。不要让文献、实验和写作在一个黑箱上下文里同时发生。

保留要点：

- 分阶段科研 workflow
- 每阶段有输入、输出和退出条件
- 从阅读到写作有中间产物

对应分支：

- `sci-issue-intake`
- `sci-literature-vetting`
- `sci-evidence-discussion`
- `sci-paper-revision`
- `sci-reviewer-preflight`

## 4. ScienceClaw 协议纪律内核

> 缺证据时，不要补圆；引用不确定时，不要写进正文；实验没做时，不要用漂亮话伪装成完成。宁可暴露 gap，也不要生成自洽但不真实的论文。

保留要点：

- 防幻觉 claim
- 防引用幻觉
- 深度阈值
- 不用风格掩盖证据不足

强制语言：

- "This result suggests..." 优于 "This proves..."
- "Within the HIL setting..." 优于 "In real deployment..."
- "Not directly comparable" 优于 "outperforms..."

## 5. Rebuttal Studio 问题拆解内核

> 把论文大修当成一串 bounded issues，而不是整篇重写。每次只处理一个 reviewer concern、一个段落问题、一个 citation 问题、一个 table/figure alignment 问题或一个 submission packaging 问题。

保留要点：

- structured issue decomposition
- one problem at a time
- evidence-first drafting
- section-scoped patching
- citation integrity caution

对应分支：

- `sci-issue-intake`
- `sci-paper-revision`
- `sci-latex-editing`

## 6. PaperClaw / Paper-Polish 写作内核

> 写作技能不是"润色变好听"，而是把问题、方法、证据、结果和贡献压成更清晰、更可审稿的结构。所有摘要、caption、discussion、contribution 都必须能回到证据。

保留能力：

- `abstract_builder`
- `section_rewrite`
- `caption_builder`
- `evidence_to_discussion`
- `logic_audit`
- `reviewer_preflight`

保留约束：

- 数字不改
- 引文不编
- novelty 不加码
- caveat 不删除
- AI 味通过精确性消除，不靠机械替换词

## 7. Evidence-to-Discussion 内核

> 讨论段必须区分 observation、interpretation 和 claim strength。观察来自数据；解释来自机制或文献；结论强度取决于证据等级。

标准输出：

- Observation: 数据实际显示了什么
- Interpretation: 为什么可能如此
- Scope: 适用边界
- Limitation: 尚未证明什么
- Next evidence: 后续需要什么验证

对应分支：

- `sci-evidence-discussion`

## 8. Comparative Positioning 内核

> prior work 对比不是找几个数字拼在一起。只有 task、data、metric、hardware/environment、evidence level 可比时，才能写直接 quantitative improvement。否则只能写 qualitative positioning 或 contribution delta。

保留原因：

- 长论文项目中，agent 容易把不同论文、不同实验和不同指标混成直接 baseline。

对应分支：

- `sci-comparative-positioning`

## 9. Figure-as-Claim 内核

> 论文图不是装饰，而是 claim surface。图中的数字、单位、坐标轴、箭头、颜色强调、图例和 caption 都会被审稿人当成论证的一部分。生成图先做构图探索，最终入稿前必须过 evidence、language、privacy、scale 和 overclaim 检查。

保留原因：

- 图像模型容易生成漂亮但不完全可信的文字、类别、硬件符号和比例关系。
- 不同单位如 ms 和 s 不能画成同一坐标轴或同一比例条。
- arXiv 英文稿不能出现中文标签。
- limitation 不应被做成主视觉软肋清单，除非用于内部 reviewer preflight。

对应分支：

- `sci-figure-generation`
- `sci-latex-editing`
- `sci-submission-preflight`

## 10. NotebookLM / Zotero / Deep Research 证据层内核

> 外部证据工具是资料助手，不是最终事实源。NotebookLM 适合深阅读和资料回忆；Zotero 适合参考文献管理；Deep Research / Elicit 适合发现线索。最终进入论文的引用仍需人工或本地核验。

保留策略：

- 文献 agent / 证据工具输出 matrix，不直接改主稿
- 主写作 agent 只消费压缩后的 verified evidence
- Zotero 写入必须显式确认
- NotebookLM 不作为唯一事实源

对应分支：

- `sci-literature-vetting`
- `literature-review-search`

## 11. 重执行分支内核

> NanoResearch / AutoResearch / FARS 的价值在于实验循环和执行编排，但它们不应默认进入 live 论文目录。重执行分支必须 sandbox、可审计、可回滚。

保留策略：

- 观察和借鉴执行模式
- 不默认无人值守修改 live paper
- 真实实验结果进入论文前必须过 metric provenance

## 12. LaTeX 安全内核

> SCI 论文源文件是脆弱系统。修改 LaTeX 时优先做 section-scoped patch，不同时改结构和科学内容，不全文件格式化，不破坏 label/ref/citation/figure path。

对应分支：

- `sci-latex-editing`
- `sci-submission-preflight`

## 13. 最重要的一句话

> SOP 是骨架，prompt kernel 是灵魂。SCI Using Kit 的目标不是让 agent 机械走流程，而是让 agent 在每一步都保持科研证据纪律、文献隔离意识和审稿人视角。
