"""第2章の計算：3つの仮定が、それぞれ½倍〜2倍のあいだで勝手に外れる人が、合計を「まぐれで」当てる割合。
仮定の外れは、倍率の対数が同じ確からしさでちらばるものとする（½倍と2倍が同じ重さ）。"""
import math, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
OK = 1.25                                    # 「当たり」＝1.25倍以内（0.8倍〜1.25倍）


def luck(n, N=1_000_000, big=2, seed=1994):
    r, L, T = random.Random(seed), math.log(big), math.log(OK)
    hit = good = 0
    for _ in range(N):
        x = [r.uniform(-L, L) for _ in range(n)]
        if abs(sum(x)) <= T:
            hit += 1
            good += max(map(abs, x)) <= T
    return hit / N, good / N


if __name__ == "__main__":
    for n in range(1, 6):
        h, g = luck(n)
        print(n, f"合計が当たり {h:.3f}　仮定も全部当たり {g:.3f}　当たりのうち {g/h:.3f}")
