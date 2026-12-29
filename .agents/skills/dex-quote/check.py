"""恒定乘积池报价。只读脱敏样本。"""


def expected(x):
    if not 0 <= x["fee_bps"] < 10000 or min(x["reserve_in"], x["reserve_out"], x["amount"]) <= 0:
        raise ValueError("检查池储备、输入和费率")
    net = x["amount"] * (10000 - x["fee_bps"])
    return {"quote": net * x["reserve_out"] // (x["reserve_in"] * 10000 + net)}
