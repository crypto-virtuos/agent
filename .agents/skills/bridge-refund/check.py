"""跨链退款。只读脱敏样本。"""


def expected(x):
    if x["final_state"] != "refunded" or x["nonrefundable"] > x["locked"]:
        raise ValueError("退款未终结或费率不适用")
    return {"refunds": 1, "returned": x["locked"] - x["nonrefundable"], "deliveries": 0}
