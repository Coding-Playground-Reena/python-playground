# Quest 05：Squash（選修挑戰）

做事的過程會留下很多零碎的 commit。合併前把它們**壓成一個**，歷史會乾淨很多。
這一關：把 4 個小 commit 壓成 1 個。

## 步驟

1. 在你的 fork（已 clone、在 `main`）執行：

   ```bash
   python quests/q05-squash/setup.py
   ```

   會建立 `q05-start` branch，上面有 4 個 commit（`todo 1`～`todo 4`）。
2. 開你的作答 branch（從 `main` 開）：

   ```bash
   git switch -c feat/q05-<你的名字> main
   ```

3. 用 squash 把 `q05-start` 的內容併成**一個** commit：

   ```bash
   git merge --squash q05-start
   git commit -m "feat: 待辦清單"
   ```

   （也可以用 `git rebase -i` 把 4 個 commit 壓成 1 個，結果一樣就行。）
4. 把兩個 branch 都推上去：

   ```bash
   git push -u origin q05-start feat/q05-<你的名字>
   ```

5. 到題目 repo 的 **Issues** → **New issue** → 「提交 Git 關卡」，關卡選 `q05`，貼上 fork 網址與作答 branch 名稱。

## 檢查什麼

- 你的 branch 比 `main` 剛好多 **1 個** commit（不是 merge commit）。
- `todo.txt` 的最終內容跟 `q05-start` 一樣（4 件事都在）。
- 你的 fork 有 `q05-start` branch。

> 卡住時：`git log --oneline main..HEAD` 看你現在有幾個 commit。
