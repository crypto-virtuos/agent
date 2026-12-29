"""ERC-20 授权额度。只读脱敏样本。"""


def expected(x):
    left = x["initial"] - sum(x["spent"])
    if left < 0:
        raise ValueError("检查授权变更和区块范围")
    return {"onchain": left, "display": left}
