"""行情断流恢复。只读脱敏样本。"""


def expected(x):
    if x["first"] <= x["last"] + 1 or x["snapshot"] < x["last"]:
        raise ValueError("缺少跳号或有效恢复快照")
    last = x["snapshot"]
    for seq in x["buffer"]:
        if seq > last + 1:
            return {"last_applied": last, "synced": False}
        last = max(seq, last)
    return {"last_applied": last, "synced": last >= x["first"]}
