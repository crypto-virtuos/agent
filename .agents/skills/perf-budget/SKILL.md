---
name: perf-budget
description: 压测门槛。用脱敏延迟样本复算 P95 与发布门槛。
---

# 压测门槛

在仓库根目录调用 `$perf-budget`。只处理本场景的脱敏证据。缺失字段、规则不适用或快照不一致时标为 BLOCKED，列出缺少的信息。

## 取证与核对

1. 固定负载、环境及采样窗口，按相同口径导出每次请求耗时。
2. 确认是否包含失败请求，读取允许失败数和 P95 阈值。
3. 与流水线的放行结果对照，单独报告延迟与失败数越界。

## 判定规则

输入为整毫秒。P95 使用最近秩，不直接比较插值算法的结果。等于阈值时放行。对照[独立复算逻辑](check.py)，不要从 observed 反填 inputs。

## 离线演练

[单独运行 GitHub Actions](https://github.com/crypto-virtuos/agent/actions/workflows/qa-perf-budget.yml) · [输入格式与退出码](../../../qa/README.md)

```sh
python3 qa/run.py perf-budget
python3 qa/run.py perf-budget --negative
```

[正例](pass.json) 应返回 PASS。反例将 allowed 改为错误结果，预期 FAIL。点击[反例](fail.json)查看输入。演练只验证规则，不能作为实际系统通过的证据。

实测时复制正例结构，inputs 填经确认的前置条件和独立证据，observed 填应用实际输出。保存至本地忽略目录后执行。

```sh
python3 qa/run.py perf-budget --input qa/local/perf-budget.json --report qa/local/perf-budget-report.json
```

报告注明环境、证据来源、观察时点、预期与实测差异。失败时回到上述取证步骤定位首个不一致环节。修复后用相同输入与新输出复测，保留原报告。
