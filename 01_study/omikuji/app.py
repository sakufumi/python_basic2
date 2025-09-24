
from unittest import result


[ ] 結果リストからランダムに1つの値を出力する
    [ ] 結果リストをまとめて定義する
    [ ] 複数要素からランダムに1つの値を取得する
    [ ] 取得した値を出力する

f"""
import random
omikuji = ["大吉","吉","凶","大凶"]
# omikujiリストから大吉を取得してPrint()

  import random
  
- omikuji = ["大吉", "吉", "凶"]  # 結果リストをまとめて定義する
+ omikuji = ["大吉", "吉", "凶", "中吉"]  # <--- ここに追加
  
- idx = random.randint(0, 2)
+ idx = random.randint(0, len(omikuji) - 1)  # <--- 最大値はリストの長さで変わる！
  
  print(f"今日の運勢は... {omikuji[idx]}")
