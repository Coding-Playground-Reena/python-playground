votes = []
while True:
    line = input().strip()
    if line == "end":
        break
    name, burger = line.split()
    votes.append((name, burger))

by_burger = {}
for name, burger in votes:
    by_burger.setdefault(burger, set()).add(name)

print("Burger:")
print(sorted(by_burger))
top = max(len(v) for v in by_burger.values())
tops = sorted(b for b in by_burger if len(by_burger[b]) == top)
print("Popular:")
for burger in tops:
    print(burger, top)
    print(sorted(by_burger[burger]))

fans = set()
for burger in tops:
    fans |= by_burger[burger]
also = {}
for name, burger in votes:
    if name in fans and burger not in tops:
        also.setdefault(burger, set()).add(name)
print("Recommend:")
if also:
    best = max(len(v) for v in also.values())
    print(sorted(b for b in also if len(also[b]) == best))
else:
    print("None")

others = [b for b in by_burger if b not in tops]
print("Unpopular:")
if others:
    low = min(len(by_burger[b]) for b in others)
    for burger in sorted(others):
        if len(by_burger[burger]) == low:
            print(burger, low)
            print(sorted(by_burger[burger]))
else:
    print("None")
