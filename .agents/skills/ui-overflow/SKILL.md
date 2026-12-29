---
name: ui-overflow
description: 移动端布局溢出。检查窄屏页面及关键按钮的水平裁切。
---

# 移动端布局溢出

在仓库根目录调用 `$ui-overflow`。只处理本场景的脱敏证据。缺失字段、规则不适用或快照不一致时标为 BLOCKED，列出缺少的信息。

## 取证与核对

1. 固定视口宽度、字体和语言，等待布局稳定。
2. 用浏览器记录根节点 scrollWidth 与按钮边界，坐标均用 CSS 像素。
3. 与巡检报告的横向溢出和按钮可见性标记对照，保留异常截图。

## 判定规则

只检查左右边界。不适用于有意横向滚动的控件，不能推出按钮未被遮挡。对照[独立复算逻辑](check.py)，不要从 observed 反填 inputs。

## 离线演练

[单独运行 GitHub Actions](https://github.com/crypto-virtuos/agent/actions/workflows/qa-ui-overflow.yml) · [输入格式与退出码](../../../qa/README.md)

```sh
python3 qa/run.py ui-overflow
python3 qa/run.py ui-overflow --negative
```

[正例](pass.json) 应返回 PASS。反例将 overflow 改为错误结果，预期 FAIL。点击[反例](fail.json)查看输入。演练只验证规则，不能作为实际系统通过的证据。

实测时复制正例结构，inputs 填经确认的前置条件和独立证据，observed 填应用实际输出。保存至本地忽略目录后执行。

```sh
python3 qa/run.py ui-overflow --input qa/local/ui-overflow.json --report qa/local/ui-overflow-report.json
```

报告注明环境、证据来源、观察时点、预期与实测差异。失败时回到上述取证步骤定位首个不一致环节。修复后用相同输入与新输出复测，保留原报告。
