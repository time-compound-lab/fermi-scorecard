# 『フェルミ推定は、答え合わせで上手くなる』のコード

実際の統計で採点する50問　分解・仮定・計算の立て方と、桁を外さない誤差の見積もり方

Time & Compound Lab の本『フェルミ推定は、答え合わせで上手くなる』（海野 岳志）に載っているコードの全部です。

## 手に入れ方

- 緑の「Code」ボタン →「Download ZIP」で、まとめて手に入ります。
- git を使うなら：`git clone https://github.com/time-compound-lab/fermi-scorecard.git`

## 動かし方

必要なもの：Python 3.12 以上（標準ライブラリだけ）

例：

```
python3 score.py
python3 mine.py
```

## フォルダ

`estimates.py` が統計を開く前に作った推定例（解き方を見せる見本）、`actual.py` が実際の値と出どころ、`score.py` が採点です。`luck.py` は第2章の「まぐれ」の計算。`mine.py` の数を書きかえると、自分の問いを採点できます。

## 使ってよい範囲

MIT ライセンスです。自由に写し、直し、使ってください。
