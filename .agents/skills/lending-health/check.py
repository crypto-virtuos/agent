"""借贷健康度。只读脱敏样本。"""


def expected(x):
    if x["debt"] <= 0 or any(b > 10000 for _, b in x["collateral"]):
        raise ValueError("需正债务与有效阈值")
    weighted = sum(value * bps for value, bps in x["collateral"])
    return {"health_bps": weighted // x["debt"], "at_risk": weighted < 10000 * x["debt"]}
