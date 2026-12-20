# TODO: 在這裡開始寫你的程式
order = [False, False, False, False, False]
count = 0
for i in range(3):
    index = int(input())
    order[index - 1] = True
    count += 1

print(f"Final order status: {order}")
print(f"Total customers who ordered: {count}") 