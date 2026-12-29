---
name: withdraw-retry
description: 提现超时重试。检查广播超时后同一业务单的重复扣款和重复出金。
---

# 提现超时重试

在仓库根目录调用 `$withdraw-retry`。只处理本场景的脱敏证据。缺失字段、规则不适用或快照不一致时标为 BLOCKED，列出缺少的信息。

## 取证与核对

1. 收集同一提现单的重试记录和最终回执，不手动重发。
2. 确认只有一笔成功出金，关联同一提现单的账本流水。
3. 核对总扣款、未释放冻结、出金笔数，区分手续费和本金。

## 判定规则

本例提现金额为到账净额，手续费另扣且币种一致。只判断已成功结算的业务单。对照[独立复算逻辑](check.py)，不要从 observed 反填 inputs。

## 离线演练

[单独运行 GitHub Actions](https://github.com/crypto-virtuos/agent/actions/workflows/qa-withdraw-retry.yml) · [输入格式与退出码](../../../qa/README.md)

```sh
python3 qa/run.py withdraw-retry
python3 qa/run.py withdraw-retry --negative
```

[正例](pass.json) 应返回 PASS。反例将 debit, transfers 改为错误结果，预期 FAIL。点击[反例](fail.json)查看输入。演练只验证规则，不能作为实际系统通过的证据。

实测时复制正例结构，inputs 填经确认的前置条件和独立证据，observed 填应用实际输出。保存至本地忽略目录后执行。

```sh
python3 qa/run.py withdraw-retry --input qa/local/withdraw-retry.json --report qa/local/withdraw-retry-report.json
```

报告注明环境、证据来源、观察时点、预期与实测差异。失败时回到上述取证步骤定位首个不一致环节。修复后用相同输入与新输出复测，保留原报告。
