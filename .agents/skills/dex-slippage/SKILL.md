---
name: dex-slippage
description: 兑换滑点下限。验证最小到账量的边界判定。
---

# 兑换滑点下限

在仓库根目录调用 `$dex-slippage`。只处理本场景的脱敏证据。缺失字段、规则不适用或快照不一致时标为 BLOCKED，列出缺少的信息。

## 取证与核对

1. 取提交前冻结的报价与用户滑点基点。
2. 按产品约定复算最小输出，构造少一单位和恰好达标的模拟成交。
3. 对照路由参数与模拟器滑点检查结果，排除其他失败原因。

## 判定规则

本例下限采用报价乘以一减滑点再向下取整。达到下限允许通过这一项检查。对照[独立复算逻辑](check.py)，不要从 observed 反填 inputs。

## 离线演练

[单独运行 GitHub Actions](https://github.com/crypto-virtuos/agent/actions/workflows/qa-dex-slippage.yml) · [输入格式与退出码](../../../qa/README.md)

```sh
python3 qa/run.py dex-slippage
python3 qa/run.py dex-slippage --negative
```

[正例](pass.json) 应返回 PASS。反例将 within_limit 改为错误结果，预期 FAIL。点击[反例](fail.json)查看输入。演练只验证规则，不能作为实际系统通过的证据。

实测时复制正例结构，inputs 填经确认的前置条件和独立证据，observed 填应用实际输出。保存至本地忽略目录后执行。

```sh
python3 qa/run.py dex-slippage --input qa/local/dex-slippage.json --report qa/local/dex-slippage-report.json
```

报告注明环境、证据来源、观察时点、预期与实测差异。失败时回到上述取证步骤定位首个不一致环节。修复后用相同输入与新输出复测，保留原报告。
