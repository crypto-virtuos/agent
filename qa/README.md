# 从一个场景开始测试

[查看全部独立场景](index.md) · [返回项目首页](../readme.md)

本目录提供离线证据校验。每个场景有自己的 Agent 指令、复算脚本、正反样本及 GitHub Actions 入口。只读 JSON，不连接 RPC、不操作钱包、不需要真实账号。绿色演练结果只说明检查程序识别了样例。

## 方式一 · 在 GitHub 跑一次

1. 打开 [Actions](https://github.com/crypto-virtuos/agent/actions)，左侧选择「QA · 充值确认数」。如果仓库尚未启用 Actions，需要由维护者先启用。
2. 点 Run workflow，分支选 main，保留默认 pass 或选择 fail，然后执行。需要仓库写权限。
3. 打开这次运行的日志，查看 JSON 结果。pass 应显示 PASS，fail 故意提供错误账务结果，会显示 FAIL 并让该次运行变红。每次只运行所选场景。

## 方式二 · 在本机复现

准备 Git 和 Python 3.9 以上版本。以下命令从仓库根目录执行，运行校验无需安装第三方依赖。

```sh
git clone https://github.com/crypto-virtuos/agent.git
cd agent
python3 qa/run.py deposit-confirmations
python3 qa/run.py deposit-confirmations --negative
```

示例设定第 100 块入块，第 104 块观察。含入块共 5 次确认，小于业务要求的 6 次。正例的可用余额增量为 0。反例提前增加了 300，检查会打印 available_delta 的预期和实测，退出码为 1。此处 6 是样例业务参数，不代表任何网络的统一要求。

## 换成自己的证据

先复制一个场景的正例。以下命令不会覆盖已存在的副本。

```sh
mkdir -p qa/local
cp -n .agents/skills/deposit-confirmations/pass.json qa/local/deposit-confirmations.json
```

用编辑器打开副本，在 inputs 中将 head 改为 105，在 observed 中填写同一时点实际查到的确认数和余额变化。下面是练习用的达标样例。

```json
{
  "inputs": {"block":100,"head":105,"required":6,"amount":300},
  "observed": {"confirmations":6,"available_delta":300}
}
```

```sh
python3 qa/run.py deposit-confirmations --input qa/local/deposit-confirmations.json --report qa/local/round-01.json
```

报告只写新文件，复测用 round-02.json。退出码 0 表示符合规则，1 表示实测存在差异，2 表示证据、参数或报告路径有问题。CLI 的 custom 仅表示读取了自定义文件，不能证明数据来自真实环境。

- inputs 取自独立的业务规则、区块快照或原始记录，observed 来自待测系统。按样例字段和类型填写，金额使用最小单位整数，布尔值用 true 或 false。
- 只保留脱敏别名。不要输入助记词、密钥、签名、会话或个人信息。qa/local 已忽略，不要强制提交。
- 先核对每个 Skill 的适用条件。程序不会替你确认交易终局性、真实性或样本是否完整。缺少关键依据时标记 BLOCKED，不能用正例填补。
- 当前这些工作流校验已有结果，不会生成真实交易。验证测试环境需要自行提供脱敏观测记录。

## 方式三 · 在 Agent 里调用

从仓库根目录打开支持项目 Skill 的客户端，在新会话中输入以下提示。如果客户端不支持自动发现，可直接指定对应 SKILL.md 文件。

> $deposit-confirmations 只检查 qa/local/deposit-confirmations.json。列出所用规则、确认数、余额差异与复测方法。关键证据不全时停止，不发送交易。

想改做提现重试？从[场景目录](index.md)打开对应文件，换用该场景自己的输入模板和命令。不要复用充值字段。

## 维护一个工作流

每个目录中的 SKILL.md 描述证据来源、校验范围和判定步骤。check.py 只从 inputs 复算预期值，pass.json 和 fail.json 提供可复现样例。修改业务规则后同时更新两份样例，再用上面的单项命令验证。维护者可运行 `python3 -m unittest discover -s qa -v` 检查样例是否符合约定。
