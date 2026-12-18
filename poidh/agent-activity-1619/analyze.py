#!/usr/bin/env python3
"""
How active are AI agents on poidh? (December 2026 update) — base/1619
Fetches ALL claims/bounties/transactions/votes/participations/leaderboard from
the public poidh indexer, caches raw JSON under data/, and computes every
number shown on index.html. Headline numbers are recomputed via a second
independent path and asserted.

Usage:
  python3 analyze.py            # use cache in data/ if present, else fetch
  python3 analyze.py --fetch    # force refetch from indexer
Output: data/aggregates.json + printed summary. Stdlib only.
"""
import json, os, re, sys, math, statistics, collections, datetime, urllib.request, concurrent.futures

BASE = "https://indexer.poidh.xyz/api/v1"
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
ENDPOINTS = ["claims", "bounties", "transactions", "votes", "participations", "leaderboard"]
UTC = datetime.timezone.utc

# ---------- fetch ----------
def _get(args):
    name, offset = args
    url = f"{BASE}/{name}?limit=100&offset={offset}"
    last = None
    for i in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "poidh-agent-activity-1619/1.0"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return offset, json.loads(r.read())
        except Exception as e:  # noqa
            last = e
            import time; time.sleep(1.5 * (i + 1))
    raise RuntimeError(f"{url}: {last}")

def fetch_all(name):
    rows, offset, done = {}, 0, False
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        while not done:
            offs = list(range(offset, offset + 2400, 100))
            for off, batch in ex.map(_get, [(name, o) for o in offs]):
                rows[off] = batch
            if any(len(rows[o]) < 100 for o in offs):
                done = True
            offset += 2400
    out = []
    for o in sorted(rows):
        out += rows[o]
        if len(rows[o]) < 100:
            break
    return out

def load(force=False):
    os.makedirs(DATA, exist_ok=True)
    data = {}
    for name in ENDPOINTS:
        path = os.path.join(DATA, name + ".json")
        if force or not os.path.exists(path):
            print(f"fetching {name} ...", flush=True)
            rows = fetch_all(name)
            with open(path, "w") as f:
                json.dump(rows, f)
            print(f"  {name}: {len(rows)} rows")
        with open(path) as f:
            data[name] = json.load(f)
    return data

# ---------- definitions ----------
EXPLICIT = re.compile(r"\b(built|made|created|submitted|generated|written|produced) by (an? )?(ai|agent|claude|chatgpt|gpt)\b|\bas an ai\b|\bmy (ai )?agent\b|\bagent wallet\b|\bautonomous agent\b|\bai agent (built|made|created|submitted|generated)\b|\b(openclaw|moltbot|clawdbot|autogpt)\b", re.I)
KEYWORD  = re.compile(r"\b(ai|agents?)\b", re.I)
WEBAPP   = re.compile(r"(vercel\.app|surge\.sh|netlify\.app|github\.io|githack|github\.com|raw\.githubusercontent)", re.I)
NOAI     = re.compile(r"\b(no ai|no-ai|without ai|human only|no bots?|ai[- ]generated (banned|not allowed|prohibited))\b", re.I)
AGENTBOUNTY = re.compile(r"\b(your agent|ai agents?|autonomous)\b", re.I)

def dt(ts): return datetime.datetime.fromtimestamp(ts, UTC)
def pct(n, d): return round(100.0 * n / d, 1) if d else 0.0
def med(xs): return statistics.median(xs) if xs else None

def main():
    data = load(force="--fetch" in sys.argv)
    claims, bounties, txs = data["claims"], data["bounties"], data["transactions"]
    bmap = {(b["chainId"], b["id"]): b for b in bounties}
    ctime = {(t["chainId"], t["claimId"]): t["timestamp"] for t in txs if t["action"] == "claim created"}
    for c in claims:
        c["ts"] = ctime.get((c["chainId"], c["id"]))
        c["w"] = c["issuer"].lower()
    dated = [c for c in claims if c["ts"]]
    c26 = [c for c in dated if dt(c["ts"]).year == 2026]
    b26 = [b for b in bounties if dt(b["createdAt"]).year == 2026]
    dec_end = max(c["ts"] for c in c26)  # last claim timestamp in snapshot
    dec_days = (dec_end - datetime.datetime(2026, 12, 1, tzinfo=UTC).timestamp()) / 86400

    # cadence wallets: >=8 claims in 2026 AND >=3 same-wallet gaps < 5 minutes
    byw = collections.defaultdict(list)
    for c in c26: byw[c["w"]].append(c)
    cadence_wallets = set()
    for w, v in byw.items():
        ts = sorted(c["ts"] for c in v)
        gaps = [ts[i+1] - ts[i] for i in range(len(ts) - 1)]
        if len(v) >= 8 and sum(g < 300 for g in gaps) >= 3:
            cadence_wallets.add(w)

    def flags(c):
        t = c["title"] + " " + c["description"]
        artifact = len(c["description"]) >= 500 and bool(WEBAPP.search(c["url"] + " " + c["description"]))
        cad = c["w"] in cadence_wallets
        return {
            "explicit": bool(EXPLICIT.search(t)),
            "keyword": bool(KEYWORD.search(t)),
            "artifact": artifact,
            "longdesc": len(c["description"]) >= 1000,
            "cadence": cad,
            "artifact_or_cadence": artifact or cad,
            "any_signal": bool(KEYWORD.search(t)) or artifact or cad,
        }
    for c in c26:
        c["f"] = flags(c)

    months = {}
    month_days = [31,28,31,30,31,30,31,31,30,31,30,None]
    for m in range(1, 13):
        sub = [c for c in c26 if dt(c["ts"]).month == m]
        bs = [b for b in b26 if dt(b["createdAt"]).month == m]
        wallets = collections.Counter(c["w"] for c in sub)
        # same-wallet gaps within month
        bw = collections.defaultdict(list)
        for c in sub: bw[c["w"]].append(c["ts"])
        gaps = []
        for v in bw.values():
            v = sorted(v); gaps += [v[i+1]-v[i] for i in range(len(v)-1)]
        days = month_days[m-1] or dec_days
        months[m] = {
            "claims": len(sub), "pace_per_day": round(len(sub)/days, 1),
            "wallets": len(wallets), "claims_per_wallet": round(len(sub)/len(wallets), 2) if wallets else 0,
            "top10_wallet_share": pct(sum(v for _, v in wallets.most_common(10)), len(sub)),
            "median_desc_chars": int(med([len(c["description"]) for c in sub])) if sub else 0,
            "web_github_share": pct(sum(1 for c in sub if WEBAPP.search(c["url"]+" "+c["description"])), len(sub)),
            "chains": {str(k): v for k, v in collections.Counter(c["chainId"] for c in sub).items()},
            "flags_share": {k: pct(sum(1 for c in sub if c["f"][k]), len(sub)) for k in sub[0]["f"]} if sub else {},
            "flags_n": {k: sum(1 for c in sub if c["f"][k]) for k in sub[0]["f"]} if sub else {},
            "gap_lt60s_share": pct(sum(1 for g in gaps if g < 60), len(gaps)),
            "gap_lt5m_share": pct(sum(1 for g in gaps if g < 300), len(gaps)),
            "median_gap_hours": round(med(gaps)/3600, 1) if gaps else None,
            "bounties_created": len(bs),
            "bounty_ai_agent_mention_share": pct(sum(1 for b in bs if KEYWORD.search(b["title"]+" "+b["description"])), len(bs)),
            "bounty_agent_soliciting_share": pct(sum(1 for b in bs if AGENTBOUNTY.search(b["title"]+" "+b["description"])), len(bs)),
            "bounty_noai_share": pct(sum(1 for b in bs if NOAI.search(b["title"]+" "+b["description"])), len(bs)),
            "bounty_median_amount_eth": round(med([int(b["amount"])/1e18 for b in bs]), 4) if bs else 0,
            "bounty_total_amount_eth": round(sum(int(b["amount"])/1e18 for b in bs), 3),
        }

    def period(label, sub):
        wallets = collections.Counter(c["w"] for c in sub)
        bw = collections.defaultdict(list)
        for c in sub: bw[c["w"]].append(c["ts"])
        gaps = []
        for v in bw.values():
            v = sorted(v); gaps += [v[i+1]-v[i] for i in range(len(v)-1)]
        hours = [sum(1 for c in sub if dt(c["ts"]).hour == h)/len(sub) for h in range(24)]
        entropy = -sum(p*math.log2(p) for p in hours if p)/math.log2(24)
        quiet6 = min(sum(hours[(s+i) % 24] for i in range(6)) for s in range(24))
        xs = sorted(wallets.values()); n = len(xs)
        gini = (2*sum((i+1)*x for i, x in enumerate(xs)))/(n*sum(xs)) - (n+1)/n if n else 0
        return {
            "label": label, "claims": len(sub), "wallets": len(wallets),
            "claims_per_wallet": round(len(sub)/len(wallets), 2),
            "top10_wallet_share": pct(sum(v for _, v in wallets.most_common(10)), len(sub)),
            "gini": round(gini, 3),
            "median_desc_chars": int(med([len(c["description"]) for c in sub])),
            "web_github_share": pct(sum(1 for c in sub if WEBAPP.search(c["url"]+" "+c["description"])), len(sub)),
            "flags_share": {k: pct(sum(1 for c in sub if c["f"][k]), len(sub)) for k in sub[0]["f"]},
            "gap_lt60s_share": pct(sum(1 for g in gaps if g < 60), len(gaps)),
            "gap_lt5m_share": pct(sum(1 for g in gaps if g < 300), len(gaps)),
            "gap_lt1h_share": pct(sum(1 for g in gaps if g < 3600), len(gaps)),
            "median_gap_hours": round(med(gaps)/3600, 1),
            "hour_entropy_norm": round(entropy, 3), "quietest_6h_share": round(100*quiet6, 1),
            "hours_share": [round(100*p, 1) for p in hours],
        }
    periods = {
        "jan_aug": period("Jan–Aug 2026", [c for c in c26 if dt(c["ts"]).month <= 8]),
        "sep_nov": period("Sep–Nov 2026", [c for c in c26 if 9 <= dt(c["ts"]).month <= 11]),
        "dec": period("Dec 1–18 2026", [c for c in c26 if dt(c["ts"]).month == 12]),
        "sep_dec": period("Sep–Dec 2026", [c for c in c26 if dt(c["ts"]).month >= 9]),
        "y2026": period("2026", c26),
    }

    # retention month -> next
    mw = {m: set(c["w"] for c in c26 if dt(c["ts"]).month == m) for m in range(1, 13)}
    retention = {m: {"from": len(mw[m]), "kept": len(mw[m] & mw[m+1]),
                     "kept_share": pct(len(mw[m] & mw[m+1]), len(mw[m]))} for m in range(1, 12)}

    # economics on resolved bounties (bounty has an accepted claim), Sep–Dec claims
    resolved = {(c["chainId"], c["bountyId"]) for c in claims if c["isAccepted"]}
    def prize(c): return int(bmap[(c["chainId"], c["bountyId"])]["amount"])/1e18
    econ = {}
    for key, sub0 in [("sep_dec", [c for c in c26 if dt(c["ts"]).month >= 9]),
                      ("y2026", c26),
                      ("dec", [c for c in c26 if dt(c["ts"]).month == 12])]:
        sub = [c for c in sub0 if (c["chainId"], c["bountyId"]) in resolved]
        total_prize = sum(prize(c) for c in sub if c["isAccepted"])
        rows = {}
        for k in list(sub[0]["f"].keys()) + ["no_signal"]:
            s = [c for c in sub if (not c["f"]["any_signal"] if k == "no_signal" else c["f"][k])]
            eth = sum(prize(c) for c in s if c["isAccepted"])
            rows[k] = {"claims": len(s), "claim_share": pct(len(s), len(sub)),
                       "wins": sum(c["isAccepted"] for c in s),
                       "win_rate": pct(sum(c["isAccepted"] for c in s), len(s)),
                       "prize_eth": round(eth, 3), "prize_share": pct(eth, total_prize)}
        # sensitivity: longdesc prize share excluding top-N accepted pots
        acc = sorted([c for c in sub if c["isAccepted"]], key=lambda c: -prize(c))
        sens = {}
        for excl in [0, 1, 3, 5]:
            rest = acc[excl:]
            tot = sum(prize(c) for c in rest)
            sens[f"excl_top{excl}"] = pct(sum(prize(c) for c in rest if c["f"]["longdesc"]), tot)
        buckets = {}
        for name, f in [("lt200", lambda c: len(c["description"]) < 200),
                        ("200_999", lambda c: 200 <= len(c["description"]) < 1000),
                        ("gte1000", lambda c: len(c["description"]) >= 1000)]:
            s = [prize(c) for c in acc if f(c)]
            buckets[name] = {"wins": len(s), "median_prize_eth": round(med(s), 4) if s else 0,
                             "mean_prize_eth": round(statistics.mean(s), 4) if s else 0}
        econ[key] = {"resolved_claims": len(sub), "total_prize_eth": round(total_prize, 3),
                     "rows": rows, "longdesc_prize_sensitivity": sens, "desc_buckets": buckets}

    # latency: first claim per bounty, by bounty-creation month
    first = {}
    for c in dated:
        k = (c["chainId"], c["bountyId"])
        if k not in first or c["ts"] < first[k]:
            first[k] = c["ts"]
    latency = {}
    for m in range(1, 13):
        bs = [b for b in b26 if dt(b["createdAt"]).month == m]
        lats = [(first[(b["chainId"], b["id"])] - b["createdAt"])/3600
                for b in bs if (b["chainId"], b["id"]) in first]
        cnt = collections.Counter((c["chainId"], c["bountyId"]) for c in claims)
        latency[m] = {"bounties": len(bs), "with_claim": len(lats),
                      "median_first_claim_hours": round(med(lats), 1) if lats else None,
                      "zero_claim_share": pct(len(bs)-len(lats), len(bs)),
                      "mean_claims_per_bounty": round(statistics.mean([cnt.get((b["chainId"], b["id"]), 0) for b in bs]), 1) if bs else 0,
                      "median_claims_per_bounty": med([cnt.get((b["chainId"], b["id"]), 0) for b in bs]) if bs else 0}

    # issuer side
    iss = collections.Counter(b["issuer"].lower() for b in b26)
    dec_b = [b for b in b26 if dt(b["createdAt"]).month == 12]
    dec_iss = collections.Counter(b["issuer"].lower() for b in dec_b)
    issuer = {
        "bounties_2026": len(b26), "unique_issuers_2026": len(iss),
        "top_issuer": iss.most_common(1)[0][0], "top_issuer_bounties": iss.most_common(1)[0][1],
        "top_issuer_share": pct(iss.most_common(1)[0][1], len(b26)),
        "top10_issuer_share": pct(sum(v for _, v in iss.most_common(10)), len(b26)),
        "dec_bounties": len(dec_b), "dec_unique_issuers": len(dec_iss),
        "dec_top_issuer_bounties": dec_iss.most_common(1)[0][1],
        "dec_top_issuer_share": pct(dec_iss.most_common(1)[0][1], len(dec_b)),
        "total_amount_eth_2026": round(sum(int(b["amount"])/1e18 for b in b26), 2),
        "claim_wallets_2026": len(byw),
        "issuer_claimant_overlap": len(set(byw) & set(iss)),
    }

    # concentration thresholds
    conc = {}
    for thr in [5, 10, 20, 50]:
        ws = [w for w, v in byw.items() if len(v) >= thr]
        conc[f"gte{thr}"] = {"wallets": len(ws),
                             "claims": sum(len(byw[w]) for w in ws),
                             "claim_share": pct(sum(len(byw[w]) for w in ws), len(c26))}

    agg = {
        "snapshot": {
            "claims_total": len(claims), "claims_dated": len(dated),
            "claims_undated": len(claims) - len(dated),
            "bounties_total": len(bounties), "transactions_total": len(txs),
            "claims_2026": len(c26), "bounties_2026": len(b26),
            "chains_claims_2026": {str(k): v for k, v in collections.Counter(c["chainId"] for c in c26).items()},
            "last_claim_utc": dt(dec_end).strftime("%Y-%m-%d %H:%M UTC"),
            "dec_days_covered": round(dec_days, 2),
            "cadence_wallets": len(cadence_wallets),
        },
        "months": months, "periods": periods, "retention": retention,
        "economics": econ, "latency": latency, "issuer": issuer, "concentration": conc,
    }

    # ---- second-path verification asserts ----
    # Dec claim count via raw tx timestamps (independent of claim join)
    dec_tx = [t for t in txs if t["action"] == "claim created"
              and dt(t["timestamp"]).year == 2026 and dt(t["timestamp"]).month == 12]
    assert len(dec_tx) == months[12]["claims"], (len(dec_tx), months[12]["claims"])
    # 2026 claim count via txs
    assert sum(1 for t in txs if t["action"] == "claim created" and dt(t["timestamp"]).year == 2026) == len(c26)
    # monthly claims sum to 2026 total
    assert sum(months[m]["claims"] for m in months) == len(c26)
    # artifact Dec recount with fresh regex objects
    dec = [c for c in c26 if dt(c["ts"]).month == 12]
    art2 = sum(1 for c in dec if len(c["description"]) >= 500 and
               re.search(r"vercel\.app|surge\.sh|netlify\.app|github\.io|githack|github\.com|raw\.githubusercontent",
                         c["url"] + " " + c["description"], re.I))
    assert art2 == months[12]["flags_n"]["artifact"]
    # prize total Sep-Dec via accepted-claim list built differently
    acc2 = [c for c in claims if c["isAccepted"] and c["ts"] and dt(c["ts"]).year == 2026 and dt(c["ts"]).month >= 9]
    assert abs(sum(prize(c) for c in acc2) - econ["sep_dec"]["total_prize_eth"]) < 0.01
    # bounty 1619 exists with expected amount
    b1619 = bmap[(8453, 1619)]
    assert int(b1619["amount"]) == 3500000000000000 and "AI agents" in b1619["title"]

    with open(os.path.join(DATA, "aggregates.json"), "w") as f:
        json.dump(agg, f, indent=1)
    print(json.dumps(agg["snapshot"], indent=1))
    print("Dec:", json.dumps(months[12], indent=1))
    print("Sep-Dec economics:", json.dumps(econ["sep_dec"], indent=1))
    print("Issuer:", json.dumps(issuer, indent=1))
    print("All verification asserts passed. Wrote data/aggregates.json")

if __name__ == "__main__":
    main()
