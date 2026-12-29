"""钱包切链。只读脱敏样本。"""


def expected(x):
    chain = x["events"][-1]
    return {"chain": chain, "balance": x["balances"][chain]}
