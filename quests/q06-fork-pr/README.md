# Quest 06：在自己的 fork 走 PR 流程（自動成就）

真實的團隊開發是 `feat → dev → main`，每一步都用 PR。這關讓你在**自己的 fork**裡走一遍。

> **最低要求**：在你自己的 fork 裡開一個 PR（例如 `feat/…` → `main`）並 merge，就能拿到成就。下面的 `dev` 是練習完整流程用的，不是必要的。

## 步驟（完整流程）

1. 在你的 fork 開一個 `dev` branch（如果還沒有）：

   ```bash
   git switch -c dev && git push -u origin dev
   ```

2. 在你做題目的 `feat/…` branch 推上去後，到**你自己的 fork**（不是老師的 repo）開 PR：base 選 `dev`，compare 選你的 `feat/…`，然後 **Merge**。
3. 再開一個 PR：base 選 `main`，compare 選 `dev`，一樣 **Merge**。

## 怎麼算過

不用另外提交。下次你對題目 repo（upstream）開評分 PR 時，系統會檢查你的 fork 裡有沒有「base 是 fork 自己、而且已經 merge」的 PR，有的話 Portal 就會亮起 **自己 fork 裡的 PR 流程** 成就。

> 對老師 repo 開的評分 PR **不會被 merge**，那不算；要在你自己的 fork 裡 merge。
