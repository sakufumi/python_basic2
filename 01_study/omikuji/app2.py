
import random

# おみくじの種類とそれぞれの出る確率（%）
omikuji = {
    "大吉": 5,    # 5%
    "中吉": 10,   # 10%
    "吉": 35,     # 35%
    "凶": 30,     # 30%
    "大凶": 20    # 20%
}

# 1〜100のランダムな数を取得
rand = random.randint(1, 100)

# 確率の合計を保持し、どのおみくじかを判定する
total = 0

# # おみくじを1つずつ確認し、ランダムな数が範囲に入っているかをチェック
for fortune, chance in omikuji.items():
    total += chance
    if rand <= total:
        print(f"あなたの運勢は {fortune} です")
        break
