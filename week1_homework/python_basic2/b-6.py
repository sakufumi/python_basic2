
import random

def main():
    n = int(input("サイコロの面の数は?: "))
    m = int(input("何回振りますか?: "))

    results = []
    for _ in range(m):
        roll = random.randint(1, n)
        results.append(roll)

    print(results)
    print("以上")

if __name__ == "__main__":
    main()

    サイコロの面の数は?: 8
何回振りますか?: 20
[6, 6, 8, 5, 1, 6, 4, 4, 3, 4, 7, 5, 7, 1, 4, 2, 5, 7, 1, 7]
以上





