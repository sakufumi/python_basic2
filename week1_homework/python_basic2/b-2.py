# kuku_2.py

# 行数と列数を入力
rows = int(input("行数を入力してください: "))
cols = int(input("列数を入力してください: "))

# 指定されたサイズの九九表を出力
for i in range(1, rows + 1):
    for j in range(1, cols + 1):
        print(i * j, end=" ")
    print()
