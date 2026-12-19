# 電影清單 API（Flask）

你要做一個簡單的「電影清單」後端：可以新增、查詢、更新、刪除電影。資料存在記憶體（一個 dict 就夠）。API 規格是老師的 Swagger 文件 Movies 區：https://teacher-tsai.github.io/SwaggerAPI/#/Movies

## 需求

`solution.py` 裡要有一個 Flask 物件 `app`，實作這四個路由：

| 方法與路徑 | 做什麼 | 成功 | 失敗 |
|---|---|---|---|
| `POST /movies` | 請求 JSON `{"title": "Inception", "year": 2010}`，新增電影 | `201`，回 `{"id": 1, "title": "Inception", "year": 2010}` | 資料不合法：`400` `{"error": "bad request"}` |
| `GET /movies/<id>` | 依 id 查詢 | `200`，回電影的 JSON | 找不到：`404` `{"error": "not found"}` |
| `PUT /movies/<id>` | 以請求 JSON 取代片名與年份 | `200`，回更新後的電影 JSON | 找不到：`404`；資料不合法：`400` |
| `DELETE /movies/<id>` | 刪除 | `204`（沒有內容） | 找不到：`404` `{"error": "not found"}` |

細節：

- `id` 從 `1` 開始，每新增一部就加 1；刪除後的 id **不會**再被使用
- 資料合法＝`title` 是非空字串，`year` 是整數（`true`／`"2010"` 都不行）；缺欄位、不是 JSON 也算不合法
- 對已刪除或不存在的 id，GET／PUT／DELETE 都回 `404`
- `PUT` 不合法時不能改到原本的資料

## 範例

```python
c = app.test_client()
r = c.post("/movies", json={"title": "Inception", "year": 2010})
r.status_code        # 201
r.get_json()         # {'id': 1, 'title': 'Inception', 'year': 2010}
c.get("/movies/1").get_json()["title"]    # 'Inception'
c.delete("/movies/1").status_code         # 204
c.get("/movies/1").status_code            # 404
```

## 之後

作業原本還要做 HTML＋JavaScript 前端來呼叫這個 API，那部分在「專案任務」。

> 只要編輯 `solution.py`，不要改 `app` 這個名稱（評分會 `import solution` 取 `app`，用 Flask 的 test client 送請求）。需要安裝 Flask：`pip install flask`。
