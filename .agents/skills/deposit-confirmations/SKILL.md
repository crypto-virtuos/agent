---
name: deposit-confirmations
description: 充值确认数。核对达到入账门槛前后的账户可用余额。
---

# 充值确认数

在仓库根目录调用 `$deposit-confirmations`。只处理本场景的脱敏证据。缺失字段、规则不适用或快照不一致时标为 BLOCKED，列出缺少的信息。

## 取证与核对

1. 锁定成功回执、规范链区块高度、同一时点链头和入账策略。
2. 按门槛前一块、恰好达标和多一块分别取快照。
3. 排除人工审核、最低充值额和手续费后核对可用余额增量。

## 判定规则

包含交易所在块。确认数为链头减入块高度加一，门槛来自业务配置，未达标不增加可用余额。对照[独立复算逻辑](check.py)，不要从 observed 反填 inputs。

## 离线演练

[单独运行 GitHub Actions](https://github.com/crypto-virtuos/agent/actions/workflows/qa-deposit-confirmations.yml) · [输入格式与退出码](../../../qa/README.md)

```sh
python3 qa/run.py deposit-confirmations
python3 qa/run.py deposit-confirmations --negative
```

[正例](pass.json) 应返回 PASS。反例将 available_delta 改为错误结果，预期 FAIL。点击[反例](fail.json)查看输入。演练只验证规则，不能作为实际系统通过的证据。

实测时复制正例结构，inputs 填经确认的前置条件和独立证据，observed 填应用实际输出。保存至本地忽略目录后执行。

```sh
python3 qa/run.py deposit-confirmations --input qa/local/deposit-confirmations.json --report qa/local/deposit-confirmations-report.json
```

报告注明环境、证据来源、观察时点、预期与实测差异。失败时回到上述取证步骤定位首个不一致环节。修复后用相同输入与新输出复测，保留原报告。
