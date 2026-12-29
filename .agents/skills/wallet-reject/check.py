"""钱包拒绝签名。只读脱敏样本。"""


def expected(x):
    if x["provider_error"] != 4001:
        raise ValueError("需要用户主动拒绝的记录")
    return {"new_sessions": 0, "busy": False, "retry": True}
