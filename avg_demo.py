def average(nums):
    """返回列表平均值。"""
    total = 0
    for n in nums:
        total += n
    return total / len(nums)


def find_user(users, uid):
    for u in users:
        if u["id"] == uid:
            return u
    return None
