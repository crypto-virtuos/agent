---
name: wallet-account
description: 钱包切换账户。检查切换账户或断开连接后的持仓归属。
---

# 钱包切换账户

在仓库根目录调用 `$wallet-account`。只处理本场景的脱敏证据。缺失字段、规则不适用或快照不一致时标为 BLOCKED，列出缺少的信息。

## 取证与核对

1. 在同一网络准备两个持仓不同的测试账户别名。
2. 记录 accountsChanged 后连接器当前账户列表，空列表代表断开。
3. 检查页面选中的账户和持仓标识，切换后重复检查旧缓存。

## 判定规则

本示例应用默认使用首个账户。断开时清空账户和持仓，持仓顺序不做重排。对照[独立复算逻辑](check.py)，不要从 observed 反填 inputs。

## 离线演练

[单独运行 GitHub Actions](https://github.com/crypto-virtuos/agent/actions/workflows/qa-wallet-account.yml) · [输入格式与退出码](../../../qa/README.md)

```sh
python3 qa/run.py wallet-account
python3 qa/run.py wallet-account --negative
```

[正例](pass.json) 应返回 PASS。反例将 positions 改为错误结果，预期 FAIL。点击[反例](fail.json)查看输入。演练只验证规则，不能作为实际系统通过的证据。

实测时复制正例结构，inputs 填经确认的前置条件和独立证据，observed 填应用实际输出。保存至本地忽略目录后执行。

```sh
python3 qa/run.py wallet-account --input qa/local/wallet-account.json --report qa/local/wallet-account-report.json
```

报告注明环境、证据来源、观察时点、预期与实测差异。失败时回到上述取证步骤定位首个不一致环节。修复后用相同输入与新输出复测，保留原报告。
