"""兑换滑点下限。只读脱敏样本。"""


def expected(x):
    if not 0 <= x["bps"] <= 10000:
        raise ValueError("滑点基点超出范围")
    floor = x["quote"] * (10000 - x["bps"]) // 10000
    return {"min_out": floor, "within_limit": x["output"] >= floor}
