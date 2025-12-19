def Main():
    seq = []
    for a in range(2,101):
        for b in range(2,101):
            seq.append(a**b)
    distinctSeq = set(seq)
    print(f"There are {len(distinctSeq)} distinct terms.")
Main()

# Bu soru C ile zor yapılır abicim