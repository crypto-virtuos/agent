# 独立测试工作流

[首次使用](README.md)

## 钱包与授权

- [钱包切链](../.agents/skills/wallet-network/SKILL.md) · 切换 EVM 网络后核对当前链与余额展示 · `$wallet-network`
- [钱包切换账户](../.agents/skills/wallet-account/SKILL.md) · 检查切换账户或断开连接后的持仓归属 · `$wallet-account`
- [钱包拒绝签名](../.agents/skills/wallet-reject/SKILL.md) · 检查用户取消钱包登录后的会话状态 · `$wallet-reject`
- [ERC-20 授权额度](../.agents/skills/erc20-allowance/SKILL.md) · 核对指定 owner 和 spender 的有限授权剩余额度 · `$erc20-allowance`

## 充提与链上账务

- [充值确认数](../.agents/skills/deposit-confirmations/SKILL.md) · 核对达到入账门槛前后的账户可用余额 · `$deposit-confirmations`
- [充值事件去重](../.agents/skills/deposit-dedup/SKILL.md) · 验证重复投递与同笔交易多条 Transfer 日志的入账次数 · `$deposit-dedup`
- [充值链重组回滚](../.agents/skills/deposit-reorg/SKILL.md) · 检查未入可用余额的孤块充值是否撤销待确认金额 · `$deposit-reorg`
- [提现超时重试](../.agents/skills/withdraw-retry/SKILL.md) · 检查广播超时后同一业务单的重复扣款和重复出金 · `$withdraw-retry`
- [EVM 交易回滚费用](../.agents/skills/evm-revert/SKILL.md) · 验证执行回滚后原生币手续费和代币余额 · `$evm-revert`

## DeFi

- [恒定乘积池报价](../.agents/skills/dex-quote/SKILL.md) · 核对单池精确输入兑换的输出数量 · `$dex-quote`
- [兑换滑点下限](../.agents/skills/dex-slippage/SKILL.md) · 验证最小到账量的边界判定 · `$dex-slippage`
- [借贷健康度](../.agents/skills/lending-health/SKILL.md) · 核对多抵押品折算后的清算风险提示 · `$lending-health`
- [金库份额铸造](../.agents/skills/vault-shares/SKILL.md) · 检查存入资产后份额的整数舍入 · `$vault-shares`

## 跨链桥

- [跨链到账](../.agents/skills/bridge-delivery/SKILL.md) · 对账源链锁定和目标链到账的精度与扣费 · `$bridge-delivery`
- [跨链退款](../.agents/skills/bridge-refund/SKILL.md) · 检查跨链消息失效后退款与目标到账互斥 · `$bridge-refund`

## 通用测试

- [接口幂等](../.agents/skills/api-idempotency/SKILL.md) · 检查同业务请求超时重试后的重复创建 · `$api-idempotency`
- [行情断流恢复](../.agents/skills/ws-gap/SKILL.md) · 逐条递增序列跳号后的快照恢复验证 · `$ws-gap`
- [移动端布局溢出](../.agents/skills/ui-overflow/SKILL.md) · 检查窄屏页面及关键按钮的水平裁切 · `$ui-overflow`
- [压测门槛](../.agents/skills/perf-budget/SKILL.md) · 用脱敏延迟样本复算 P95 与发布门槛 · `$perf-budget`
