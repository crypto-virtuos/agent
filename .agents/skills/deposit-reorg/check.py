"""充值链重组回滚。只读脱敏样本。"""


def expected(x):
    if x["reappeared"]:
        raise ValueError("需重新跟踪新入块事件")
    pending = x["amount"] if x["original"] == x["canonical"] else 0
    return {"pending": pending, "available_delta": 0}
