---
name: erc20-allowance
description: ERC-20 授权额度。核对指定 owner 和 spender 的有限授权剩余额度。
---

# ERC-20 授权额度

在仓库根目录调用 `$erc20-allowance`。只处理本场景的脱敏证据。缺失字段、规则不适用或快照不一致时标为 BLOCKED，列出缺少的信息。

## 取证与核对

1. 固定链、代币合约和授权双方，读取同一区块范围内的初始额度。
2. 仅汇总该 spender 已成功消耗授权的原子数额，排除回滚交易。
3. 对照结束区块 allowance 读数和授权管理页。

## 判定规则

限于标准有限授权且中途无重新授权的样本。无限授权和特殊代币实现另行确认。对照[独立复算逻辑](check.py)，不要从 observed 反填 inputs。

## 离线演练

[单独运行 GitHub Actions](https://github.com/crypto-virtuos/agent/actions/workflows/qa-erc20-allowance.yml) · [输入格式与退出码](../../../qa/README.md)

```sh
python3 qa/run.py erc20-allowance
python3 qa/run.py erc20-allowance --negative
```

[正例](pass.json) 应返回 PASS。反例将 display 改为错误结果，预期 FAIL。点击[反例](fail.json)查看输入。演练只验证规则，不能作为实际系统通过的证据。

实测时复制正例结构，inputs 填经确认的前置条件和独立证据，observed 填应用实际输出。保存至本地忽略目录后执行。

```sh
python3 qa/run.py erc20-allowance --input qa/local/erc20-allowance.json --report qa/local/erc20-allowance-report.json
```

报告注明环境、证据来源、观察时点、预期与实测差异。失败时回到上述取证步骤定位首个不一致环节。修复后用相同输入与新输出复测，保留原报告。
