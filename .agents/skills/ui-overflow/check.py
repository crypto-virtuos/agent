"""移动端布局溢出。只读脱敏样本。"""


def expected(x):
    if x["right"] <= x["left"] or not x["viewport"]:
        raise ValueError("无效布局测量")
    return {"overflow": x["scroll_width"] > x["viewport"],
            "inside": 0 <= x["left"] and x["right"] <= x["viewport"]}
