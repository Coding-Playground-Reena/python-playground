# Quest 04：Revert（自動成就）

`git revert` 用「再做一個反向的 commit」撤銷之前的 commit，歷史不會被改掉——這是在共用 branch 上收拾錯誤最安全的方法。

## 步驟

1. 在你做題目的 branch 上（不是 `main`），先做一個「做錯了」的 commit，例如亂改一行再 commit。
2. 找到那個 commit 的雜湊：

   ```bash
   git log --oneline
   ```

3. 撤銷它：

   ```bash
   git revert <那個雜湊>      # 編輯器跳出來時，直接存檔離開（用預設訊息）
   ```

4. `git push`，然後照平常對題目 repo（upstream）開評分 PR。

## 怎麼算過

不用另外提交。評分時，系統會看你這個 PR 的 commit 訊息裡有沒有 git 自動產生的 `This reverts commit …`，有的話 Portal 的「練習」分頁就會亮起 **Revert** 成就。

> 注意：訊息要保留預設的 `Revert "…"` / `This reverts commit …`，不要整段刪掉。
