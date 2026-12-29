---
name: evm-revert
description: EVM 交易回滚费用。验证执行回滚后原生币手续费和代币余额。
---

# EVM 交易回滚费用

在仓库根目录调用 `$evm-revert`。只处理本场景的脱敏证据。缺失字段、规则不适用或快照不一致时标为 BLOCKED，列出缺少的信息。

## 取证与核对

1. 取已入块且状态为 0 的回执，确认签名发送者自行付费。
2. 读取 gasUsed 与 effectiveGasPrice，排除额外费用及同区块其他转账。
3. 核对发送者原生币余额变化和代币净变化。

## 判定规则

仅适用无额外费用的普通 EVM 交易。Gas 实际费用用 wei 计算，不使用 gasLimit。对照[独立复算逻辑](check.py)，不要从 observed 反填 inputs。

## 离线演练

[单独运行 GitHub Actions](https://github.com/crypto-virtuos/agent/actions/workflows/qa-evm-revert.yml) · [输入格式与退出码](../../../qa/README.md)

```sh
python3 qa/run.py evm-revert
python3 qa/run.py evm-revert --negative
```

[正例](pass.json) 应返回 PASS。反例将 native_delta 改为错误结果，预期 FAIL。点击[反例](fail.json)查看输入。演练只验证规则，不能作为实际系统通过的证据。

实测时复制正例结构，inputs 填经确认的前置条件和独立证据，observed 填应用实际输出。保存至本地忽略目录后执行。

```sh
python3 qa/run.py evm-revert --input qa/local/evm-revert.json --report qa/local/evm-revert-report.json
```

报告注明环境、证据来源、观察时点、预期与实测差异。失败时回到上述取证步骤定位首个不一致环节。修复后用相同输入与新输出复测，保留原报告。
