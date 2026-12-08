import random

targetNumber = random.randint(1, 100)
print("1 から 100 までの数字を当ててください。")
print("入力してください: ", end="")
userNumber = input()
counter = 1

while 1:
    if int(userNumber) > targetNumber:
        print("もっと小さい数字です")
    if int(userNumber) < targetNumber:
        print("もっと大きい数字です")
    if targetNumber == int(userNumber):
        print("正解!", counter, "回で当てました")
        break
    print("入力してください: ", end="")
    userNumber = input()
    counter += 1
