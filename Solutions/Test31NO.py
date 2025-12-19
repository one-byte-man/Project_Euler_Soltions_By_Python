# Problem 31
# Tam olarak Ben tarafından çözülmedi..!!
# BURADAKİ çözüm Anlaşılmadı..!!!
# 1a + 2b + 5c + 10d + 20e + 50f + 100g = 200

def Main():
    coins = [1,2,5,10,20,50,100,200]
    target = 200
    print(CountWays(target,coins))

def CountWays(target,coins):
    dp = [0]*(target + 1)
    dp[0] = 1

    for coin in coins:
        for i in range(coin, target + 1):
            dp[i] += dp[i-coin]

    return dp[target] 

Main()