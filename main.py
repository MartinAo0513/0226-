import random

def guess_number_game():
    # 電腦隨機選一個 1 到 100 之間的數字
    target_number = random.randint(1, 100)
    attempts = 0
    
    print("🎮 歡迎來到【猜數字大挑戰】！")
    print("我已經想好了一個 1 到 100 之間的數字，你猜是多少？")

    while True:
        try:
            # 取得玩家輸入
            guess = int(input("\n請輸入你猜的數字："))
            attempts += 1

            # 判斷大小
            if guess < target_number:
                print("💡 太小了！再大一點點。")
            elif guess > target_number:
                print("💡 太大了！再小一點點。")
            else:
                print(f"🎉 恭喜你！你只花了 {attempts} 次就猜中了！答案就是 {target_number}。")
                break
        except ValueError:
            print("❌ 哎呀！請輸入「數字」喔。")

if __name__ == "__main__":
    guess_number_game()