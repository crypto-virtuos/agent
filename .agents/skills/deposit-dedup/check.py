"""充值事件去重。只读脱敏样本。"""


def expected(x):
    seen = {}
    for chain, tx, index, amount in x["events"]:
        if seen.setdefault((chain, tx, index), amount) != amount:
            raise ValueError("同一事件存在冲突金额")
    return {"entries": len(seen), "credited": sum(seen.values())}
