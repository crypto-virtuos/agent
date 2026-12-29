---
name: lending-health
description: 借贷健康度。核对多抵押品折算后的清算风险提示。
---

# 借贷健康度

在仓库根目录调用 `$lending-health`。只处理本场景的脱敏证据。缺失字段、规则不适用或快照不一致时标为 BLOCKED，列出缺少的信息。

## 取证与核对

1. 固定估值时间和报价币种，取可计入的抵押价值与清算阈值。
2. 取同时间点含利息的总债务，排除隔离和特殊模式。
3. 构造阈值两侧及等于一的样本，核对未舍入的风险标记。

## 判定规则

本例按抵押价值乘各自阈值求和再除以债务，严格小于一触发风险提示。仅验证展示规则，不执行清算。对照[独立复算逻辑](check.py)，不要从 observed 反填 inputs。

## 离线演练

[单独运行 GitHub Actions](https://github.com/crypto-virtuos/agent/actions/workflows/qa-lending-health.yml) · [输入格式与退出码](../../../qa/README.md)

```sh
python3 qa/run.py lending-health
python3 qa/run.py lending-health --negative
```

[正例](pass.json) 应返回 PASS。反例将 at_risk 改为错误结果，预期 FAIL。点击[反例](fail.json)查看输入。演练只验证规则，不能作为实际系统通过的证据。

实测时复制正例结构，inputs 填经确认的前置条件和独立证据，observed 填应用实际输出。保存至本地忽略目录后执行。

```sh
python3 qa/run.py lending-health --input qa/local/lending-health.json --report qa/local/lending-health-report.json
```

报告注明环境、证据来源、观察时点、预期与实测差异。失败时回到上述取证步骤定位首个不一致环节。修复后用相同输入与新输出复测，保留原报告。
