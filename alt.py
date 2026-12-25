"""別の分け方をした人のための、実際の値。合計や仮定の実際の値を、ほかの土台で割り直しただけの数（どれも「計算」）。
ALT[問い] = [(ものさしの名前, 値, 単位), ...]"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from score import ALL
from actual import CARGAS
B = {s["key"]: s for s in ALL}
T = {k: s["total"] for k, s in B.items()}
f = lambda k, i: B[k]["rows"][i]["act"]
POP, HH, CAR, KM, HAB, LAND = 122_973_000, f("dog", 0), f("gs", 0), f("pole", 0), f("post", 0), f("rain", 0)
conv = f("conv", 0)
visits = f("conv", 1) * 365 * conv
ALT = {
 "conv": [("1人が1年に行く回数", visits/POP, "回"), ("1人が1年に使うお金", T["conv"]/POP, "円"), ("1店あたりの人口", POP/conv, "人")],
 "npb": [("1球団の本拠地の試合", 858/12, "試合"), ("1球団の1年の客", T["npb"]/12, "人"), ("1人が1年に見に行く回数", T["npb"]/POP, "回")],
 "biwa": [("国全体の生活用水に直すと", T["biwa"]/T["water"], "年分"), ("国に1年に降る量のうち", T["biwa"]/T["rain"], "")],
 "rain": [("都道府県1つあたり", T["rain"]/47, "億 m³"), ("1人あたり", T["rain"]*1e8/POP, "m³"), ("生活用水に直すと", T["rain"]/T["water"], "年分")],
 "milk": [("小学校1校の1年", 224_818/17_933, "kL"), ("1人の1年", f("milk", 1)*.2, "L"), ("国民1人あたり", T["milk"]*1000/POP, "L")],
 "gs": [("1か所あたりの人口", POP/T["gs"], "人"), ("1か所あたりの乗用車", CAR/T["gs"], "台"), ("道路何 km に1か所か", KM/T["gs"], "km")],
 "coffee": [("1世帯の1年", T["coffee"]*1000/HH, "kg"), ("1人の1年", T["coffee"]*1000/POP, "kg"), ("1人の1日（調査の杯数）", f("coffee", 1), "杯")],
 "dog": [("何人に1頭か", POP/T["dog"], "人"), ("何世帯に1頭か", HH/T["dog"], "世帯"), ("猫も入れた1世帯の頭数", f("petfood", 0)/HH, "頭")],
 "aircon": [("何人に1台売れるか", POP/T["aircon"], "人"), ("1世帯は何年に1台買うか", HH/T["aircon"], "年"), ("新しい家1戸あたり", T["aircon"]/T["house"], "台")],
 "newyear": [("1人が出す枚数", T["newyear"]/POP, "枚"), ("大人1人が出す枚数", T["newyear"]/f("tobacco", 0), "枚")],
 "parcel": [("1人が1年に受け取る数", T["parcel"]/POP, "個"), ("1日に全国で動く数", T["parcel"]/365, "個"), ("1世帯が1週間に受け取る数", T["parcel"]/HH/52, "個")],
 "power": [("1人の1か月", T["power"]*1e8/POP/12, "kWh"), ("1世帯の1日", T["power"]*1e8/HH/365, "kWh"), ("1世帯がならして使う電力", T["power"]*1e11/HH/8760, "W")],
 "carkm": [("1台の1日", T["carkm"]/CAR/365, "km"), ("1人あたり1日", T["carkm"]/POP/365, "km"), ("1 L で走る距離", CARGAS/(CAR*f("gs", 1)), "km")],
 "waste": [("1世帯の1日", T["waste"]*1e6/HH/365, "g"), ("1人の1年", T["waste"]*1000/POP, "kg")],
 "egg": [("1人が1年に食べる数", f("egg", 1)*365, "個"), ("1世帯の1週間", T["egg"]*1e6/HH/52, "g")],
 "rice": [("1人の1年", T["rice"]*1000/POP, "kg"), ("1世帯の1か月", T["rice"]*1000/HH/12, "kg"), ("1人の1日", T["rice"]*1e6/POP/365, "g")],
 "noodle": [("1人が1年に食べる数", T["noodle"]/POP, "食"), ("1世帯の1か月", T["noodle"]/HH/12, "食")],
 "banana": [("1人の1年", T["banana"]*1000/POP, "kg"), ("1世帯の1週間", T["banana"]*1e6/HH/52, "g")],
 "water": [("1世帯の1日", T["water"]*1e11/HH/365, "L"), ("1人の1年", T["water"]*1e8/POP, "m³")],
 "tobacco": [("大人1人の1年", T["tobacco"]/f("tobacco", 0), "本"), ("20本入りの箱で", T["tobacco"]/20, "箱")],
 "newcar": [("何人に1台売れるか", POP/T["newcar"], "人"), ("何世帯に1台売れるか", HH/T["newcar"], "世帯"), ("持っている台数÷売れた台数", CAR/T["newcar"], "年")],
 "fridge": [("何世帯に1台売れるか", HH/T["fridge"], "世帯"), ("何人に1台売れるか", POP/T["fridge"], "人")],
 "phone": [("何人に1台売れるか", POP/T["phone"], "人"), ("持つ人の数÷売れた台数", POP*f("phone", 1)/T["phone"], "年")],
 "house": [("何世帯に1戸建つか", HH/T["house"], "世帯"), ("婚姻1組あたり", T["house"]/T["marriage"], "戸")],
 "death": [("1日に亡くなる人", T["death"]/365, "人"), ("何人に1人か", POP/T["death"], "人")],
 "doctor": [("医師1人あたりの人口", POP/T["doctor"], "人"), ("病床1つあたりの医師", T["doctor"]/T["bed"], "人")],
 "lawyer": [("弁護士1人あたりの人口", POP/T["lawyer"], "人"), ("医師は弁護士の", T["doctor"]/T["lawyer"], "倍")],
 "univ": [("何人に1人が大学生か", POP/T["univ"], "人"), ("18歳人口の何年分か", T["univ"]/f("univ", 0), "年分")],
 "marriage": [("1日の組数", T["marriage"]/365, "組"), ("何人に1組か", POP/T["marriage"], "人"), ("1学年の人数の何割か", T["marriage"]/f("marriage", 0), "")],
 "ambulance": [("何人に1回呼ぶか", POP/T["ambulance"], "人"), ("1日の件数", T["ambulance"]/365, "件"), ("1隊あたりの人口", POP/f("ambulance", 0), "人")],
 "hotel": [("1人が1年に泊まる数", T["hotel"]/POP, "泊"), ("1日に泊まっている人", T["hotel"]/365, "人")],
 "disney": [("1人が何年に1度行くか", POP/(f("disney", 0)*365), "年"), ("1日の売上", T["disney"]/365, "円")],
 "air": [("1人が1年に乗る回数", T["air"]/POP, "回"), ("1日に乗る人", T["air"]/365, "人"), ("1便の客", T["air"]/365/f("air", 0), "人")],
 "golf": [("1人が1年に行く回数", T["golf"]/POP, "回"), ("1か所の1年の客", T["golf"]/f("golf", 0), "人")],
 "fuji": [("何人に1人が登るか", POP/T["fuji"], "人"), ("休日1日の客", 4193, "人"), ("平日1日の客", 148_186/50, "人")],
 "library": [("1人が1年に借りる冊数", T["library"]/POP, "冊"), ("1館あたりの人口", POP/f("library", 0), "人")],
 "dental": [("1か所あたりの人口", POP/T["dental"], "人"), ("コンビニ1店あたり", T["dental"]/conv, "か所")],
 "bed": [("1床あたりの人口", POP/T["bed"], "人"), ("1日に入院している人", POP*f("bed", 1), "人")],
 "school": [("1校あたりの人口", POP/T["school"], "人"), ("可住地何 km² に1校か", HAB/T["school"], "km²"), ("コンビニは小学校の", conv/T["school"], "倍")],
 "elevator": [("1台あたりの人口", POP/T["elevator"], "人"), ("集合住宅以外の台数", T["elevator"]*(1-f("elevator", 2)), "台")],
 "baseball": [("加盟校の数", f("baseball", 0)*f("baseball", 1), "校"), ("18歳人口3学年分の何%か", T["baseball"]/(3*f("univ", 0)), "")],
 "nursery": [("1学年あたり", T["nursery"]/6, "人"), ("何人に1人か", POP/T["nursery"], "人")],
 "blood": [("1日の献血者", T["blood"]/365, "人"), ("国民1人が1年にする回数", T["blood"]/POP, "回")],
 "fire": [("何人に1件か", POP/T["fire"], "人"), ("1日の件数", T["fire"]/365, "件"), ("救急は火事の", T["ambulance"]/T["fire"], "倍")],
 "pole": [("1人あたり", T["pole"]/POP, "本"), ("可住地1 km² あたり", T["pole"]/HAB, "本"), ("道路何 m に1本か", KM*1000/T["pole"], "m")],
 "signal": [("何人に1基か", POP/T["signal"], "人"), ("可住地1 km² あたり", T["signal"]/HAB, "基"), ("道路何 km に1基か", KM/T["signal"], "km")],
 "post": [("何人に1本か", POP/T["post"], "人"), ("道路何 km に1本か", KM/T["post"], "km"), ("コンビニ1店あたり", T["post"]/conv, "本")],
 "paddy": [("1 ha が養う人", POP/T["paddy"], "人"), ("国土に占める割合", T["paddy"]/100/LAND, ""), ("可住地に占める割合", T["paddy"]/100/HAB, "")],
 "inbound": [("1人が使うお金", T["inbound"]/f("inbound", 0), "円"), ("1日に日本にいる訪日客", f("inbound", 0)*f("inbound", 1)/365, "人"), ("コンビニの売上の", T["inbound"]/T["conv"], "倍")],
 "petfood": [("1世帯あたり1年", T["petfood"]/HH, "円"), ("1頭あたり1年", T["petfood"]/f("petfood", 0), "円")],
}
if __name__ == "__main__":
    assert set(ALT) == set(B), set(B) ^ set(ALT)
    for k, v in ALT.items():
        print(k, "／".join(f"{a} {x * 100:.3g}%" if not u else f"{a} {x:,.0f} {u}" if x >= 1000 else f"{a} {x:.3g} {u}" for a, x, u in v))
