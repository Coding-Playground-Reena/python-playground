# 組隊拳擊機排行

遊戲裡有五種職業，每個職業有固定的基礎攻擊力：

| 職業 | 類別 | 基礎攻擊力 |
|---|---|---|
| 劍士 | `Warrior` | 40 |
| 弓箭手 | `Bowmen` | 25 |
| 法師 | `Magician` | 30 |
| 盜賊 | `Thief` | 50 |
| 海盜 | `Pirate` | 34 |

## Character（抽象父類別，用 `abc.ABC`）

- 屬性 `name`（暱稱）；`Character(name)`
- `@abstractmethod attack()`：回傳基礎攻擊力
- `@abstractmethod teammate()`：回傳 `"<職業類別名稱> : <暱稱>"`，例如 `Magician : Luna`

## 五個職業類別

`Warrior(name)`、`Bowmen(name)`、`Magician(name)`、`Thief(name)`、`Pirate(name)`，都繼承 `Character`，各自設定基礎攻擊力、實作 `attack()` 與 `teammate()`。

## Team（隊伍）

- `Team(members=None)`：`members` 是 `Character` 的串列（可以不給，之後用 `add`）；`add(member)`
- `attack()` ＝ **BUFF**：
  - 所有成員基礎攻擊力的總和
  - 同一個職業有 k 位成員（k ≥ 2）時，額外增加 `(k − 1) ×` 該職業基礎攻擊力
  - 例：3 位劍士 → 120，再加 2 × 40 = 80，BUFF 是 200
- `teammate()`：所有成員的 `teammate()` 字串，**先依職業名稱（字母順序）、同職業再依暱稱**排序，用 `\n` 連接

## 排行榜

- `rank_text(teams)`：依 `attack()` **由高到低**排序（相同的先報名＝先在串列裡的排前面），回傳字串。每個隊伍一個區塊，區塊之間空一行：

```
Tier 1 team:
Magician : Luna
Thief : Max
Warrior : Leo
Team BUFF : 120

Tier 2 team:
Bowmen : Ray
Pirate : Ken
Warrior : Ben
Team BUFF : 99
```

- `print_rank(teams)`：把 `rank_text(teams)` 印出來

> 只要編輯 `solution.py`。起始檔已經放好空殼讓它能執行，你要把 `TODO` 補完；不要改類別與方法的名稱。
