import solution as S
from check import test, eq, near, yes, no, lines, out  # noqa: F401


def add(c, title="Inception", year=2010):
    return c.post("/movies", json={"title": title, "year": year})


@test("新增後回 201 與完整的電影資料")
def _():
    c = S.app.test_client()
    r = add(c)
    eq(201, r.status_code)
    j = r.get_json()
    eq("Inception", j["title"])
    eq(2010, j["year"])
    yes(isinstance(j["id"], int), "id 要是整數")


@test("查得到剛新增的電影，查不到的 id 回 404")
def _():
    c = S.app.test_client()
    mid = add(c, "Interstellar", 2014).get_json()["id"]
    r = c.get(f"/movies/{mid}")
    eq(200, r.status_code)
    eq("Interstellar", r.get_json()["title"])
    r = c.get("/movies/999999")
    eq(404, r.status_code)
    eq({"error": "not found"}, r.get_json())


@test("更新與刪除")
def _():
    c = S.app.test_client()
    mid = add(c).get_json()["id"]
    r = c.put(f"/movies/{mid}", json={"title": "Tenet", "year": 2020})
    eq(200, r.status_code)
    eq({"id": mid, "title": "Tenet", "year": 2020}, r.get_json())
    eq(204, c.delete(f"/movies/{mid}").status_code)
    eq(404, c.get(f"/movies/{mid}").status_code)
