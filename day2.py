## Part 1
with open("day2.txt", "r") as f:
    input = f.read()

print(input)
dictionaryOfValues = {"r" : 0, "o" : 1, "y" : 2, "g" : 3, "b": 4, "v" : 5}

def calculateDistance(old, new):
    if old == new:
        return 6
    return (new - old) % 6

def calculateTotalDistance(stringInput):
    startingValue = 0
    totalDistance = 0
    for i in range(len(stringInput)):
        newChar = stringInput[i]
        newValue = dictionaryOfValues[newChar]
        print(calculateDistance(startingValue, newValue))
        totalDistance += calculateDistance(startingValue, newValue)
        startingValue = newValue
    return totalDistance

print(calculateTotalDistance(input))

