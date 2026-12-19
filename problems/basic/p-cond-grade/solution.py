score = int(input("Please Input your score: "))
if score < 0 or score > 100:
    print("Input Error!")
elif score >= 90:
    print("Level A")
elif score >= 80:
    print("Level B")
elif score >= 70:
    print("Level C")
elif score >= 60:
    print("Level D")
else:
    print("Level E")
