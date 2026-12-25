"""自分の問いを採点する。下の3か所を書きかえて、python3 mine.py と打つ。"""
import math

# 1) 仮定：(名前, 自分の数, 下, 上, 実際の値, 掛けるなら 1・割るなら -1)
ROWS = [
    ("人口", 120_000_000, 120_000_000, 125_000_000, 122_973_000, 1),
    ("1人の1年の回数", 104, 50, 200, 132.9, 1),
    ("1回の買い物", 700, 500, 900, 737.9, 1),
]
# 2) 仮定のほかに掛ける、決まった数（365日など。なければ 1）
CONST = 1
# 3) 合計の、実際の値
TOTAL = 12_058_271_000_000

mine = middle = CONST
product, total_miss, width2 = 1, 1, 0
for name, v, lo, hi, real, sign in ROWS:
    push = (v / real) ** sign
    print(f"{name}　押した倍率 {push:.2f}　幅に{'入った' if lo <= real <= hi else '入らなかった'}")
    mine *= v ** sign
    middle *= math.sqrt(lo * hi) ** sign
    product *= push
    total_miss *= max(push, 1 / push)
    width2 += math.log(math.sqrt(hi / lo)) ** 2
ratio, w = mine / TOTAL, math.exp(math.sqrt(width2))
gap = ratio / product
total_miss *= max(gap, 1 / gap)
print(f"式のずれ {gap:.2f}")
print(f"合計 {mine:,.0f}　実際の {ratio:.2f} 倍　桁の誤差 {abs(math.log10(ratio)):.2f}")
print(f"外れの総量 {total_miss:.2f} 倍　残った外れ {max(ratio, 1/ratio):.2f} 倍")
print(f"合計の幅 {middle/w:,.0f} 〜 {middle*w:,.0f}　{'入った' if middle/w <= TOTAL <= middle*w else '入らなかった'}")
