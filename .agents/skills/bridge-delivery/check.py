"""跨链到账。只读脱敏样本。"""


def expected(x):
    if not 0 <= x["dst_decimals"] <= x["src_decimals"] <= 36 or x["fee"] > x["locked"]:
        raise ValueError("检查代币映射和扣费")
    scale = 10 ** (x["src_decimals"] - x["dst_decimals"])
    return {"received": (x["locked"] - x["fee"]) // scale, "recipient": x["recipient"]}
