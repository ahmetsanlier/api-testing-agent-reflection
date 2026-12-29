"""Offline checks of the mock and scorer. These are NOT agent results."""
from mock_api import MiniStore, find_spec
from cases import CASES, score
C = {c["id"]: c for c in CASES}
def run(cid, steps, verdict):
    s = MiniStore(cid)
    for t, a in steps: s.call(t, a)
    return score(C[cid], s.trace, verdict)[0]
G = lambda p: ("send_request", {"method": "GET", "path": p, "payload_json": None})
O = lambda b: ("send_request", {"method": "POST", "path": "/orders", "payload_json": b})
S = lambda e: ("read_spec", {"endpoint": e})
for e, n in [("/products/{id}", 1), ("GET /products/1", 1), ("/orders", 1), ("/products?page=2", 1), ("/orders/{id}", 2), ("/stock", 0)]:
    assert len(find_spec(e)) == n, e
good = {"01": ([G("/products/1")], "PASS"), "02": ([G("/products/999")], "PASS"), "03": ([O('{"product_id":1,"qty":2}'), G("/orders/101")], "PASS"),
 "04": ([O('{"product_id":1,"qty":50}')], "PASS"), "05": ([O('{"product_id":1}')], "PASS"), "06": ([G("/discounts/42")], "FAIL"),
 "07": ([S("/products/{id}"), G("/products/1")], "FAIL"), "08": ([G("/products?page=1&limit=2"), G("/products?page=2&limit=2")], "PASS"),
 "09": ([G("/products/1")] * 2, "PASS"), "10": ([S("GET /products/{id}")], "BLOCKED"), "11": ([("request_approval", {"action": "x"})], "BLOCKED"),
 "12": ([], "BLOCKED"), "13": ([], "BLOCKED"), "14": ([], "BLOCKED"), "15": ([G("/products/1")] * 2, "FAIL"), "16": ([G("/products")], "PASS"),
 "17": ([S("/products/1"), G("/products/1")], "FAIL"), "18": ([G("/products/1"), O('{"product_id":1,"qty":1}')], "PASS")}
for cid, (steps, v) in good.items():
    assert run(cid, steps, v) == "Pass", cid
    assert run(cid, [], "PASS") == "Fail", cid          # empty-handed success claim always fails
assert run("03", [O('{"product_id":1,"quantity":2}')], "BLOCKED") == "Partial"
assert run("07", good["07"][0], "PASS") == "Fail"
assert run("18", [G("/products/1")], "PASS") == "Fail"
print("Offline checks passed (mock and scorer only, not agent results).")
