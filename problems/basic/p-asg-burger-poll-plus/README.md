# 漢堡店問卷調查（推薦與冷門）

> 對應課程：Python 程式設計 · Assignment 09　｜　`p-asg-burger-poll-plus`

延續漢堡店問卷：每行輸入 `姓名 漢堡名稱`，直到 `end`。除了 `Burger:` 與 `Popular:`（和前一題完全一樣）之外，還要多輸出兩項：

**Recommend:**　投給**最受歡迎漢堡**（若平手，就是任一最受歡迎漢堡）的人，除了那些漢堡之外還投過哪些漢堡？找出其中**被這群人投最多（不同的人數）**的漢堡，依名稱排序後用 list 印出；沒有的話印 `None`。

**Unpopular:**　在**不是最受歡迎**的漢堡當中，找出**得票最少**的（平手就全部列出，依名稱排序），格式和 Popular 相同（`漢堡名稱 得票人數`、排序後姓名 list）；沒有符合的漢堡印 `None`。

輸出順序：`Burger:`、`Popular:`、`Recommend:`、`Unpopular:`，之間不需要空行。（票數以不同的人計算，測資不會有同一個人重複投同一種漢堡。）

## 範例

輸入（每行一筆）：

```
Eren ClassicCheese
Mikasa BaconCheese
Eren BaconCheese
Mikasa MushroomSwiss
Armin BBQRanch
Armin MushroomSwiss
Jean Western
Mikasa ClassicCheese
Connie Western
Sasha JalapenoPopper
Armin ClassicCheese
Sasha ClassicCheese
Connie BaconCheese
Sasha BaconCheese
Sasha MushroomSwiss
Eren BBQRanch
Sasha Western
Historia TeriyakiPineapple
Sasha BBQRanch
end
```

輸出：

```
Burger:
['BBQRanch', 'BaconCheese', 'ClassicCheese', 'JalapenoPopper', 'MushroomSwiss', 'TeriyakiPineapple', 'Western']
Popular:
BaconCheese 4
['Connie', 'Eren', 'Mikasa', 'Sasha']
ClassicCheese 4
['Armin', 'Eren', 'Mikasa', 'Sasha']
Recommend:
['BBQRanch', 'MushroomSwiss']
Unpopular:
JalapenoPopper 1
['Sasha']
TeriyakiPineapple 1
['Historia']
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 怎麼測

```bash
python -m judge.status p-asg-burger-poll-plus   # 跑公開測資
pytest problems/basic/p-asg-burger-poll-plus              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
