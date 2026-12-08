import random
import sys

while 1:
    print("希望難易度の数値を入力してください: 1. 易, 2. 普通, 3. 難")
    level = input()
    try:
        match int(level):
            case 1:
                print("1 から 10 までの数字を当ててください。")
                targetNumber = random.randint(1, 10)
                break
            case 2:
                print("1 から 100 までの数字を当ててください。")
                targetNumber = random.randint(1, 100)
                break
            case 3:
                print("1 から 1000 までの数字を当ててください。")
                targetNumber = random.randint(1, 1000)
                break
            case _:
                print("1 から 3 までの数値を入力してください。")
                continue
    except ValueError:
        print("1 から 3 までの数値を入力してください。")

counter = 1
while 1:
    print("入力してください: ", end="")
    userNumber = input()
    try:
        diff = abs(targetNumber - int(userNumber))
        if diff == 0:
            print("正解(", targetNumber, ")を", counter, "回で当てました")
            result = f"正解( {targetNumber} )を{counter}回で当てました"
            break
        elif diff <= 10:
            if int(userNumber) > targetNumber:
                print("少し大きい数字です")
            else:
                print("少し小さい数字です")
        else:
            if int(userNumber) > targetNumber:
                print("かなり大きい数字です")
            else:
                print("かなり小さい数字です")
    except ValueError:
        print("整数を入力してください")
    counter += 1
    if counter > 10:
        print("GAME OVER!!!")
        sys.exit()

with open("history.txt", "a") as f:
    f.write(result + "\n")
