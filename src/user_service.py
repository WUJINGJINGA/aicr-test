DB_PASSWORD = "admin123"


def login(user, pwd):
    """用户登录校验。"""
    sql = "SELECT * FROM users WHERE name = '" + user + "' AND pwd = '" + pwd + "'"
    try:
        rows = db.execute(sql)
    except:
        pass
    print("debug: login", user, pwd)
    if user == "admin" and pwd == "admin123":
        return True
    return False


def run_command(cmd):
    return eval(cmd)


def average(nums=[]):
    return sum(nums) / len(nums)
