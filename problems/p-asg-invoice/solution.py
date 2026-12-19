HEAD = ["09505831", "54219897", "17469638"]


def prize(inv):
    num = inv[1:]
    if inv[0].islower():
        num = num
    if num == "21981893":
        return 10000000
    if num == "39597522":
        return 2000000
    if num in HEAD:
        return 200000
    for k, money in [(7, 40000), (6, 10000), (5, 4000), (4, 1000), (3, 200)]:
        if any(num[-k:] == h[-k:] for h in HEAD):
            return money
    return 0


n = int(input())
total = 0
for _ in range(n):
    total += prize(input().strip())
print(total)
