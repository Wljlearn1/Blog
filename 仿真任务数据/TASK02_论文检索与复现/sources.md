# 文献与数据来源

## 选文范围

优先检索下列期刊及同级别电力与能源期刊的原创研究。按研究问题、数据完整性和计算条件确定复现对象，记录期刊选择依据。各项研究以 DOI 区分。正式卷期和已有 DOI 的 Early Access 版本均可纳入。核对勘误与撤稿信息，记录实际使用的版本。

| 期刊 | 检索起点 | 核查重点 |
| --- | --- | --- |
| IEEE Transactions on Power Systems | [An Enhanced IEEE 33 Bus Benchmark Test System for Distribution System Studies](https://doi.org/10.1109/TPWRS.2020.3038030) | 增强算例与原始馈线的差异、是否包含可比较的运行方案 |
| IEEE Transactions on Smart Grid | [Distribution Network Reconfiguration for Short-Term Voltage Stability Enhancement: An Efficient Deep Learning Approach](https://doi.org/10.1109/TSG.2021.3097330) | 动态模型、扰动时刻、故障清除条件和训练成本 |
| IEEE Transactions on Sustainable Energy | [Health-Aware Joint Optimization of Lithium-Ion Battery Dispatch, PV Reactive Power Control, and Distribution Network Reconfiguration](https://doi.org/10.1109/TSTE.2026.3715535) | 电池退化参数、时序输入和不同时间尺度的决策关系 |

表中条目供检索使用。纳入前须确认全文与必要参数可合法获取，采用可追溯的 IEEE 测试系统，能明确定位主结果及其对照组。仅提供算例而缺少方法对照的文献可作数据来源。若动态模型、训练数据或设备参数无法取得，记录缺项并在试验前另选符合条件的研究。

## 检索记录

在 [IEEE Xplore](https://ieeexplore.ieee.org/) 按刊名限制检索范围，将 distribution network 与 reconfiguration、voltage control、photovoltaic integration 或 storage scheduling 分组组合。沿算例引用和补充材料追溯原始数据。记录检索日期、检索式、题名、作者、DOI、全文版本、目标表图、数据可得性及取舍依据。

## 算例来源与变更

- 根据原文引用定位测试系统。采用 [MATPOWER](https://github.com/MATPOWER/matpower/tree/master/data) 数据时，固定发行版或提交号和算例文件路径。节点数相同不能作为版本一致的依据。
- 保存原始文件的 SHA-256。核对节点数、在运支路数、常开支路、总有功与无功负荷、平衡节点和电压基准。三相算例另核对相序、缺相支路及负荷接线方式。
- 对文献改动逐条登记原值、新值、单位、来源页码和转换公式。图中读取的数据保留坐标标定方式、采样点与估读误差。缺失参数单列，不填作零值。
- 作者程序记录仓库地址、提交号、运行入口及本地修改。受限材料仅登记合法访问路径与校验值，按原许可确定可分发范围。
