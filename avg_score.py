TOTAL = 120
under70 = 0

while True:
    remain_avg = (TOTAL * 90 - under70 * 70) / (TOTAL - under70)
    if remain_avg > 100:
        print(under70, remain_avg)
        break
    # print(under70, remain_avg)
    under70 += 1