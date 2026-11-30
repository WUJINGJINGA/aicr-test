def login(user, pwd):
    """校验用户名和密码（示例：非空校验）。"""
    if not user:
        raise ValueError("user must not be empty")
    if not pwd:
        raise ValueError("password must not be empty")
    return True
