"""钱包切换账户。只读脱敏样本。"""


def expected(x):
    account = x["accounts"][0] if x["accounts"] else None
    return {"account": account, "positions": x["positions"][account] if account else []}
