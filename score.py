"""採点。estimates.py（推定例）と actual.py（実際の値）を比べる。"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estimates import Q, est
from actual import A, DROP

L10 = lambda x: math.log10(x)
gm = lambda xs: math.exp(sum(map(math.log, xs)) / len(xs))
fold = lambda r: max(r, 1 / r)


def score(key):
    x, y = Q[key], A[key]
    assert len(x["f"]) == len(y["f"]), key
    act = [t[0] for t in y["f"]]
    revs = [i for i, t in enumerate(y["f"]) if t[1] == "r"]
    assert len(revs) <= 1, key
    if revs:
        i = revs[0]
        v = x["const"]
        for j, f in enumerate(x["f"]):
            if j != i:
                v *= act[j] ** f["e"]
        act[i] = (y["total"] / v) ** (1 / x["f"][i]["e"])
    e = est(x)
    form = x["const"]
    for f, q in zip(x["f"], act):
        form *= q ** f["e"]
    rows, lg2 = [], 0
    for f, q, t in zip(x["f"], act, y["f"]):
        r = f["v"] / q                       # 仮定÷実際
        push = r ** f["e"]                   # 合計を何倍に押したか
        rows.append(dict(name=f["name"], v=f["v"], act=q, r=r, push=push, hit=f["lo"] <= q <= f["hi"],
                         lo=f["lo"], hi=f["hi"], unit=f["unit"], k=f["k"], kind=t[1], src=t[2], note=t[3], e=f["e"], why=f["why"]))
        lg2 += ((L10(f["hi"]) - L10(f["lo"])) / 2) ** 2
    w = 10 ** math.sqrt(lg2)
    worst = 10 ** sum((L10(f["hi"]) - L10(f["lo"])) / 2 for f in x["f"])
    mid = x["const"]
    for f in x["f"]:
        mid *= math.sqrt(f["lo"] * f["hi"]) ** f["e"]
    ratio = e / y["total"]
    gap = form / y["total"]                  # 式のずれ：実際の値を式に入れると、合計の何倍になるか
    p = gap
    for r in rows:
        p *= r["push"]
    assert abs(p / ratio - 1) < 1e-9, key
    return dict(key=key, title=x["title"], unit=x["unit"], seen=x["seen"], est=e, total=y["total"], ratio=ratio,
                fold=fold(ratio), dig=abs(L10(ratio)), gap=gap, rows=rows, lo=mid / w, hi=mid * w, w=w,
                wlo=mid / worst, whi=mid * worst, hit=mid / w <= y["total"] <= mid * w,
                whit=mid / worst <= y["total"] <= mid * worst)


ORDER = [k for k in Q if k in A][:50]
ALL = [score(k) for k in ORDER]

if __name__ == "__main__":
    miss = [k for k in Q if k not in A and k not in DROP]
    print("載せる", len(ORDER), "落とす", len(DROP), "50 問がそろったので使わない", miss)
    for i, s in enumerate(ALL, 1):
        print(f"{i:2d} {s['key']:9s} 推定{s['est']:.3g} 実際{s['total']:.4g} {s['ratio']:.2f}倍 桁{s['dig']:.2f} 式{s['gap']:.2f} "
              f"幅{'○' if s['hit'] else '×'}({s['lo']:.3g}-{s['hi']:.3g}) | " +
              " ".join(f"{r['name']}:{r['v']:g}/{r['act']:.4g}={r['r']:.2f}{'' if r['hit'] else '×'}{r['kind']}" for r in s["rows"]))
    F = [r for s in ALL for r in s["rows"]]
    print("合計 ならした外れ", gm([s["fold"] for s in ALL]), "2倍以内", sum(s["fold"] <= 2 for s in ALL),
          "3倍以内", sum(s["fold"] <= 3 for s in ALL), "最大", max((s["fold"], s["key"]) for s in ALL))
    for k in (0, 1):
        g = [r for r in F if r["k"] == k]
        print("仮定", ("見当で置いた数", "知っていた数")[k], len(g), "ならした外れ", gm([fold(r["r"]) for r in g]), "幅の的中", sum(r["hit"] for r in g) / len(g))
    print("合計の幅 的中", sum(s["hit"] for s in ALL), "最悪の幅", sum(s["whit"] for s in ALL))
    for n in (0, 1, 2):
        g = [s for s in ALL if s["seen"] == n]; print("例の作り方", ("合計を知らずに作った", "桁の見当がついていた", "合計を知って作った")[n], len(g), "ならした外れ", gm([s["fold"] for s in g]))
