# Quest 00：第一次 Push

不管你從哪一章開始做題目，都先做這一關：把「fork → clone → 開 branch → commit → push」走一遍，確認你的環境都通了。
這一關**不需要寫任何程式**，也跟題目無關。

## 步驟

1. **Fork**：在題目 repo 頁面按右上角 **Fork**（取消勾選「Copy the `main` branch only」）。
2. **啟用 Actions**：到你 fork 的 **Actions** 分頁，按 **I understand my workflows, go ahead and enable them**。
3. **clone 到本機**

   ```bash
   git clone git@github.com:<你的帳號>/python-playground.git
   cd python-playground
   ```

4. **開 branch**（不要直接在 `main` 上改）

   ```bash
   git switch -c feat/q00-<你的名字>
   ```

5. **改檔案**：打開 `quests/q00-first-pr/hello.txt`，在下面一行寫上你的名字和今天的日期。
6. **commit 並 push**

   ```bash
   git add quests/q00-first-pr/hello.txt
   git commit -m "chore: 第一次 push"
   git push -u origin feat/q00-<你的名字>
   ```

7. 到你 fork 的 **Actions** 分頁，確認有一筆 `ci` 跑完了（綠燈）。
8. **拿到成就**：之後你照平常對題目 repo 開評分 PR（head 是這個 branch），Portal「練習」分頁的 **第一次 Push** 成就就會自動亮起，不用另外提交。想現在就確認的話，也可以到題目 repo 的 **Issues** → **New issue** → 「提交 Git 關卡」，關卡選 `q00`，貼上 fork 網址與 branch 名稱（選用）。

## 檢查什麼

只看 git 歷史：你的 branch 上有自己的 commit、只改了 `hello.txt`、而且寫了內容。

> 卡住時：`git status` 看現在的狀態；`git log --oneline` 看你做過哪些 commit。
