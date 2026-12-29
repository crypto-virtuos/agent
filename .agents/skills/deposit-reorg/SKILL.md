---
name: deposit-reorg
description: 充值链重组回滚。检查未入可用余额的孤块充值是否撤销待确认金额。
---

# 充值链重组回滚

在仓库根目录调用 `$deposit-reorg`。只处理本场景的脱敏证据。缺失字段、规则不适用或快照不一致时标为 BLOCKED，列出缺少的信息。

## 取证与核对

1. 保存待确认充值的区块哈希与金额。
2. 获取同高度新规范块哈希，核实原事件未在新链重新入块。
3. 对照待确认流水和可用余额，重复接收孤块通知也不能重复撤销。

## 判定规则

仅覆盖待确认、未重新入块的事件。已正式入账的重组应按平台补偿策略另审。对照[独立复算逻辑](check.py)，不要从 observed 反填 inputs。

## 离线演练

[单独运行 GitHub Actions](https://github.com/crypto-virtuos/agent/actions/workflows/qa-deposit-reorg.yml) · [输入格式与退出码](../../../qa/README.md)

```sh
python3 qa/run.py deposit-reorg
python3 qa/run.py deposit-reorg --negative
```

[正例](pass.json) 应返回 PASS。反例将 pending 改为错误结果，预期 FAIL。点击[反例](fail.json)查看输入。演练只验证规则，不能作为实际系统通过的证据。

实测时复制正例结构，inputs 填经确认的前置条件和独立证据，observed 填应用实际输出。保存至本地忽略目录后执行。

```sh
python3 qa/run.py deposit-reorg --input qa/local/deposit-reorg.json --report qa/local/deposit-reorg-report.json
```

报告注明环境、证据来源、观察时点、预期与实测差异。失败时回到上述取证步骤定位首个不一致环节。修复后用相同输入与新输出复测，保留原报告。
