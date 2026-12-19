import solution as S
from check import test, eq, near, yes, no, lines, out  # noqa: F401


@test("各職業基礎攻擊力與 teammate 格式")
def _():
    eq(40, S.Warrior("a").attack())
    eq(25, S.Bowmen("a").attack())
    eq(30, S.Magician("a").attack())
    eq(50, S.Thief("a").attack())
    eq(34, S.Pirate("a").attack())
    eq("Thief : Neo", S.Thief("Neo").teammate())


@test("隊伍 BUFF：沒有重複職業就是總和")
def _():
    eq(120, S.Team([S.Warrior("w"), S.Thief("t"), S.Magician("m")]).attack())


@test("同職業多位有額外加成")
def _():
    eq(200, S.Team([S.Warrior("a"), S.Warrior("b"), S.Warrior("c")]).attack())


@test("範例排行榜")
def _():
    t1 = S.Team([S.Warrior("Leo"), S.Magician("Luna"), S.Thief("Max")])
    t2 = S.Team([S.Bowmen("Ray"), S.Pirate("Ken"), S.Warrior("Ben")])
    eq("Tier 1 team:\nMagician : Luna\nThief : Max\nWarrior : Leo\nTeam BUFF : 120\n\n"
       "Tier 2 team:\nBowmen : Ray\nPirate : Ken\nWarrior : Ben\nTeam BUFF : 99", S.rank_text([t2, t1]))
