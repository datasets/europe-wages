#!/usr/bin/env python3
"""Hourly wages in European countries by quarter, before and after inflation, from Eurostat (tables lc_lci_r2_q and
prc_hicp_minr).

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
Python standard library only.
"""
import csv, datetime, gzip, io, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
API = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/"
# wages: wages and salaries per hour worked, industry, construction and services (B-S), adjusted for season and working days,
# 2020 = 100; prices: harmonised index of consumer prices, all items, 2015 = 100
TABLES = {"wages": ("lc_lci_r2_q/Q.SCA.I20.B-S.D11.?format=TSV", "lc_lci_r2_q-wages.tsv.gz", "freq,s_adj,unit,nace_r2,lcstruct,geo", "Q,SCA,I20,B-S,D11"),
          "prices": ("prc_hicp_minr/M.I15.TOTAL.?format=TSV", "prc_hicp_minr-total.tsv.gz", "freq,unit,coicop18,geo", "M,I15,TOTAL")}
NOTE = {"b": "break", "d": "definition differs", "e": "estimate", "p": "provisional"}
GAPS = {"MT": [("2008-Q1", "2010-Q4"), ("2016-Q1", "2019-Q1")]}   # Malta has no figures between these quarters
# Eurostat code: (our code, name)
GEO = {"EU27_2020": ("EU27", "European Union"), "EA21": ("EA21", "Euro area"), "AT": ("AT", "Austria"), "BE": ("BE", "Belgium"), "BG": ("BG", "Bulgaria"), "CY": ("CY", "Cyprus"), "CZ": ("CZ", "Czechia"), "DE": ("DE", "Germany"), "DK": ("DK", "Denmark"), "EE": ("EE", "Estonia"), "EL": ("GR", "Greece"),
       "ES": ("ES", "Spain"), "FI": ("FI", "Finland"), "FR": ("FR", "France"), "HR": ("HR", "Croatia"), "HU": ("HU", "Hungary"), "IE": ("IE", "Ireland"), "IS": ("IS", "Iceland"), "IT": ("IT", "Italy"), "LT": ("LT", "Lithuania"), "LU": ("LU", "Luxembourg"), "LV": ("LV", "Latvia"), "MT": ("MT", "Malta"), "NL": ("NL", "Netherlands"), "NO": ("NO", "Norway"), "PL": ("PL", "Poland"),
       "PT": ("PT", "Portugal"), "RO": ("RO", "Romania"), "RS": ("RS", "Serbia"), "SE": ("SE", "Sweden"), "SI": ("SI", "Slovenia"), "SK": ("SK", "Slovakia"), }
LEFT_OUT = {"EA", "EA19", "EA20", "EU"}   # older or changing make-ups of the areas
live = "--offline" not in sys.argv; V = {}; flags = {}
for t, (path, raw, head, fixed) in TABLES.items():
    f = ROOT / "archive" / raw
    if live:
        for i in range(5):
            try: b = urllib.request.urlopen(urllib.request.Request(API + path, headers={"User-Agent": "DataHub (+https://datahub.io)"}), timeout=180).read(); break
            except OSError:
                if i == 4: raise
                time.sleep(15 * (i + 1))
        b = gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b; assert b.startswith(head.encode()) and b.count(b"\n") > 30, ("not the table", t, b[:200]); f.write_bytes(gzip.compress(b, 9, mtime=0)); time.sleep(2)
    r = csv.reader(io.TextIOWrapper(gzip.open(f), "utf-8"), delimiter="\t"); h = next(r); assert h[0] == head + "\\TIME_PERIOD", h[0]
    for line in r:
        key, geo = line[0].rsplit(",", 1); assert key == fixed and (t, geo) not in V, line[0]; V[t, geo] = {}
        for p, v in zip(h[1:], line[1:]):
            v = v.split()
            if v and v[0] != ":":
                V[t, geo][p.strip()] = float(v[0])
                if t == "wages" and v[1:]: assert set("".join(v[1:])) <= set(NOTE), ("new flag", v); flags[geo, p.strip()] = "; ".join(NOTE[x] for x in sorted("".join(v[1:])))
got = {g for t, g in V if t == "wages" and V[t, g]}; assert got - LEFT_OUT == set(GEO), ("countries changed", got ^ (set(GEO) | LEFT_OUT))
num = lambda q: int(q[:4]) * 4 + int(q[-1]); rows = []
for g, (code, name) in sorted(GEO.items(), key=lambda t: (t[1][0] not in ("EU27", "EA21"), t[1][1])):
    w, p = V["wages", g], V["prices", g]; k = sorted(w)
    assert all(num(b) - num(a) == 1 or (a, b) in GAPS.get(code, []) for a, b in zip(k, k[1:])) and all(3 < v < 400 for v in w.values()) and all(0 < v < 400 for v in p.values()), ("quarter missing or not plausible", g)
    assert abs(sum(w[f"2020-Q{i}"] for i in (1, 2, 3, 4)) / 4 - 100) < 1 and (code == "IS" or abs(sum(p[f"2015-{i:02d}"] for i in range(1, 13)) / 12 - 100) < .2), ("base year changed", g)
    if live and code in ("EU27", "EA21", "DE", "FR", "IT", "ES", "PL"): assert (datetime.date.today() - datetime.date(int(k[-1][:4]), int(k[-1][-1]) * 3 - 2, 1)).days <= 300, ("source has stopped", g, k[-1])
    m = {q: [p.get(f"{q[:4]}-{int(q[-1]) * 3 - i:02d}") for i in (2, 1, 0)] for q in k}; pq = {q: sum(v) / 3 for q, v in m.items() if None not in v}
    base = sum(w[f"2019-Q{i}"] / pq[f"2019-Q{i}"] for i in (1, 2, 3, 4)) / 4; real = {q: 100 * w[q] / pq[q] / base for q in k if q in pq}
    for q in k:
        y, n = int(q[:4]), int(q[-1]); last4 = [f"{y - (n - j <= 0)}-Q{(n - j - 1) % 4 + 1}" for j in range(4)]
        rows.append({"quarter": f"{y}-{n * 3 - 2:02d}-01", "country_code": code, "country": name, "hourly_wage_index": f"{w[q]:.1f}", "consumer_price_index": f"{pq[q]:.2f}" if q in pq else "",
                     "real_wage_index": f"{real[q]:.1f}" if q in real else "", "real_wage_index_4_quarter_average": f"{sum(real[x] for x in last4) / 4:.1f}" if all(x in real for x in last4) else "", "note": flags.get((g, q), "")})
with open(ROOT / "data" / "quarterly.csv", "w", newline="") as h: w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
print(len(rows), "rows,", len(GEO), "areas, to", max(x["quarter"] for x in rows))
