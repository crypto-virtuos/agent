---
name: wallet-network
description: 钱包切链。切换 EVM 网络后核对当前链与余额展示。
---

# 钱包切链

在仓库根目录调用 `$wallet-network`。只处理本场景的脱敏证据。缺失字段、规则不适用或快照不一致时标为 BLOCKED，列出缺少的信息。

## 取证与核对

1. 记录切换前后链 ID 和同一地址在两条链上的余额。
2. 按连接器事件顺序记录最终网络，等待页面停止加载。
3. 以最终网络的独立快照核对页面，另测旧请求延迟返回。

## 判定规则

最后一个网络事件决定展示链。样本中的余额为原子单位，链 ID 使用统一的十进制字符串。对照[独立复算逻辑](check.py)，不要从 observed 反填 inputs。

## 离线演练

[单独运行 GitHub Actions](https://github.com/crypto-virtuos/agent/actions/workflows/qa-wallet-network.yml) · [输入格式与退出码](../../../qa/README.md)

```sh
python3 qa/run.py wallet-network
python3 qa/run.py wallet-network --negative
```

[正例](pass.json) 应返回 PASS。反例将 balance 改为错误结果，预期 FAIL。点击[反例](fail.json)查看输入。演练只验证规则，不能作为实际系统通过的证据。

实测时复制正例结构，inputs 填经确认的前置条件和独立证据，observed 填应用实际输出。保存至本地忽略目录后执行。

```sh
python3 qa/run.py wallet-network --input qa/local/wallet-network.json --report qa/local/wallet-network-report.json
```

报告注明环境、证据来源、观察时点、预期与实测差异。失败时回到上述取证步骤定位首个不一致环节。修复后用相同输入与新输出复测，保留原报告。
