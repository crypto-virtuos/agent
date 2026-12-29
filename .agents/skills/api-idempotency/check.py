"""接口幂等。只读脱敏样本。"""


def expected(x):
    if len(x["keys"]) < 2 or len(set(x["keys"])) != 1:
        raise ValueError("需相同业务键的重试记录")
    return {"ids": [x["created_id"]] * len(x["keys"]), "records": 1, "events": 1}
