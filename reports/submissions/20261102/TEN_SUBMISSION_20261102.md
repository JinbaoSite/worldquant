# 新增 10 个正式提交研究

目标：本轮新增 10 个确认 ACTIVE，不包含此前成功提交。

当前确认：10 / 10

最终独立查询确认：10 个不同 ID 均为 ACTIVE，且不属于此前成功批次；无待确认的正式提交请求。已停止继续提交，剩余 5 个候选未启动。

本轮 26 个回测已返回结果：10 个正式提交成功、12 个指标不达标、4 个正式检查失败。最初两个创建请求因 HTTP 429 被明确拒绝，未返回任务地址；改为两个并发后安全恢复，最终均完成回测，不重复计数。新增可配置并发及限流恢复逻辑，35 项自动化测试通过。

| Alpha | ID | Sharpe | Fitness | 状态 |
|---|---|---|---|---|
| [多源风险分散组合 R200-01](../../../data/已提交/diversified_sources_r200_01.md) | O0ApK8jd | 2.3 | 1.71 | active |
| [多源风险分散组合 R200-02](../../../data/已提交/diversified_sources_r200_02.md) | j2YZNGvW | 2.26 | 1.62 | active |
| [多源风险分散组合 R200-03](../../../data/已提交/diversified_sources_r200_03.md) | O0ApK8gd | 1.85 | 1.14 | active |
| [多源风险分散组合 R200-04](../../../data/已提交/diversified_sources_r200_04.md) | LLMpOzge | 1.85 | 1.14 | active |
| [多源风险分散组合 R201-01](../../../data/已失败/diversified_sources_r201_01.md) | wpQRX7Zv | 2.11 | 1.43 | rejected_metrics |
| [多源风险分散组合 R201-02](../../../data/已提交/diversified_sources_r201_02.md) | N1NpkEmX | 2.42 | 1.72 | active |
| [多源风险分散组合 R201-03](../../../data/已失败/diversified_sources_r201_03.md) | 88RzkmGm | 2.12 | 1.44 | submission_failed |
| [多源风险分散组合 R201-04](../../../data/已失败/diversified_sources_r201_04.md) | MPYpljnM | 1.85 | 1.11 | rejected_metrics |
| [多源风险分散组合 R201-05](../../../data/已提交/diversified_sources_r201_05.md) | 78LwqVE2 | 1.92 | 1.01 | active |
| [多源风险分散组合 R201-06](../../../data/已失败/diversified_sources_r201_06.md) | leAV6bze | 1.55 | 0.97 | rejected_metrics |
| [多源风险分散组合 R201-07](../../../data/已提交/diversified_sources_r201_07.md) | KPJbYYdj | 1.93 | 1.28 | active |
| [多源风险分散组合 R201-08](../../../data/已提交/diversified_sources_r201_08.md) | 78LwqdG5 | 1.73 | 1.03 | active |
| [多源风险分散组合 R202-01](../../../data/已失败/diversified_sources_r202_01.md) | gJe1qjNl | 1.99 | 1.3 | submission_failed |
| [多源风险分散组合 R202-02](../../../data/已失败/diversified_sources_r202_02.md) | 78LwqZ11 | 1.92 | 1.16 | rejected_metrics |
| [多源风险分散组合 R202-03](../../../data/已失败/diversified_sources_r202_03.md) | MPYplYdL | 2.09 | 1.48 | submission_failed |
| [多源风险分散组合 R202-04](../../../data/已失败/diversified_sources_r202_04.md) | RREpZeVd | 1.69 | 0.99 | rejected_metrics |
| [多源风险分散组合 R202-05](../../../data/已失败/diversified_sources_r202_05.md) | bl6L2nMp | 1.79 | 1.04 | submission_failed |
| [多源风险分散组合 R202-06](../../../data/已提交/diversified_sources_r202_06.md) | Xg9pwOml | 1.91 | 1.3 | active |
| [多源风险分散组合 R202-07](../../../data/已失败/diversified_sources_r202_07.md) | LLMpbvRv | 1.82 | 0.96 | rejected_metrics |
| [多源风险分散组合 R202-08](../../../data/已失败/diversified_sources_r202_08.md) | MPYpqMka | 1.52 | 0.82 | rejected_metrics |
| [多源风险分散组合 R202-09](../../../data/已失败/diversified_sources_r202_09.md) | 0mY790Mq | 0.97 | 0.39 | rejected_metrics |
| [多源风险分散组合 R202-10](../../../data/已失败/diversified_sources_r202_10.md) | WjOpnKvo | 0.71 | 0.32 | rejected_metrics |
| [多源风险分散组合 R202-11](../../../data/已失败/diversified_sources_r202_11.md) | 58Ew3q5o | 1.71 | 0.96 | rejected_metrics |
| [多源风险分散组合 R202-12](../../../data/已失败/diversified_sources_r202_12.md) | vR1LxLLa | 1.62 | 1.09 | rejected_metrics |
| [多源风险分散组合 R203-01](../../../data/已失败/diversified_sources_r203_01.md) | xArx9bqN | 1.3 | 0.61 | rejected_metrics |
| [多源风险分散组合 R203-02](../../../data/已提交/diversified_sources_r203_02.md) | JjepYWNm | 1.65 | 1.05 | active |
| [多源风险分散组合 R203-03](../../../data/已失败/diversified_sources_r203_03.md) | — | — | — | not_run |
| [多源风险分散组合 R203-04](../../../data/待回测/diversified_sources_r203_04.md) | — | — | — | not_run |
| [多源风险分散组合 R203-05](../../../data/已提交/diversified_sources_r203_05.md) | — | — | — | not_run |
| [多源风险分散组合 R203-06](../../../data/已失败/diversified_sources_r203_06.md) | — | — | — | not_run |
| [多源风险分散组合 R203-07](../../../data/已失败/diversified_sources_r203_07.md) | — | — | — | not_run |
