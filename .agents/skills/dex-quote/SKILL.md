---
name: dex-quote
description: 恒定乘积池报价。核对单池精确输入兑换的输出数量。
---

# 恒定乘积池报价

在仓库根目录调用 `$dex-quote`。只处理本场景的脱敏证据。缺失字段、规则不适用或快照不一致时标为 BLOCKED，列出缺少的信息。

## 取证与核对

1. 记录报价前同一区块的输入和输出储备，按交易方向排序。
2. 获取输入原子量和以基点表示的手续费率。
3. 对比报价接口返回的最小单位整数，检查是否过早舍入。

## 判定规则

仅适用恒定乘积池、无转账税。输入扣费后参与定价，最后一步整除向下取整。对照[独立复算逻辑](check.py)，不要从 observed 反填 inputs。

## 离线演练

[单独运行 GitHub Actions](https://github.com/crypto-virtuos/agent/actions/workflows/qa-dex-quote.yml) · [输入格式与退出码](../../../qa/README.md)

```sh
python3 qa/run.py dex-quote
python3 qa/run.py dex-quote --negative
```

[正例](pass.json) 应返回 PASS。反例将 quote 改为错误结果，预期 FAIL。点击[反例](fail.json)查看输入。演练只验证规则，不能作为实际系统通过的证据。

实测时复制正例结构，inputs 填经确认的前置条件和独立证据，observed 填应用实际输出。保存至本地忽略目录后执行。

```sh
python3 qa/run.py dex-quote --input qa/local/dex-quote.json --report qa/local/dex-quote-report.json
```

报告注明环境、证据来源、观察时点、预期与实测差异。失败时回到上述取证步骤定位首个不一致环节。修复后用相同输入与新输出复测，保留原报告。
