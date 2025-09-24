# beautiful_kuku.py

# 行数と列数を入力
rows = int(input("行数を入力してください: "))
cols = int(input("列数を入力してください: "))

# 九九を出力
for j in range(1, rows + 1):        # 掛けられる数
    for i in range(1, cols + 1):    # 掛ける数
        result = i * j
        # 結果は2桁まで右寄せ（3桁になったら崩れてOK）
        print(f"{i} x {j} = {result:2}", end=" | ")
    print()
