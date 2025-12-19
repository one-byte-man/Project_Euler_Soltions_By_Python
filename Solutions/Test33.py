# ab / cd < 1  so cd > ab (10 - 99) 
# denum > num
def Main():
    fractions = FractionsFinder()
    print("Curious fractions: ",fractions)
    num_denum = LowestCommonTerms(fractions)
    print(f"Numerator: {num_denum[0]} | Denomerator: {num_denum[1]}")

# Finds the product pf the "curious fractions" and returns it in its simplest form
def LowestCommonTerms(fractions):
    num = 1
    denum = 1
    for fract in fractions:
        outFract = Simplify(fract)
        num *= outFract[0]
        denum *= outFract[1]
    return Simplify([num,denum])

# Converts the given fraction(fract) to simplest
def Simplify(fract):
    for i in range(fract[0],0,-1):
        if fract[1] % i == 0 and fract[0] % i == 0:
            fract[0] //= i
            fract[1] //= i
    return fract

# Lists "curious fractions" less than 1. [[numerator,denominator],...]
def FractionsFinder():
    fractions = []
    for b in range(11,100):
        for a in range(10,b):
            if isCuriosFraction(a,b):
                fractions.append([a,b])
    return fractions

def isCuriosFraction(num,denum):
    numStr = str(num)
    denumStr = str(denum)
    if "0" in numStr or "0" in denumStr:
        return False
    realRS = num / denum
    fractionRS = DigitRemove(numStr,denumStr)
    if realRS == fractionRS:
        return True
    return False

# Removes any identical digit values that may be in the numerator and denominator
def DigitRemove(numStr,denumStr):
    nums = [0]*10
    for i in numStr:
        nums[int(i)] += 1
    for j in denumStr:
        nums[int(j)] += 1
    for a,b in enumerate(nums,0):
        if b >= 2:
            ns = numStr.strip(str(a))
            ds = denumStr.strip(str(a))
            if len(ns) == 0: ns = str(a)
            if len(ds) == 0: ds = str(a)
            return int(ns)/int(ds)

Main()