# 数据字典

CSV 文件采用 UTF-8，时间戳使用含时区偏移的 ISO 8601 格式。原始时间另存。能量用 kWh，平均功率用 kW，时间偏移用分钟，倍率为无量纲数。空值表示缺失，不得以零替代。

| 文件 | 记录粒度 | 核心字段 |
| --- | --- | --- |
| sources.json | 原始文件 | source_id, doi, version, url, retrieved_at, sha256, license |
| audit.csv | 原始记录 | row_id, session_id, flag, action, reason, split |
| sessions.csv | 清洗后会话 | session_id, garage_id, user_key, charger_type, shared_id, start, end, duration_min, energy_kwh, split |
| calendar.csv | 本地日期 | date, day_type, coverage, split, exclusion_reason |
| prompts.csv | 文本 | case_id, pair_id, template_id, text, split |
| labels.jsonl | 参考条件 | case_id, status, filter, change, fixed, reviewer_note |
| inference.jsonl | 推理请求 | request_id, case_id, model, revision, parameters, prompt_hash, raw_output, parsed, error |
| runs.csv | 轨迹 | run_id, method, seed, draw_id, case_id, base_id, power_kw, config_hash |
| generated.csv | 合成会话 | run_id, synthetic_id, charger_type, start0, end0, energy0_kwh, matched, start, end, demand_kwh, delivered_kwh, unmet_kwh, flag |
| load.csv | 时段 | run_id, period_start, duration_h, connected_count, avg_kw, energy_kwh |
| metrics.csv | 评价项 | run_id, case_id, metric, value, unit, reference, n_valid, n_total |

## 场景条件

| 字段 | 取值与含义 |
| --- | --- |
| status | ok、clarify、conflict、unsupported |
| filter.day_type | weekday、weekend、all，以原始插枪日期为准 |
| filter.charger_type | private、shared、all |
| filter.start_ranges | 当日分钟区间列表，午夜可作为上界 1440，多个区间取并集 |
| filter.energy_lt_kwh | 严格小于给定电量，未限制时为空 |
| change.start_shift_min、change.end_shift_min | 延后为正，提前为负 |
| change.energy_factor | 需求电量倍率，保持不变时为 1 |
| fixed | 明确要求不变的字段集合，使用 start、end、energy |

不同筛选字段之间取交集。时间范围规范化后合并相邻区间。对未命中会话，插拔时间与需求电量必须保持原值。非 ok 状态只记录原因，不填入默认调整量。

base_id 与 synthetic_id 共同定位同一基础会话。不同功率假设下保留相同的行为样本。pair_id 仅表示同义文本，样例 E01、E02 为独立异常项，pair_id 留空。
