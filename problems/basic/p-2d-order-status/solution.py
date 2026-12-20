# TODO: 在這裡開始寫你的程式
order_status = [False] * 5
count = 0
for i in range(3):
    index = int(input(f"Please enter the ID of customer {i+1} who ordered (1~5):"))
    if 1 <= index <= 5:
        order_status[index - 1] = True
        count += 1

print(f"Final order status: {order_status}")
print(f"Total customers who ordered: {count}") 