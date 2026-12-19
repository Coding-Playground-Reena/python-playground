# Python Playground

用真實的 git 開發流程練習 Python：**fork → branch → 寫程式 → push 看測試 → PR**。

## 第一次設定（先做 [Quest 00](quests/q00-first-pr/README.md)）

1. 按右上角 **Fork**（取消勾選「Copy the `main` branch only」）。你的 fork 是公開的，請不要放個資。
2. 到你 fork 的 **Actions** 分頁，按 **I understand my workflows, go ahead and enable them**。
3. clone 你的 fork：

   ```bash
   git clone git@github.com:<你的帳號>/python-playground.git
   cd python-playground
   ```

## 做一題

> 這個 repo 同時放「Python 程式設計」與「Python 物件導向」兩門課的題目，老師會告訴你做哪一邊。物件導向的題目（`p-pyoop-…`）一樣編輯同資料夾的 `solution.py`，只是測試是「用你寫的類別去呼叫」，本機用 `python -m judge.status <題目>` 跑公開測試。

```bash
git switch -c feat/p-io-coffee-order      # 一題一個 branch
# 打開 problems/basic/p-io-coffee-order/README.md 看題目，編輯同資料夾的 solution.py
python -m judge.status p-io-coffee-order  # 本機跑公開測資（或 pytest problems/basic/p-io-coffee-order）
git commit -am "feat: 完成咖啡訂單"
git push -u origin feat/p-io-coffee-order  # 推上去，Actions 會跑公開測資
```

- 題目依章節分組，見 [題目索引](problems/README.md)；每題都是獨立的，可以從任何一章開始。
- 題目在 `problems/basic/<題目id>/`（Python 程式設計）與 `problems/oop/<題目id>/`（Python 物件導向），只改該資料夾裡的 `solution.py`，不要動 `tests/` 和 `judge/`。
- `python -m judge.status` 不加題目 id 會列出全部題目；沒碰過的題目顯示 ⬜，不會算失敗。
- **公開測資全過 ≠ 完成**：正式評分還有隱藏測資，想想邊界值和不同的輸入。

## 老師更新了題目怎麼辦？

fork 只是建立當下的快照，老師之後新增或修正的題目不會自動出現在你的 fork。要拿到新內容：

1. 到**你的 fork** 的 GitHub 頁面，按 **Sync fork** → **Update branch**
2. 回到本機：`git switch main && git pull`

## Git 成就

做題目、在自己的 fork 開 PR 並 merge 的過程中，Portal 的「練習」分頁會自動解鎖 Git 成就（不用額外提交）。
在你自己 fork 的 PR 說明勾選「請隊友 alice 來搗亂」，可以練習解衝突。fork 裡的 `progress-sync` 會在 PR merge 後自動通知老師的系統；沒有它也沒關係，下次送評分時會一併更新。

## 開發流程（建議）

```
feat/xxx ──PR──► dev ──PR──► main      （都在你自己的 fork 裡）
```

在你的 fork 裡開 PR、merge，練習完整流程。想讓老師評分時，再從你的 branch 對 **upstream** 開 PR。

> 對 upstream 開的 PR **只用來評分，不會被 merge**。你的 fork 才是你練習 merge 的地方。

## Git 關卡

| Quest | 內容 |
|---|---|
| [q00-first-pr](quests/q00-first-pr/README.md) | 第一次 push：fork → clone → branch → commit → push（**不管從哪一章開始都先做**） |
| [q01-conflict](quests/q01-conflict/README.md) | 製造並解決一次 merge conflict（用隊友模擬器） |

## 目錄

```
problems/basic/<id>/  程式設計題目、solution.py、公開測資
problems/oop/<id>/    物件導向題目、solution.py、公開測試
quests/               git 練習關卡
judge/                評分程式（請勿修改；評分時一律使用 upstream 的版本）
scripts/teammate.py   隊友模擬器
meta/                 出題者的檢查，學生不用理會
```
