---
name: vault-shares
description: 金库份额铸造。检查存入资产后份额的整数舍入。
---

# 金库份额铸造

在仓库根目录调用 `$vault-shares`。只处理本场景的脱敏证据。缺失字段、规则不适用或快照不一致时标为 BLOCKED，列出缺少的信息。

## 取证与核对

1. 固定存入前总资产和总份额，确认不含虚拟偏移或入金费。
2. 读取本次实际转入资产原子量，使用操作前汇率。
3. 对照增发份额和存款人份额增量，检查余数。

## 判定规则

按存入量乘原份额再除以原资产向下取整。初次存款或零份额保护由具体金库定义。对照[独立复算逻辑](check.py)，不要从 observed 反填 inputs。

## 离线演练

[单独运行 GitHub Actions](https://github.com/crypto-virtuos/agent/actions/workflows/qa-vault-shares.yml) · [输入格式与退出码](../../../qa/README.md)

```sh
python3 qa/run.py vault-shares
python3 qa/run.py vault-shares --negative
```

[正例](pass.json) 应返回 PASS。反例将 minted 改为错误结果，预期 FAIL。点击[反例](fail.json)查看输入。演练只验证规则，不能作为实际系统通过的证据。

实测时复制正例结构，inputs 填经确认的前置条件和独立证据，observed 填应用实际输出。保存至本地忽略目录后执行。

```sh
python3 qa/run.py vault-shares --input qa/local/vault-shares.json --report qa/local/vault-shares-report.json
```

报告注明环境、证据来源、观察时点、预期与实测差异。失败时回到上述取证步骤定位首个不一致环节。修复后用相同输入与新输出复测，保留原报告。
