"""提现超时重试。只读脱敏样本。"""


def expected(x):
    if not x["settled"] or len(set(x["request_ids"])) != 1:
        raise ValueError("需要同一提现单的最终结算证据")
    return {"debit": x["net"] + x["fee"], "transfers": 1, "frozen": 0}
