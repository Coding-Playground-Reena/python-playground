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

> 這個 repo 放三門課的題目：**Python 程式設計**（`p-…`、`p-asg-…`）、**Python 物件導向**（`p-pyoop-…`）、**Python 專案開發**（`p-proj-…`），老師會告訴你做哪一邊。每題都是編輯同資料夾的 `solution.py`；物件導向的測試是「用你寫的類別去呼叫」，本機一樣用 `python -m judge.status <題目>` 跑公開測試。

```bash
git switch -c feat/p-io-coffee-order      # 一題一個 branch
# 打開 problems/basic/p-io-coffee-order/README.md 看題目，編輯同資料夾的 solution.py
python -m judge.status p-io-coffee-order  # 本機跑公開測資（或 pytest problems/basic/p-io-coffee-order）
git commit -am "feat: 完成咖啡訂單"
git push -u origin feat/p-io-coffee-order  # 推上去，Actions 會跑公開測資
```

- 題目依章節分組，見 [題目索引](problems/README.md)；每題都是獨立的，可以從任何一章開始。
- 題目在 `problems/basic/<題目id>/`（程式設計）、`problems/oop/<題目id>/`（物件導向）與 `problems/project/<題目id>/`（專案開發），只改該資料夾裡的 `solution.py`，不要動 `tests/` 和 `judge/`。
- `python -m judge.status` 不加題目 id 會列出全部題目；沒碰過的題目顯示 ⬜，不會算失敗。
- **公開測資全過 ≠ 完成**：正式評分還有隱藏測資，想想邊界值和不同的輸入。

### 輸出怎麼比對

評分時只看輸出，所以格式很重要。每題 README 的提示框會寫明這題用哪一種：

| 類型 | 規則 |
|---|---|
| 有輸入的題目（最常見） | `input()` 的提示文字**想寫什麼、有沒有寫都可以**；評分只看輸出的**最後幾行**，結果那幾行的文字、標點、空格、大小寫要和範例一致 |
| 選單／多輪互動的題目 | 提示與選單想印什麼都可以，範例裡的那幾行要**依序出現**，文字要一致 |
| 沒有輸入、格式本身是考點的題目 | **逐字完全一致**，連提示、標點、空格、換行都會比對，請照範例輸出 |

> 數字要和前面的文字隔開：預期 `42`，輸出 `答案：42` 可以，`答案42` 不行。

## 送出評分

1. 先在 Portal「設定」申請練習並填上你的 GitHub 帳號，等老師核准（核准前評分結果不會記錄）。
2. 題目寫好、公開測資本機都過了，`git push` 到你的 fork。
3. 到**老師的 repo**（upstream）開一個 Pull Request：base 是 `main`，從你的 fork 的 branch 開。**只用來評分，不會被 merge，合併按鈕被鎖住是正常的。**
4. 幾分鐘內 PR 會出現公開＋隱藏測資的評分結果，Portal 的「練習」分頁會自動更新（15 秒檢查一次，也可以按「🔄 重新整理」）。
5. 隱藏測資沒過時，可以在 Portal 選擇查看沒過的案例（最多 3 組；老師會知道你看過）。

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
problems/project/<id>/ 專案開發題目、solution.py、公開測試
quests/               git 練習關卡
judge/                評分程式（請勿修改；評分時一律使用 upstream 的版本）
scripts/teammate.py   隊友模擬器
meta/                 出題者的檢查，學生不用理會
```
