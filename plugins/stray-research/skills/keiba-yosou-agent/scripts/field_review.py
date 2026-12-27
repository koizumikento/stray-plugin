"""Independent full-field evidence and market checks. Python 3.10+, stdin only."""
import datetime as dt
import json
import math
import statistics
import sys


def require(ok, message):
    if not ok:
        raise ValueError(message)


def fields(record, required, optional=()):
    require(isinstance(record, dict) and set(required) <= record.keys()
            and record.keys() <= set(required) | set(optional), "unexpected or missing field")


def integer(value, minimum=1):
    require(type(value) is int and value >= minimum, "invalid count or rank")
    return value


def stamp(value):
    t = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    require(t.utcoffset() is not None, "timezone required")
    return t


def average(values):
    return statistics.mean(values) if values else None


def summarize(runs, distance):
    """Same surface, finished runs, newest first. Distances in metres."""
    recent = runs[:4]
    g1 = [r for r in runs if r["g1"] and abs(r["distance"] - distance) <= 300]
    long_g1 = [r for r in runs if r["g1"] and r["distance"] >= 2400]
    result = {"recent_n": len(recent)}
    for prefix, group in (("near_g1", g1), ("long_g1", long_g1)):
        hits = sum(r["finish"] <= 3 for r in group)
        result[prefix + "_n"] = len(group)
        result[prefix + "_hits"] = hits
        result[prefix + "_rate"] = hits / len(group) if group else None
    gaps, gains, closes = [], [], []
    for r in recent:
        if r.get("gap_s") is not None:
            gaps.append(r["gap_s"])
        if r.get("last_turn") is not None:
            gains.append((r["last_turn"] - r["finish"]) / (r["n"] - 1))
        if r.get("final600_rank") is not None:
            closes.append((r["n"] - r["final600_rank"]) / (r["n"] - 1))
    for name, vals in (("gap_s", gaps), ("gain", gains), ("closing", closes)):
        result[name] = average(vals)
        result[name + "_n"] = len(vals)
    return result


def form(data, numbers, cutoff):
    fields(data, ["race", "post", "cutoff", "active", "distance", "surface", "history"])
    distance = integer(data["distance"])
    require(data["surface"] and isinstance(data["history"], list), "missing surface or history")
    histories = {no: {} for no in numbers}
    for r in data["history"]:
        fields(r, ["no", "race", "date", "distance", "surface", "g1", "finish", "n"],
               ["gap_s", "last_turn", "final600_rank"])
        no = integer(r["no"])
        require(no in histories and type(r["g1"]) is bool, "runner or G1 flag")
        day = dt.date.fromisoformat(r["date"])
        require(day < cutoff.date() and r["race"] and r["race"] != data["race"],
                "target or future race")
        require(r["race"] not in histories[no], "duplicate start")
        integer(r["distance"])
        n = integer(r["n"], 2)
        for field in ("finish", "last_turn", "final600_rank"):
            if field == "finish" or r.get(field) is not None:
                require(integer(r[field]) <= n, "rank outside field")
        gap = r.get("gap_s")
        if gap is not None:
            require(type(gap) in (int, float) and math.isfinite(gap) and gap >= 0
                    and (r["finish"] != 1 or gap == 0), "gap must be seconds behind winner")
        histories[no][r["race"]] = r
    result = []
    for no in numbers:
        runs = sorted((r for r in histories[no].values() if r["surface"] == data["surface"]),
                      key=lambda r: (r["date"], r["race"]), reverse=True)
        result.append({"no": no, **summarize(runs, distance)})
    return result


def market(data, numbers, cutoff):
    fields(data, ["race", "post", "cutoff", "active", "win_at", "order_at",
                  "win", "orders", "phase", "complete"], ["model_orders"])
    require(data["phase"] == "interim" and type(data["complete"]) is bool, "interim only")
    times = [stamp(data[k]) for k in ("win_at", "order_at")]
    require(all(t <= cutoff for t in times), "market timing")
    model = {}
    for a, b, c, rank in data.get("model_orders", []):
        order = (a, b, c)
        require(len(set(order)) == 3 and order not in model and
                all(integer(no) in numbers for no in order), "invalid model order")
        require(integer(rank) <= math.perm(len(numbers), 3), "invalid model rank")
        model[order] = rank
    if "model_orders" in data:
        require(len(model) == math.perm(len(numbers), 3), "need all fresh model orders")
    wins = {}
    for no, rank in data["win"]:
        require(integer(no) in numbers and no not in wins, "duplicate or inactive runner")
        require(integer(rank) <= len(numbers), "invalid popularity")
        wins[no] = rank
    require(sorted(wins) == numbers, "missing win ranks")
    best = {no: [None] * 3 for no in numbers}
    seen = set()
    rows = []
    for a, b, c, rank in data["orders"]:
        order = (a, b, c)
        require(len(set(order)) == 3 and order not in seen and
                all(integer(no) in wins for no in order), "invalid order")
        seen.add(order)
        require(integer(rank) <= math.perm(len(numbers), 3), "invalid order popularity")
        for slot, no in enumerate(order):
            old = best[no][slot]
            best[no][slot] = rank if old is None else min(old, rank)
        rows.append({"order": order, "order_rank": rank, "win_ranks": [wins[x] for x in order],
                     "model_rank": model.get(order),
                     "rank_difference": model[order] - rank if model else None})
    require(rows and (not data["complete"] or len(rows) == math.perm(len(numbers), 3)),
            "empty or incomplete market")
    return {"runners": [{"no": no, "win_rank": wins[no], "best_observed_by_slot": best[no]}
                        for no in numbers],
            "orders": sorted(rows, key=lambda r: (r["order_rank"], r["order"])),
            "complete": data["complete"], "win_at": data["win_at"], "order_at": data["order_at"],
            "skew_seconds": abs((times[0] - times[1]).total_seconds())}


def review(mode, data):
    cutoff = stamp(data["cutoff"])
    require(type(data["race"]) is str, "race key required")
    require(data["race"] and cutoff < stamp(data["post"]), "pre-race only")
    active = data["active"]
    require(isinstance(active, list) and len(active) >= 3 and
            len(active) == len(set(active)), "invalid field")
    numbers = sorted(integer(n) for n in active)
    result = {"race": data["race"], "post": data["post"], "cutoff": data["cutoff"],
              "active": numbers}
    if mode == "form":
        result.update(distance=data["distance"], surface=data["surface"],
                      runners=form(data, numbers, cutoff))
    elif mode == "market":
        result.update(market(data, numbers, cutoff))
    else:
        raise ValueError("use form or market")
    return result


if __name__ == "__main__":
    try:
        report = review(sys.argv[1], json.load(sys.stdin))
        print(json.dumps(report, allow_nan=False))
    except (KeyError, IndexError, ValueError, TypeError, AttributeError) as exc:
        sys.exit(f"Invalid review input: {exc}")
