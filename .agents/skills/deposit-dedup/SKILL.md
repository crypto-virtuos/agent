---
name: deposit-dedup
description: 充值事件去重。验证重复投递与同笔交易多条 Transfer 日志的入账次数。
---

# 充值事件去重

在仓库根目录调用 `$deposit-dedup`。只处理本场景的脱敏证据。缺失字段、规则不适用或快照不一致时标为 BLOCKED，列出缺少的信息。

## 取证与核对

1. 只选同一收款账户、同一币种的已确认事件。
2. 按链 ID、交易哈希、日志索引关联回放记录，保留相同交易内不同日志。
3. 对照唯一入账流水条数及金额，若相同标识金额矛盾则暂停。

## 判定规则

单独使用交易哈希会误删第二条合法日志。金额使用最小单位。对照[独立复算逻辑](check.py)，不要从 observed 反填 inputs。

## 离线演练

[单独运行 GitHub Actions](https://github.com/crypto-virtuos/agent/actions/workflows/qa-deposit-dedup.yml) · [输入格式与退出码](../../../qa/README.md)

```sh
python3 qa/run.py deposit-dedup
python3 qa/run.py deposit-dedup --negative
```

[正例](pass.json) 应返回 PASS。反例将 entries, credited 改为错误结果，预期 FAIL。点击[反例](fail.json)查看输入。演练只验证规则，不能作为实际系统通过的证据。

实测时复制正例结构，inputs 填经确认的前置条件和独立证据，observed 填应用实际输出。保存至本地忽略目录后执行。

```sh
python3 qa/run.py deposit-dedup --input qa/local/deposit-dedup.json --report qa/local/deposit-dedup-report.json
```

报告注明环境、证据来源、观察时点、预期与实测差异。失败时回到上述取证步骤定位首个不一致环节。修复后用相同输入与新输出复测，保留原报告。
