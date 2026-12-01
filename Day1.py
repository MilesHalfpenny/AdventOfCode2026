
with open("Day1Data.txt","r") as dataFile:
    countDict = {}
    for line in dataFile:
        line = line.strip()
        line = int(line)
        if line in countDict:
            countDict.update({line : countDict[line]+1})
        else:
            countDict.update({line : 1})


low = 0
mid = 0
high = 0
for line in countDict.keys():
    if low == 0 or countDict[line] > countDict[low]:
        if mid == 0 or countDict[line] > countDict[mid]:
            if high == 0 or countDict[line] > countDict[high]:
                low = mid
                mid = high
                high = line
            else:
                low = mid
                mid = line
        else:
            low = line


lowL = 0
midL = 0
highL = 0
for line in countDict.keys():
    if lowL == 0 or countDict[line] < countDict[lowL]:
        if midL == 0 or countDict[line] < countDict[midL]:
            if highL == 0 or countDict[line] < countDict[highL]:
                lowL = midL
                midL = highL
                highL = line
            else:
                lowL = midL
                midL = line
        else:
            low = line

print("Part 1:")
print(low, mid, high)
print(low*mid*high)
print("Part 2:")
print(lowL, midL, highL)
print(lowL*midL*highL)
