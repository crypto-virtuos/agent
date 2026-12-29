---
name: ws-gap
description: 行情断流恢复。逐条递增序列跳号后的快照恢复验证。
---

# 行情断流恢复

在仓库根目录调用 `$ws-gap`。只处理本场景的脱敏证据。缺失字段、规则不适用或快照不一致时标为 BLOCKED，列出缺少的信息。

## 取证与核对

1. 保留断流前最后一个序号和恢复后的首条增量。
2. 发现缺口时记录新的完整快照序号，移除已覆盖的增量。
3. 按顺序回放后续增量，若仍跳号则禁止标记行情已同步。

## 判定规则

本例适用于每条递增一的消息。区间序号协议需改用相应恢复条件。对照[独立复算逻辑](check.py)，不要从 observed 反填 inputs。

## 离线演练

[单独运行 GitHub Actions](https://github.com/crypto-virtuos/agent/actions/workflows/qa-ws-gap.yml) · [输入格式与退出码](../../../qa/README.md)

```sh
python3 qa/run.py ws-gap
python3 qa/run.py ws-gap --negative
```

[正例](pass.json) 应返回 PASS。反例将 last_applied 改为错误结果，预期 FAIL。点击[反例](fail.json)查看输入。演练只验证规则，不能作为实际系统通过的证据。

实测时复制正例结构，inputs 填经确认的前置条件和独立证据，observed 填应用实际输出。保存至本地忽略目录后执行。

```sh
python3 qa/run.py ws-gap --input qa/local/ws-gap.json --report qa/local/ws-gap-report.json
```

报告注明环境、证据来源、观察时点、预期与实测差异。失败时回到上述取证步骤定位首个不一致环节。修复后用相同输入与新输出复测，保留原报告。
