"""金库份额铸造。只读脱敏样本。"""


def expected(x):
    if not x["assets_before"] or not x["shares_before"]:
        raise ValueError("需非空金库")
    shares = x["deposit"] * x["shares_before"] // x["assets_before"]
    if not shares:
        raise ValueError("请核对零份额保护规则")
    return {"minted": shares, "user_delta": shares}
