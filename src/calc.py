def divide(a, b):
    """安全除法。"""
    if b == 0:
        raise ValueError("b must not be 0")
    return a / b
