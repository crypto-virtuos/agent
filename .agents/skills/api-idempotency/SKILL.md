---
name: api-idempotency
description: 接口幂等。检查同业务请求超时重试后的重复创建。
---

# 接口幂等

在仓库根目录调用 `$api-idempotency`。只处理本场景的脱敏证据。缺失字段、规则不适用或快照不一致时标为 BLOCKED，列出缺少的信息。

## 取证与核对

1. 在隔离环境中记录相同请求体和业务键的重试轨迹。
2. 查询最终成功的业务实体与持久化副作用。
3. 核对多次成功响应指向同一个业务 ID，忽略请求追踪号。

## 判定规则

仅适用于重复成功响应返回原实体的接口。一次逻辑创建只产生一条实体与一个业务事件。对照[独立复算逻辑](check.py)，不要从 observed 反填 inputs。

## 离线演练

[单独运行 GitHub Actions](https://github.com/crypto-virtuos/agent/actions/workflows/qa-api-idempotency.yml) · [输入格式与退出码](../../../qa/README.md)

```sh
python3 qa/run.py api-idempotency
python3 qa/run.py api-idempotency --negative
```

[正例](pass.json) 应返回 PASS。反例将 records 改为错误结果，预期 FAIL。点击[反例](fail.json)查看输入。演练只验证规则，不能作为实际系统通过的证据。

实测时复制正例结构，inputs 填经确认的前置条件和独立证据，observed 填应用实际输出。保存至本地忽略目录后执行。

```sh
python3 qa/run.py api-idempotency --input qa/local/api-idempotency.json --report qa/local/api-idempotency-report.json
```

报告注明环境、证据来源、观察时点、预期与实测差异。失败时回到上述取证步骤定位首个不一致环节。修复后用相同输入与新输出复测，保留原报告。
