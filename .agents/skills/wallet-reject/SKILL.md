---
name: wallet-reject
description: 钱包拒绝签名。检查用户取消钱包登录后的会话状态。
---

# 钱包拒绝签名

在仓库根目录调用 `$wallet-reject`。只处理本场景的脱敏证据。缺失字段、规则不适用或快照不一致时标为 BLOCKED，列出缺少的信息。

## 取证与核对

1. 从未登录状态发起登录，使用模拟连接器返回拒绝事件。
2. 核对弹窗关闭后是否仍显示等待，检查服务端会话数。
3. 确认拒绝后用户可主动重试，不收集签名内容。

## 判定规则

本流程仅接受用户拒绝事件 4001。新会话数应为零，等待状态解除。对照[独立复算逻辑](check.py)，不要从 observed 反填 inputs。

## 离线演练

[单独运行 GitHub Actions](https://github.com/crypto-virtuos/agent/actions/workflows/qa-wallet-reject.yml) · [输入格式与退出码](../../../qa/README.md)

```sh
python3 qa/run.py wallet-reject
python3 qa/run.py wallet-reject --negative
```

[正例](pass.json) 应返回 PASS。反例将 new_sessions 改为错误结果，预期 FAIL。点击[反例](fail.json)查看输入。演练只验证规则，不能作为实际系统通过的证据。

实测时复制正例结构，inputs 填经确认的前置条件和独立证据，observed 填应用实际输出。保存至本地忽略目录后执行。

```sh
python3 qa/run.py wallet-reject --input qa/local/wallet-reject.json --report qa/local/wallet-reject-report.json
```

报告注明环境、证据来源、观察时点、预期与实测差异。失败时回到上述取证步骤定位首个不一致环节。修复后用相同输入与新输出复测，保留原报告。
