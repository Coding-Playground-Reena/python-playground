# Quest 01：Merge Conflict

和隊友同時改到同一行，是團隊開發最常碰到的事。這關要親手製造一次、再解掉。

## 步驟

1. **開 branch**（從最新的 `main`）

   ```bash
   git switch main && git pull
   git switch -c feat/q01-<你的名字>
   ```

2. **改第 3 行**：打開 `quests/q01-conflict/menu.txt`，把第 3 行（`Cappuccino`）改成你想要的飲料，commit，push。

   ```bash
   git commit -am "feat(menu): 我想喝別的"
   git push -u origin feat/q01-<你的名字>
   ```

3. **召喚隊友**：到你 fork 的 GitHub 頁面 → **Actions** → 左邊選 **teammate-simulator** → **Run workflow**（情境選 `conflict`）。
   alice 會在 `main` 上改同一行並 push。

4. **把 main 併進你的 branch**

   ```bash
   git fetch origin
   git merge origin/main      # 出現 CONFLICT！
   ```

5. **解衝突**：打開 `menu.txt`，你會看到

   ```
   <<<<<<< HEAD
   你的飲料
   =======
   alice 的飲料 (alice)
   >>>>>>> origin/main
   ```

   決定最後的內容（**兩邊的修改都要留下**），把 `<<<<<<<`、`=======`、`>>>>>>>` 三種標記全部刪掉。

6. **完成 merge**

   ```bash
   git add quests/q01-conflict/menu.txt
   git commit            # 用預設的 merge 訊息就好
   git push
   ```

7. **看結果**：在你自己的 fork 把這個 PR（含隊友模擬器的 `teammate-done` 標籤）merge 之後，下次對題目 repo 開評分 PR 時 **解決衝突** 成就會自動亮起；push 後 Actions 的 `git-quests` 也會檢查，本機可以跑 `python -m judge.git_check q01`。

## 檢查什麼

只看 git 歷史，不執行你的程式：有 merge commit、兩邊都改過 `menu.txt`、沒有殘留衝突標記、你和 alice 的修改都還在。

> 卡住時：`git merge --abort` 可以回到 merge 之前重來。
