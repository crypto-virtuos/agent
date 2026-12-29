---
name: bridge-delivery
description: 跨链到账。对账源链锁定和目标链到账的精度与扣费。
---

# 跨链到账

在仓库根目录调用 `$bridge-delivery`。只处理本场景的脱敏证据。缺失字段、规则不适用或快照不一致时标为 BLOCKED，列出缺少的信息。

## 取证与核对

1. 按消息 ID 关联源链和目标链最终事件，核对映射币种和收款人。
2. 读取源链最小单位数量、同币手续费及两端精度。
3. 核对目标到账金额，保留源链舍入余数供对账。

## 判定规则

本例使用一比一映射，先扣费再降低精度。仅对已终结的单次到账进行复算。对照[独立复算逻辑](check.py)，不要从 observed 反填 inputs。

## 离线演练

[单独运行 GitHub Actions](https://github.com/crypto-virtuos/agent/actions/workflows/qa-bridge-delivery.yml) · [输入格式与退出码](../../../qa/README.md)

```sh
python3 qa/run.py bridge-delivery
python3 qa/run.py bridge-delivery --negative
```

[正例](pass.json) 应返回 PASS。反例将 received 改为错误结果，预期 FAIL。点击[反例](fail.json)查看输入。演练只验证规则，不能作为实际系统通过的证据。

实测时复制正例结构，inputs 填经确认的前置条件和独立证据，observed 填应用实际输出。保存至本地忽略目录后执行。

```sh
python3 qa/run.py bridge-delivery --input qa/local/bridge-delivery.json --report qa/local/bridge-delivery-report.json
```

报告注明环境、证据来源、观察时点、预期与实测差异。失败时回到上述取证步骤定位首个不一致环节。修复后用相同输入与新输出复测，保留原报告。
