"""压测门槛。只读脱敏样本。"""


def expected(x):
    samples = sorted(x["ms"])
    if not samples or x["failures"] > len(samples):
        raise ValueError("检查采样窗口和失败数")
    p95 = samples[(95 * len(samples) - 1) // 100]
    return {"p95": p95, "allowed": p95 <= x["max_p95"] and x["failures"] <= x["max_failures"]}
