"""充值确认数。只读脱敏样本。"""


def expected(x):
    if x["required"] < 1 or x["head"] < x["block"]:
        raise ValueError("无效确认门槛或高度")
    n = x["head"] - x["block"] + 1
    return {"confirmations": n, "available_delta": x["amount"] if n >= x["required"] else 0}
