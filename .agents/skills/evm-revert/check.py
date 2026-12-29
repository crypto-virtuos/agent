"""EVM 交易回滚费用。只读脱敏样本。"""


def expected(x):
    if x["status"] != 0:
        raise ValueError("需要回滚回执")
    return {"native_delta": -x["gas_used"] * x["effective_price"], "token_delta": 0}
