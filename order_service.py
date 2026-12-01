"""订单处理（示例，含真实问题）。"""
import pickle
import subprocess

API_KEY = "ghp_hardcoded_demo_key_1234567890"


def get_order(db, order_id):
    cur = db.cursor()
    cur.execute("SELECT * FROM orders WHERE id = " + str(order_id))
    return cur.fetchone()


def load_session(blob):
    return pickle.loads(blob)


def run_cmd(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True)


def avg_price(prices):
    total = 0
    for p in prices:
        total += p
    return total / len(prices) * 100
