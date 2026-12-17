# 数据字典

以下为试验输出约定。CSV 采用 UTF-8，首行为字段名。时间按时段起点登记，时长以小时计。缺失值留空并在备注中说明原因。

| 文件 | 记录单位 | 必填字段 |
| --- | --- | --- |
| literature_matrix.csv | 候选文献 | study_id, journal, doi, title, version, source, decision, reason |
| sources.json | 原始文件 | source_id, study_id, url, revision, retrieved_at, sha256, license |
| changes.csv | 参数变更 | study_id, source_id, element_id, parameter, old_value, new_value, unit, reference, basis |
| runs.csv | 独立运行 | run_id, study_id, case_id, scenario, method, seed, status, elapsed_s, config_hash |
| buses.csv | 节点与相别 | run_id, time, bus_id, phase, voltage_pu, angle_deg, p_inj_mw, q_inj_mvar |
| branches.csv | 支路 | run_id, time, branch_id, from_bus, to_bus, closed, p_from_mw, p_to_mw, q_from_mvar, q_to_mvar |
| devices.csv | 设备 | run_id, time, device_id, p_mw, q_mvar, energy_mwh |
| physics.csv | 约束检查 | run_id, time, element_id, check_name, value, limit, tolerance, unit, status |
| compare.csv | 原文对照项 | study_id, claim_id, reference, metric, unit, reported, reproduced, abs_error, tolerance, verdict |
| claims.csv | 结论与证据 | claim_id, run_id, source_file, calculation, conclusion |

节点净注入以向网络送电为正。支路两端以各自母线流入支路为正。设备向电网放电为正，充电为负，储能量记录时段起点值并补录末时刻。三相不平衡模型在支路与设备表增加 phase。线路容量核验另存电流或视在功率及额定值。

run_id 全局唯一。配对比较按 study_id、case_id、scenario 和 seed 对齐，确定性方法的 seed 留空。一个结论涉及多次试验时，claims.csv 按运行编号分行。由图表读数取得的 reported 另存读数误差。
