# ARIS 科研流程
从 https://github.com/wangxp1008/ARIS 核对 skills/<name>/SKILL.md 并调用可用技能。skills_log.json 记录提交号、输入、输出、时间及状态。无法调用时标明 unavailable，执行等效步骤并记录原因。自审须与独立评审区分。
1. research-lit 生成 literature_matrix.csv 和 sources.json。每刊至少3篇候选及2篇全文核查，记录检索式、作者、DOI、来源、许可、图表页码及取舍。
2. experiment-plan 生成 plan.json。每刊冻结1篇、2项主张、证据位置、模型、对照、指标、阈值及预算，记录时间与哈希。
3. run-experiment 生成逐次命令、配置、原始输出、耗时和失败日志。
4. result-to-claim 在 claims.csv 将每条结论关联到论文位置、运行编号、原始文件和重算公式。
5. research-review 在 review.md 逐项核查证据、基线公平性、物理约束及未解决问题。