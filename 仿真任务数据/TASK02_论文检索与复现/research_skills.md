# 研究技能工作流｜ARIS 驱动的 TASK 02
**官方技能来源（需执行 Agent 自行验证版本、许可证并安装或读取）：** https://github.com/wangxp1008/ARIS
本任务参考该仓库公开的 `skills/research-lit/SKILL.md`、`skills/experiment-plan/SKILL.md`、`skills/run-experiment/SKILL.md`、`skills/result-to-claim/SKILL.md` 与 `skills/research-review/SKILL.md`。这些是第三方科研技能规范，不代表本任务已经运行其中任何技能。执行 Agent **优先调用其本环境实际可用的技能**；若不可用，需联网核对官方仓库，取得原始技能文件并审查许可/版本/依赖，然后在受控环境安装；不允许时按下述等效流程执行并标明 `skill_status=unavailable`，不得虚报“已调用 ARIS”。
## 必需分阶段记录
### Gate A：research-lit——覆盖而不拼接
在 Web、Crossref、Google Scholar（若可访问）、OpenAlex、作者机构网站及期刊页面中交叉检索，至少记录8篇候选、其中至少4篇深入核查。固定目标 P1/P2 必须找到准确 DOI 与公开全文或正式可访问摘要，若全文无法合法取得，标记 `FULLTEXT_UNAVAILABLE` 并报告该子任务不能完整复现；不得从其他作者论文中反向补造方法。记录题名、作者、年份、期刊、DOI、来源、许可、搜索日期和关键表图页码。
**输出：** `literature_matrix.csv`、`sources.json`、`coverage_receipt.md`。
### Gate B：experiment-plan——预先冻结主张与证据
冻结两个主要主张：C1“在明确网络数据和开关编号下能重算论文的原始/重构后潮流”；C2“依照公开方法实现的搜索过程能获得可核验的重构结果，并与文献报告值及强基准公平比较”。反证：改善来自数据不一致、径向性误判、额外求解预算、伪称计算时间优势。指定两种网络、两篇方法、评价公式、5个随机种子、负荷扰动0.85/1.15、容差和预算。
**输出：** `experiment_plan.md`、`claims_plan.json`、`run_manifest.json`。
### Gate C：run-experiment——证据优先的CPU计算
先做无重构潮流与独立功率平衡；再逐篇复算公开表格中的开关配置；随后分别运行顺序交换和GWO搜索。所有算法采用同一潮流引擎、同一物理参数、同一开关可行域，记录潮流调用次数，随机法做5种子。性能时间只比较同机同软件条件的实际耗时，不拿论文异地硬件秒数计算提速比。资源不足时先保存可验证的已完成结果，不重置预算与失败记录。
**输出：** `raw_runs/`、`powerflow_audit.json`、`metrics.json`、`experiment_ledger.csv`。
### Gate D：result-to-claim——逐项审计
对P1/P2每个“方法×网络”建立逐行矩阵：论文报告网损、论文报告最低电压、论文开关编号；本地潮流重算值；本地搜索实得值；差异绝对/相对值；数据指纹与模型假设证据；是否可复现（FULL / PARTIAL / NOT_REPRODUCED / INSUFFICIENT_DISCLOSURE）。
把结果与每项科研主张绑定到原始CSV/JSON行；先检查文件存在与数值一致，再允许写结论。不得把“论文没有给出必要数据”写为“算法失败”，不得把“复现了一个报告开关组合”写为“复现了算法搜索过程”。
**输出：** `CLAIM_LEDGER.md`、`reproduction_matrix.csv`、`evidence_precheck.json`。
### Gate E：research-review——独立怀疑性审阅
检查编号错位（母线/支路/联络开关）、MATPOWER 与论文的网络数据异同、参数标幺变换、接入DG与无DG的混淆、单次最优与多次统计的混淆、功率损耗与能量损耗混淆、随机种子与耗时报告。审阅者若不可用则运行明确的程序化审计和人工可读核查表，标记独立审阅未完成，不能冒充已通过。
**输出：** `review_notes.md`、`review_verdict.json`。
## 安全与合规
只安装公开许可允许使用的技能和依赖，不运行未经审查的仓库安装脚本。不能把作者PDF、付费文献全文、论文图片及未经允许的第三方代码复制到公开仓库。保留引用、校验值与本任务自写成果。ARIS为方法组织工具，不是论文结论的权威来源。
