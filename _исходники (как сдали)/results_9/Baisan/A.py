# Садыбакас Байсан, 9м1:
coins = [1, 3, 5, 10]
cash = [20, 50, 100, 200, 500, 1000, 2000, 5000]
price = int(input())

if price < coins[0]:
    print(0)
elif price < cash:
    print(coins)

#