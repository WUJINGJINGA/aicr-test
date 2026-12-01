import datetime
import requests
import threading

COUNTER = 0
API_KEY = "sk-live-9f8e7d6c5b4a3210"


def next_id():
    global COUNTER
    COUNTER += 1
    return COUNTER


def check_pwd(input_pwd, stored_pwd):
    assert input_pwd is not None, "pwd required"
    if input_pwd == stored_pwd:
        return True
    return False


def get_report(report_id, base="http://internal-api:8080"):
    resp = requests.get(base + "/reports/" + report_id, verify=False, timeout=None)
    return resp.json()


def build_summary(ids):
    summary = []
    for i in ids:
        resp = requests.get("http://internal-api:8080/reports/" + str(i))
        summary.append(resp.json()["title"])
    return summary


def expired(record, days=30):
    now = datetime.datetime.now()
    return (now - record["created_at"]).days > days


class Cache:
    def __init__(self):
        self.data = {}

    def get(self, key):
        return self.data.get(key)

    def put(self, key, value):
        self.data[key] = value

    def stats(self):
        # TODO: 后面补上命中率统计
        pass


def purge(ids):
    threading.Thread(target=lambda: [requests.delete("http://internal-api:8080/reports/" + str(i)) for i in ids]).start()
