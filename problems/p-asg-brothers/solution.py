def walk(commands):
    x, y = 0, 0
    dx, dy = 0, 1
    path = [(0, 0)]
    for c in commands:
        if c == "B":
            x, y = x - dx, y - dy
            path.append((x, y))
        elif c == "R":
            dx, dy = -dy, dx
    return (x, y), path


a = input().strip()
b = input().strip()
(wx, wy), wpath = walk(a)
(px, py), ppath = walk(b)
print(f"Will is at ({wx},{wy}).")
print(f"Peter is at ({px},{py}).")
print(f"Will's path: {wpath}")
print(f"Peter's path: {ppath}")
print(f"Will's distance from origin: {abs(wx) + abs(wy)}")
print(f"Peter's distance from origin: {abs(px) + abs(py)}")
