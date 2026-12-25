"""統計で確かめた実際の値。確認日は、どれも 2026-12-25（このファイルの出典を開いて読んだ日）。

A[問い] = dict(
  total=合計の実際の値, tsrc=[出典の記号], defn=合計の定義, gapwhy=式のずれのわけ（あるとき）,
  f=[(実際の値, 種類, 出典の記号, ひとこと), ...] )
種類：s=統計の値　c=統計どうしの割り算（その仮定のための統計を、別に使った）
　　　r=逆算（その仮定のための統計は使わず、合計と、ほかの仮定の実際の値だけから、割り算で出した。ほかの所のずれも入りこむ）
"""
DATE = "2026-12-25"
# 記号: (出したところ「調査や資料の名前」, 時点, URL)
S = {
 "census": ("総務省統計局「令和7年国勢調査 人口等基本集計 結果の概要」", "2025年10月1日", "https://www.stat.go.jp/data/kokusei/2025/kekka/pdf/outline_01.pdf"),
 "age": ("総務省統計局「日本統計年鑑 第76回」表2-5 年齢、男女別人口", "2024年10月1日", "https://www.stat.go.jp/data/nenkan/76nenkan/02.html"),
 "conv": ("流通ニュース（日本フランチャイズチェーン協会「コンビニエンスストア統計調査月報」の報道。1〜12月の12本を足した）", "2025年", "https://www.ryutsuu.biz/sales/s012017.html"),
 "jama": ("日本自動車工業会「四輪車」の統計", "2025年", "https://www.jama.or.jp/statistics/facts/four_wheeled/index.html"),
 "airia": ("自動車検査登録情報協会「車種別の平均使用年数」", "2026年3月末", "https://www.airia.or.jp/publish/file/shiyounensuu_2026.pdf"),
 "vital": ("厚生労働省「令和7年 人口動態統計（確定数）の概況」", "2025年", "https://www.mhlw.go.jp/toukei/saikin/hw/jinkou/kakutei25/dl/04_houdouR07.pdf"),
 "life": ("厚生労働省「令和7年 簡易生命表の概況」", "2025年", "https://www.mhlw.go.jp/toukei/saikin/hw/life/life25/dl/life25-02.pdf"),
 "ss": ("資源エネルギー庁「揮発油販売業者数及び給油所数の推移（登録ベース）」", "2026年3月末", "https://www.enecho.meti.go.jp/category/resources_and_fuel/distribution/hinnkakuhou/260824.html"),
 "gasoline": ("総務省統計局「日本統計年鑑 第76回」表11-11 石油製品需給", "2025年度", "https://www.stat.go.jp/data/nenkan/76nenkan/11.html"),
 "fuel": ("国土交通省「自動車燃料消費量調査」令和7年度 第1表", "2025年度", "https://www.e-stat.go.jp/stat-search/file-download?statInfId=000040468862&fileKind=4"),
 "coffee": ("全日本コーヒー協会「日本のコーヒー需給」の統計", "2025年", "https://www.ajca.or.jp/data/"),
 "cups": ("全日本コーヒー協会「コーヒーの需要動向に関する基本調査」", "2024年", "https://ajca.or.jp/pdf/data-inyouchosa-2024.pdf"),
 "fbs": ("農林水産省「令和7年度 食料需給表（概算）」", "2025年度", "https://www.maff.go.jp/j/zyukyu/fbs/attach/xls/index-4.xlsx"),
 "iec": ("World Egg Organisation（旧・国際鶏卵委員会）の各国データを使った講演資料", "2023年", "https://www.worldeggorganisation.com/app/uploads/2025/09/Weds-AM-5-Peter-van-Horne.pdf"),
 "rice": ("農林水産省「米穀の需給及び価格の安定に関する基本指針」令和8年10月30日", "2025年7月〜2026年6月", "https://www.maff.go.jp/j/seisan/keikaku/beikoku_sisin/shishin/shishin_20261030.pdf"),
 "crop": ("農林水産省「令和8年産 水陸稲の収穫量」", "2026年産", "https://www.maff.go.jp/j/tokei/kouhyou/sakumotu/sakkyou_kome/pdf/syukaku_suiriku_26.pdf"),
 "bowl": ("農林水産省「ごはんの給食」の資料", "2026年に閲覧", "https://www.maff.go.jp/j/syouan/keikaku/soukatu/attach/pdf/gohan_kyusyoku-26.pdf"),
 "tabako": ("財務省 財政制度等審議会 たばこ事業等分科会の資料", "2025年度", "https://www.mof.go.jp/about_mof/councils/fiscal_system_council/sub-of_tabacco/proceedings/material/tabako20260514c.pdf"),
 "smoke": ("厚生労働省「令和7年 国民健康・栄養調査」", "2025年", "https://www.mhlw.go.jp/content/10900000/001774559.pdf"),
 "iryo": ("厚生労働省「令和7年 医療施設（動態）調査・病院報告の概況」", "2025年", "https://www.mhlw.go.jp/toukei/saikin/hw/iryosd/25/dl/11gaikyou07.pdf"),
 "kanja": ("厚生労働省「令和5年 患者調査の概況」", "2023年10月の1日", "https://www.mhlw.go.jp/toukei/saikin/hw/kanja/23/dl/kanjya.pdf"),
 "iryohi": ("厚生労働省「令和6年度 医療費の動向」", "2024年度", "https://www.mhlw.go.jp/topics/medias/year/24/dl/iryouhi_data.pdf"),
 "amb": ("総務省消防庁「令和8年版 救急・救助の現況」", "2025年", "https://www.fdma.go.jp/publication/rescue/items/kkkg_r08_01_kyukyu.pdf"),
 "fire": ("総務省消防庁「令和7年 火災の概要（確定値）」", "2025年", "https://www.fdma.go.jp/pressrelease/statistics/items/20261208_boujou_kasai2.pdf"),
 "dog": ("ペットフード協会「2026年 全国犬猫飼育実態調査」主要指標", "2026年", "https://petfood.or.jp/pdf/data/2026/3.pdf"),
 "petfood": ("ペットフード協会「2025年度 ペットフード産業実態調査」", "2025年度", "https://petfood.or.jp/pdf/data/2025/data.pdf"),
 "koshien": ("日本高等学校野球連盟「部員数統計（硬式）」", "2026年度", "https://www.jhbf.or.jp/data/statistical/index_koushiki.html"),
 "school": ("文部科学省「令和8年度 学校基本調査（確定値）」", "2026年5月1日", "https://www.mext.go.jp/content/20261216-mxt_chousa01-000050842_01.pdf.pdf"),
 "school7": ("文部科学省「令和7年度 学校基本調査（確定値）」", "2025年5月1日", "https://www.mext.go.jp/content/20251226-mxt_chousa01-000044291_01.pdf"),
 "age18": ("総務省統計局「統計トピックス No.147」", "2026年1月1日", "https://www.stat.go.jp/data/jinsui/topics/topi1472.html"),
 "doctor": ("厚生労働省「令和6年 医師・歯科医師・薬剤師統計の概況」", "2024年12月31日", "https://www.mhlw.go.jp/toukei/saikin/hw/ishi/24/dl/R06_1gaikyo.pdf"),
 "kokushi": ("厚生労働省「第120回 医師国家試験の合格発表」", "2026年", "https://www.mhlw.go.jp/general/sikaku/successlist/2026/siken01/about.html"),
 "lawyer": ("最高裁判所「裁判所データブック2026」", "2026年", "https://www.courts.go.jp/assets/db2026_105.pdf"),
 "shiho": ("法務省「令和8年司法試験の採点結果」", "2026年", "https://www.moj.go.jp/content/001474194.pdf"),
 "milk": ("農林水産省「令和5年度 学校給食用牛乳供給事業概況」", "2023年度", "https://www.maff.go.jp/j/chikusan/gyunyu/lin/attach/pdf/index-336.pdf"),
 "stay": ("観光庁「宿泊旅行統計調査」2025年・年間値（確定値）", "2025年", "https://www.mlit.go.jp/kankocho/content/002010560.pdf"),
 "rooms": ("厚生労働省「令和7年度 衛生行政報告例」第4章 第8表", "2026年3月末", "https://www.e-stat.go.jp/stat-search/file-download?statInfId=000040516076&fileKind=1"),
 "jnto": ("日本政府観光局（JNTO）「訪日外客数」の確定値", "2025年", "https://www.jnto.go.jp/statistics/data/_files/20260819_1615-6.pdf"),
 "nights": ("観光庁「インバウンド消費動向調査」2025年暦年 確報 表4-1", "2025年", "https://www.mlit.go.jp/kankocho/content/002025515.xls"),
 "spend": ("観光庁「インバウンド消費動向調査」2025年暦年 確報の概要", "2025年", "https://www.mlit.go.jp/kankocho/content/002020046.pdf"),
 "olc": ("オリエンタルランド「有価証券報告書」", "2025年4月〜2026年3月", "https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YCJX.pdf"),
 "olc2": ("The社史（オリエンタルランドの決算とファクトブックのまとめ）", "2025年4月〜2026年3月", "https://the-shashi.com/tse/4661/kpi/"),
 "air": ("国土交通省「航空輸送統計年報（令和7年度）概要」", "2025年度", "https://www.mlit.go.jp/report/press/content/002009415.pdf"),
 "flight": ("国土交通省「航空輸送統計速報」2025年4月〜2026年3月の12か月", "2025年度", "https://www.mlit.go.jp/report/press/content/001984216.pdf"),
 "golf": ("総務省・経済産業省「2020年 経済構造実態調査（乙調査）」ゴルフ場 第4表", "2019年の1年", "https://www.e-stat.go.jp/stat-search/file-download?statInfId=000032110208&fileKind=0"),
 "fuji": ("環境省「2026年夏期の富士山登山者数について（詳細版）」", "2026年", "https://www.env.go.jp/park/fujihakone/data/files/fujihakone_shosai_R8.pdf"),
 "npb": ("日本野球機構「2026年 セ・パ公式戦 入場者数」", "2026年", "https://npb.jp/news/detail/20261009_02.html"),
 "nenga": ("熊本日日新聞（日本郵便の発表の報道）", "2027年用", "https://kumanichi.com/articles/2030915"),
 "parcel": ("国土交通省「令和7年度 宅配便取扱個数」", "2025年度", "https://www.mlit.go.jp/report/press/jidosha04_hh_000371.html"),
 "lib": ("総務省統計局「日本統計年鑑 第76回」表26-3 公共図書館（社会教育調査）", "2024年10月（貸出は2023年度）", "https://www.stat.go.jp/data/nenkan/76nenkan/26.html"),
 "libday": ("文部科学省「令和6年度 社会教育調査」図書館調査 第84表", "2023年度", "https://www.e-stat.go.jp/stat-search/file-download?statInfId=000040439493&fileKind=0"),
 "road": ("国土交通省「道路統計年報2025」道路の概況", "2024年3月31日", "https://www.mlit.go.jp/road/ir/ir-data/tokei-nen/2025/xlsx/gaikyou.xlsx"),
 "pole": ("国土交通省「第3次無電柱化推進計画」の素案", "2026年", "https://www.mlit.go.jp/road/ir/ir-council/chicyuka/pdf24/02.pdf"),
 "signal": ("警察庁「都道府県別 交通信号機等ストック数」", "2026年3月末", "https://www.npa.go.jp/bureau/traffic/seibi2/annzen-shisetu/hyoushiki-shingouki/2026_shingoukistock.pdf"),
 "post": ("総務省「令和8年版 情報通信白書」（日本郵便の数字）", "2025年3月末", "https://www.soumu.go.jp/johotsusintokei/whitepaper/ja/r08/pdf/n21c0000.pdf"),
 "hab": ("富山県「面積と可住地面積比率」", "2019年10月1日", "https://www.pref.toyama.jp/sections/1015/lib/shihyo/_shihyo02/_admin/001.pdf"),
 "area": ("総務省統計局「日本統計年鑑 第76回」表1-1 都道府県別面積", "2026年", "https://www.stat.go.jp/data/nenkan/76nenkan/01.html"),
 "water": ("国土交通省「令和8年版 日本の水資源の現況」", "降水は1992〜2021年の平均、生活用水は2023年度", "https://www.mlit.go.jp/mizukokudo/mizsei/content/002015451.pdf"),
 "biwa": ("滋賀県「琵琶湖の概要」", "2026年に閲覧", "https://www.pref.shiga.lg.jp/de51/2878.html"),
 "ship": ("電波新聞デジタル（日本電機工業会の発表の報道。エアコンは日本冷凍空調工業会の調査）", "2025年度", "https://dempa-digital.com/article/713559"),
 "shohi": ("内閣府「消費動向調査」2026年3月", "2026年3月", "https://www.esri.cao.go.jp/jp/stat/shouhi/honbun202603.pdf"),
 "mmri": ("MM総研「2025年度通期 国内携帯電話端末の出荷台数調査」", "2025年度", "https://www.m2ri.jp/release/detail.html?id=714"),
 "tsushin": ("総務省「令和7年 通信利用動向調査」", "2025年8月末", "https://www.soumu.go.jp/main_content/001074767.pdf"),
 "house": ("国土交通省「建築着工統計調査報告」令和7年度計", "2025年度", "https://www.mlit.go.jp/report/press/content/kencha714.pdf"),
 "stock": ("総務省統計局「日本統計年鑑 第76回」表21-1（住宅・土地統計調査）", "2023年10月", "https://www.stat.go.jp/data/nenkan/76nenkan/21.html"),
 "gomi": ("環境省「一般廃棄物の排出及び処理状況等（令和6年度）」", "2024年度", "https://www.env.go.jp/press/press_03502.html"),
 "blood": ("厚生労働省 献血者数の推移の資料", "2024年度", "https://www.mhlw.go.jp/content/001775524.pdf"),
 "donor": ("厚生労働省 献血推進調査会の資料「実献血者数」", "2024年度", "https://www.mhlw.go.jp/content/11127000/001515256.pdf"),
 "noodle": ("日本即席食品工業協会 令和8年 総会資料", "2025年度", "https://www.instantramen.or.jp/instantramen_data/about/organization/generalmeeting_r08.pdf"),
 "hoiku": ("こども家庭庁「保育所等関連状況取りまとめ」", "2026年4月1日", "https://www.cfa.go.jp/policies/hoiku/torimatome/r8"),
 "power": ("総務省統計局「日本統計年鑑 第76回」表11-4（総合エネルギー統計）", "2024年度", "https://www.stat.go.jp/data/nenkan/76nenkan/11.html"),
 "elev": ("日本エレベーター協会「2025年度 昇降機設置台数等調査結果報告」", "2026年3月31日", "https://www.n-elekyo.or.jp/about/elevatorjournal/pdf/Journal60_01.pdf"),
 "mans": ("国土交通省 マンション政策の資料", "2025年末", "https://www.mlit.go.jp/jutakukentiku/house/content/002027585.pdf"),
 "banana": ("農林水産省「農林水産物輸出入概況 2025年」（貿易統計の確定値）", "2025年", "https://www.e-stat.go.jp/stat-search/file-download?statInfId=000040551088&fileKind=2"),
 "shokon": ("国立社会保障・人口問題研究所「人口統計資料集 2026」表6-1 初婚・再婚別婚姻数および婚姻率", "2024年", "https://www.ipss.go.jp/syoushika/tohkei/Popular/P_Detail2026.asp?fname=T06-01.htm"),
 "food": ("文部科学省「食品成分データベース」（廃棄率40%）と厚生労働省「健康日本21アクション支援システム」（果物200gはバナナ2本）", "2026年に閲覧", "https://fooddb.mext.go.jp/details/details.pl?ITEM_NO=7_07107_7"),
}
POP = (122_973_000, "s", "census", "")
HH = (57_182_000, "s", "census", "一般の世帯。1 人暮らしが 4 割")
CAR = (62_365_000, "s", "jama", "軽自動車も入れた保有台数")
ROAD = (1_222_131.594, "s", "road", "細い市町村道まで入れた実際の長さ。高速道路は除く")
UNM = (30.6 + 29.1 + 20.4 + 18.7) / 400   # 45〜49歳と50〜54歳の未婚の割合。男、女の順（2025年）
CARGAS = (88_543_091 + 80_992_513 + 137_852_326 + 160_560_884) * 1e3   # ガソリンで走った分
CARKM = (88_543_091 + 80_992_513 + 137_852_326 + 160_560_884 + 16_243_015 + 1_984_376) * 1e3
CARL = (9_213_432 + 6_684_782 + 8_761_238 + 10_609_850) * 1e3
FL = (70313, 70686, 63602, 72132, 72667, 70039, 73455, 75493, 72759, 69297, 70870, 70327)
LIBD = (125*44 + 175*22 + 225*162 + 275*2020 + 325*1097 + 355*(3393-44-22-162-2020-1097)) / 3393
CSHOP = sum((55732,55850,55792,55855,55829,55852,55882,55923,55936,55962,56007,56054)) / 12
CVIS, CSALE = 16_341_422_000, 12_058_271_000_000
R = None  # 逆算（score.py が計算する）
A = {}


def a(key, total, tsrc, defn, f, gapwhy=""):
    A[key] = dict(total=total, tsrc=tsrc.split(), defn=defn, f=f, gapwhy=gapwhy)


a("conv", CSALE, "conv", "協会の正会員 7 社の全店の売上を、12 か月足した額", [
    (CSHOP, "s", "conv", "12 か月の平均"), (CVIS/365/CSHOP, "c", "conv", ""), (CSALE/CVIS, "c", "conv", "税を抜いた額")])
a("newcar", 3_836_000, "jama", "軽自動車も入れた、乗用車の新車の販売台数", [CAR, (13.13, "s", "airia", "軽を除く。登録を消した車の平均")],
  "登録を消した車の平均の年数は、いま走っている車が最後まで使われる年数とは違う。使用年数に軽は入っていない")
a("death", 1_589_533, "vital", "日本にいる日本人の、1 年の死亡の届け出", [POP, ((81.35+87.33)/2, "s", "life", "男女の平均")],
  "「人口÷寿命」は、どの年に生まれた人も同じ数のときの式。いま亡くなる人の多くは 80 代と 90 代で、1 年に 200 万人前後が生まれた世代。人口には外国人も入り、死亡は日本人だけの届け出なので、数える範囲も少し違う")
a("marriage", 489_158, "vital", "1 年の婚姻の届け出。再婚も入る", [(1_300_000, "s", "age", "30 歳の人口。外国人も入る"), (1-UNM, "c", "census", "50 歳のころまでに結婚した割合。上の世代の数字")],
  "割合は上の世代のもの。再婚も入る")
A["marriage"]["more"] = ("shokon", "式が数えるのは初婚だけ。2024 年の結婚のうち初婚は、夫の 82.1%、妻の 84.4%。数え忘れた再婚と、多すぎた初婚が消し合い、合計だけが合って見える")
SHOKON = (.821 + .844) / 2
a("gs", 26_412, "ss", "登録されている給油所の数", [CAR, (CARL/62_365_000, "c", "fuel", "軽油の車とハイブリッドも台数に入る"),
    (43_609_000_000/26_412/365, "c", "gasoline", "全国の販売量を、数と日数で割った")],
  "ガソリンは、軽トラックなどの貨物車も使う")
a("coffee", 397_272, "coffee", "国内の消費量（生豆に直した重さ）", [POP, (10.05/7, "s", "cups", "12〜79 歳が 1 週間に 10.05 杯"), (R, "r", "", "缶やペットボトルの分も入りこむ")])
a("egg", 2_432_000, "fbs", "国内の生産量（殻つき）", [POP, (320/365, "s", "iec", "1 年に 320 個。2023 年の数字"), (R, "r", "", "")])
a("rice", 6_070_000, "rice", "主食用米などの需要の実績（精米に直した重さ）", [POP, (R, "r", "", "弁当・すし・訪日客が食べた分も入る。加工用米は入らない"), (65, "s", "bowl", "茶わん 1 杯の目安")])
a("tobacco", 78.1e9, "tabako", "紙巻たばこの販売本数。加熱式は入らない", [(104_514_000, "c", "age", "20 歳以上"), (.149, "s", "smoke", "加熱式だけの人も入る"), (R, "r", "", "加熱式の人も分母に入るので、実際より少なく出る")])
a("dental", 65_624, "iryo", "歯科診療所の施設数", [POP, (3.86e8/122_973_000, "c", "iryohi", "1 年に延べ 3.86 億日。歯科診療所で、保険などを使った分"), (1_263_800/65_624, "c", "kanja", "2023 年 10 月の、平日 1 日の外来患者の推計"), (R, "r", "", "")])
a("bed", 1_518_172, "iryo", "病院と診療所の病床の合計", [POP, (1_175_300/122_973_000, "c", "kanja", ""), (.779, "s", "iryo", "病院の病床利用率")], "患者の数は 2023 年、ベッドは 2025 年の数字")
a("ambulance", 7_684_760, "amb", "救急自動車の出動件数", [(5_552, "s", "amb", "2026 年 4 月 1 日"), (R, "r", "amb", "")])
a("fire", 40_887, "fire", "1 年の総出火件数", [HH, (57_182_000/12_436, "c", "fire", "住宅火災 12,436 件"), (12_436/40_887, "c", "fire", "")])
a("dog", 6_700_000, "dog", "飼育頭数の推計", [HH, (.0824, "s", "dog", ""), (1.38, "s", "dog", "")], "調査で使った世帯の数え方がちがう")
a("baseball", 124_116, "koshien", "高野連に入っている学校の、硬式の部員数", [(4_751, "s", "school", "全日制と定時制"), (3_746/4_751, "c", "koshien", ""), (33.1, "s", "koshien", "")])
a("univ", 3_000_427, "school", "大学の在学者。大学院も入れる", [(1_090_000, "s", "age18", ""), (.588, "s", "school", "浪人した人も入れた、学部への進学率"), (R, "r", "", "大学院・留学生・人口が多かった年の分も入る")])
a("doctor", 347_772, "doctor", "届け出のある医師の数", [(9_139, "s", "kokushi", ""), (R, "r", "", "昔は合格者が今より少なかった分も入る")])
a("lawyer", 48_119, "lawyer", "弁護士の数", [(1_595, "s", "shiho", "裁判官や検察官になる人も入る"), (R, "r", "", "昔の合格者は 1 年に 500 人ほどの時代が長い")])
a("school", 18_383, "school", "小学校の数（分校も入れる）", [(5_654_466, "s", "school", ""), (R, "r", "school", "")])
a("milk", 328_232, "milk", "学校給食用牛乳の供給量", [(9_004_596, "s", "school7", "小中学校と義務教育学校。2025 年の数字"), (1_641_158_752/9_038_337, "c", "milk", "1 人が受け取った本数"), (200, "s", "milk", "98.6% が 200 mL")],
  "牛乳の年度と児童の年度が 2 年ちがう。特別支援学校の分も入る")
a("hotel", 661_105_480, "stay", "延べ宿泊者数。簡易宿所も入れる", [(1_797_781, "s", "rooms", "旅館とホテル。簡易宿所は入らない"), (.616, "s", "stay", ""), (R, "r", "", "")])
a("inbound", 9_454_900_000_000, "spend", "訪日外国人旅行消費額（確報）", [(42_683_301, "s", "jnto", ""), (9.5206, "s", "nights", "クルーズ船の客を除く"), (R, "r", "", "")])
a("disney", 568_300_000_000, "olc", "オリエンタルランドのテーマパーク事業の売上高。ホテルは別", [(27_534_000/365, "c", "olc", "1 年の入園者 2,753.4 万人"), (18_403, "s", "olc2", "")], "事業の売上には「その他の収入」131 億円などが入る。チケットと商品にも、1 人あたりの数に出てこない分がある")
a("air", 112_503_000, "air", "国内定期便の旅客数", [(sum(FL)/365, "c", "flight", "12 か月の月報を足した"), (R, "r", "", ""), (.813, "s", "air", "座席と距離で重みを付けた利用率")])
a("golf", 79_252_935, "golf", "働く人が 5 人以上のゴルフ場の延べ利用者", [(1_992, "s", "golf", ""), (R, "r", "golf", ""), (331, "s", "golf", "")])
a("fuji", 240_436, "fuji", "八合目を通った人の数。機械が正しく数えられなかった日がある", [(72, "s", "fuji", "7 月 1 日〜9 月 10 日。10 日から開く道もある"), (R, "r", "fuji", "")])
a("npb", 27_177_247, "npb", "セ・パ公式戦の入場者数", [(858, "s", "npb", ""), (31_675, "s", "npb", "")])
a("newyear", 556_000_000, "nenga", "年賀はがきの当初の発行枚数", [HH, (R, "r", "", "発行枚数を世帯の数で割った値。会社の分も入る")])
a("parcel", 5_161_780_000, "parcel", "宅配便の取扱個数", [HH, (R, "r", "", "会社あての荷物も入る")])
a("library", 593_895_000, "lib", "公共図書館の 1 年の貸出冊数", [(3_400, "s", "lib", ""), (R, "r", "", ""), (LIBD, "c", "libday", "開館日数の階級から平均を出した")])
a("pole", 36_000_000, "pole", "道路と民地に立つ電柱の、およその数", [ROAD, (R, "r", "", "")])
a("signal", 205_749, "signal", "信号機の基数。灯りの箱の数ではない", [ROAD, (R, "r", "signal", "")])
a("post", 172_609, "post", "郵便ポストの設置本数", [(122_635.37, "s", "hab", "山林と湖を除いた可住地"), (R, "r", "post", "")])
a("rain", 6_600, "water", "1 年に降る量の、30 年の平均", [(377_974.87, "s", "area", ""), (1.733, "s", "water", "")])
a("biwa", 275, "biwa", "湖の貯水量", [(669.26, "s", "biwa", ""), (41.2, "s", "biwa", "")])
a("paddy", 1_359_000, "crop", "2026 年産の主食用の作付面積", [(6_830_000, "s", "rice", "2025 年 7 月〜2026 年 6 月の需要。玄米の重さ"), (5.21, "s", "crop", "")], "この年は、使う量より多く作られた")
a("fridge", 3_521_000, "ship", "国内向けの出荷台数", [HH, (R, "r", "", ""), (13.1, "s", "shohi", "2 人以上の世帯が買い替えたとき")])
a("aircon", 10_029_000, "ship", "ルームエアコンの国内向けの出荷台数", [HH, (2.845, "s", "shohi", "2 人以上の世帯の平均"), (13.4, "s", "shohi", "2 人以上の世帯が買い替えたとき")], "世帯の 4 割は 1 人暮らしで、台数が少ない")
a("phone", 31_328_000, "mmri", "国内向けの出荷台数", [POP, (.789, "s", "tsushin", "6 歳以上の人を調べた割合"), (4.6, "s", "shohi", "2 人以上の世帯が買い替えたとき。携帯電話ぜんぶ")], "この年度は、買い替えの割引や、古い通信の終わりで、ふだんより多く売れた。会社が買う分や 2 台目も、平均の年数に出てこない")
a("house", 711_171, "house", "新設住宅着工戸数", [(65_047_000, "s", "stock", "空き家も入れる"), (R, "r", "", "建てる数が昔より減り、使われていない空き家も住宅の数に入るので、本当の寿命より長く出る")])
a("waste", 38_110_000, "gomi", "ごみ総排出量", [POP, (839, "s", "gomi", "")], "人口の時点のちがい")
a("carkm", CARKM, "fuel", "自家用の乗用車が 1 年に走った距離の合計", [CAR, (R, "r", "fuel", "")])
a("blood", 4_987_309, "blood", "延べの献血者数", [(79_930_000, "c", "age", "16〜69 歳。種類で年の条件がちがう"), (2_490_112/79_930_000, "c", "donor", "1 年に 1 度でもした人 249 万人"), (4_987_309/2_490_112, "c", "donor", "")])
a("noodle", 5_905_000_000, "noodle", "即席めんの生産数量", [POP, (R, "r", "", "")])
a("nursery", 2_650_000, "hoiku", "保育所等を利用する児童", [(4_806_000, "c", "age", "2024 年 10 月"), (R, "r", "hoiku", "こども園・小規模保育も入る。幼稚園と、会社が主導する保育は入らない")])
a("power", 908/3.6*10, "power", "家庭部門の電力の消費", [HH, (R, "r", "power", "家庭の電力の合計を、世帯の数で割った値。世帯に直接たずねた環境省の調査では、月 334 kWh")])
a("petfood", 449_674_000_000, "petfood", "メーカーや輸入会社が、問屋などへ出荷した額", [(6_700_000+8_748_000, "s", "dog", ""), (R, "r", "", "店の利益は入っていない")])
a("elevator", 781_621, "elev", "協会の会員が保守している台数。一戸建ての家の分も入る", [(7_236_000, "s", "mans", "分譲のマンション"), (7_236_000/293_599, "c", "elev", "賃貸の集合住宅の台数も分母に入る"), (293_599/781_621, "c", "elev", "集合住宅用と報告された台数")])
a("water", 125, "water", "生活用水の使用量（蛇口に届いた量）", [POP, (281, "s", "water", "店や事務所の分も入る")], "水道を使っていない人の分")
a("banana", 1_059_793, "banana", "1 年の輸入量", [POP, (R, "r", "", ""), (100/.6, "c", "food", "食べる所 100 g を、廃棄率 40% から戻した")])

# 落とした問い（統計を開く前に決めた決まりのとおり）
DROP = {
 "cinema": "上映の回数と、1 回の客の、どちらの統計も開けなかった",
 "pharmacy": "1 日の処方箋と、開ける日数の、どちらの統計も開けなかった",
 "shinkansen": "席の埋まり方と、途中の入れ替わりの、どちらの統計も開けなかった",
 "tissue": "1 人が使う数と、1 ロールの重さの、どちらの統計も開けなかった",
 "pet": "出荷の本数の統計を開けなかった（協議会のページにつながらなかった）",
 "salon": "1 人が行く回数・1 日の客・開ける日数のどれも、統計を開けなかった",
 "koban": "交番で働く人の割合と、1 か所の人数の、どちらの統計も開けなかった",
 "poll": "全国の投票所の数の統計を開けなかった",
}
