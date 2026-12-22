import json, urllib.request, urllib.parse
SID = "1gyJab7BuHr3m4unY0_1rVShyckRAzaTZmVp3_jNV0DE"

def gviz(sheet):
    url = f"https://docs.google.com/spreadsheets/d/{SID}/gviz/tq?sheet={urllib.parse.quote(sheet)}&tqx=out:json"
    raw = urllib.request.urlopen(url, timeout=40).read().decode("utf-8")
    return json.loads(raw[raw.find("{"):raw.rfind("}")+1])

def cell(c):
    if not c:
        return None
    return c.get("f", c.get("v"))

def num(v):
    if v is None or v == "":
        return 0.0
    if isinstance(v, (int, float)):
        return float(v)
    return float(str(v).replace(",", ""))

print("SETTINGS")
for r in gviz("الإعدادات")["table"]["rows"]:
    print([cell(c) for c in r.get("c", [])])

sts = gviz("الكشوفات")["table"]["rows"]
ns, iq, us = [], 0.0, 0.0
print("FROM 190")
for r in sts:
    c = r.get("c", [])
    n = cell(c[0]) if c else None
    if n is None:
        continue
    ni = int(float(n))
    ns.append(ni)
    iq += num(c[2].get("v") if len(c) > 2 and c[2] else None)
    us += num(c[4].get("v") if len(c) > 4 and c[4] else None)
    if ni >= 190:
        print([cell(x) for x in c])
print("st", len(ns), min(ns), max(ns), "missing", [i for i in range(1, max(ns)+1) if i not in set(ns)])
print("iqd", int(iq), "usd", us)

pays = gviz("الدفعات")["table"]["rows"]
pi = pu = 0.0
shown = []
for r in pays:
    c = r.get("c", [])
    if not c or cell(c[0]) is None:
        continue
    pi += num(c[2].get("v") if len(c) > 2 and c[2] else None)
    pu += num(c[3].get("v") if len(c) > 3 and c[3] else None)
    shown.append([cell(x) for x in c])
print("LAST PAYMENTS")
for row in shown[-5:]:
    print(row)
print("pay count", len(shown), "iqd", int(pi), "usd", pu)
print("fee", iq * 0.1, "net", pi - (iq + iq * 0.1))
print("fee usd", us * 0.1, "net usd", pu - (us + us * 0.1))
