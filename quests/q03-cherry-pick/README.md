# Quest 03：Cherry-pick（選修挑戰）

`cherry-pick` 讓你只挑某一個 commit 搬到別的 branch，不用把整條 branch 都 merge 進來。
這一關：從 3 個 commit 裡**只挑「add bread」那一個**。

## 步驟

1. 在你的 fork（已 clone、在 `main`）執行：

   ```bash
   python quests/q03-cherry-pick/setup.py
   ```

   會建立 `q03-source` branch，上面有 3 個 commit：`add apples`、`add bread`、`add coffee`。
2. 開你的作答 branch（從 `main` 開，不是從 `q03-source`）：

   ```bash
   git switch -c feat/q03-<你的名字> main
   ```

3. 找出 `add bread` 的 commit，只把它搬過來：

   ```bash
   git log q03-source --oneline        # 找到 "q03: add bread" 前面的雜湊
   git cherry-pick <那個雜湊>
   ```

4. 把兩個 branch 都推上去：

   ```bash
   git push -u origin q03-source feat/q03-<你的名字>
   ```

5. 到題目 repo 的 **Issues** → **New issue** → 「提交 Git 關卡」，關卡選 `q03`，貼上 fork 網址與作答 branch 名稱。

## 檢查什麼

- 你的 branch 有 `bread.txt`，而且是 cherry-pick 過來的那個 commit。
- 沒有 `apples.txt`、`coffee.txt`（不能整條 merge 進來）。
- 你的 fork 有 `q03-source` branch（檢查要拿它對照）。

> 卡住時：`git status`；搬錯了可以 `git reset --hard main` 重來。
