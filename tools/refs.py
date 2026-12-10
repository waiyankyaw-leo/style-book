import re, sys, yaml
t = open(sys.argv[1], encoding="utf-8").read()
_, fm, body = t.split("---", 2)
d = yaml.safe_load(fm)
missing = {}
for m in re.finditer(r"\{([a-z]+)\.([A-Za-z0-9_-]+)\}", body):
    sec, key = m.group(1), m.group(2)
    if not (isinstance(d.get(sec), dict) and key in d[sec]):
        missing.setdefault(m.group(0), 0)
        missing[m.group(0)] += 1
print("unresolved refs in prose:", missing or "none")
