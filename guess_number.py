# guess_number.py
import random

def main():
    print("🎉 欢迎来到猜数字游戏！")
    print("我已经想好了一个 1 到 100 之间的数字。")

    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("请输入你的猜测: "))
            attempts += 1

            if guess < secret_number:
                print("太小了！再试试看。")
            elif guess > secret_number:
                print("太大了！再试试看。")
            else:
                print(f"🎉 恭喜你！答对了！答案是 {secret_number}。")
                print(f"你一共猜了 {attempts} 次。")
                break
        except ValueError:
            print("请输入一个有效的数字！")

if __name__ == "__main__":
    main()
