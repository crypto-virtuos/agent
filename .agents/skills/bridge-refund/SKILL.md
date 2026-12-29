---
name: bridge-refund
description: 跨链退款。检查跨链消息失效后退款与目标到账互斥。
---

# 跨链退款

在仓库根目录调用 `$bridge-refund`。只处理本场景的脱敏证据。缺失字段、规则不适用或快照不一致时标为 BLOCKED，列出缺少的信息。

## 取证与核对

1. 收集源链最终锁定记录和协议确认的终态，不能仅凭页面超时认定失败。
2. 匹配已结算退款事件与目标到账事件。
3. 核对退款金额、次数及是否同时到账，仍在中继时暂停判定。

## 判定规则

仅适用协议明确失效且退款已结算的消息。本例保留不可退款费用。对照[独立复算逻辑](check.py)，不要从 observed 反填 inputs。

## 离线演练

[单独运行 GitHub Actions](https://github.com/crypto-virtuos/agent/actions/workflows/qa-bridge-refund.yml) · [输入格式与退出码](../../../qa/README.md)

```sh
python3 qa/run.py bridge-refund
python3 qa/run.py bridge-refund --negative
```

[正例](pass.json) 应返回 PASS。反例将 deliveries 改为错误结果，预期 FAIL。点击[反例](fail.json)查看输入。演练只验证规则，不能作为实际系统通过的证据。

实测时复制正例结构，inputs 填经确认的前置条件和独立证据，observed 填应用实际输出。保存至本地忽略目录后执行。

```sh
python3 qa/run.py bridge-refund --input qa/local/bridge-refund.json --report qa/local/bridge-refund-report.json
```

报告注明环境、证据来源、观察时点、预期与实测差异。失败时回到上述取证步骤定位首个不一致环节。修复后用相同输入与新输出复测，保留原报告。
