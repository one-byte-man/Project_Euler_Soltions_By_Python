ones = ['','one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine','ten'
            ,'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen',]
tens = ['','', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety']
# hundred = 7 and = 3
total = ""
for i in range(1,1000):
    if i < 100:
        if i < 20:
            total += ones[i]
        else:
            total += tens[int(str(i)[0])] + ones[int(str(i)[1])]
    elif i >= 100 and i < 1000:
        total += ones[int(str(i)[0])] + "hundred"
        x = i % 100
        if x < 20 and x != 0:
            total += "and" + ones[x]
        elif x >= 20 and x != 0:
            total += "and" + tens[int(str(x)[0])] + ones[int(str(x)[1])]
total += "onethousand"
print(len(total))




