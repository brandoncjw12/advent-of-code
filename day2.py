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

## Part 2: Convert string to numbers, sort, then calculate distance again
with open("day2.txt", "r") as f:
    input = f.read()

print(input)
dictionaryOfValues = {"r" : 0, "o" : 1, "y" : 2, "g" : 3, "b": 4, "v" : 5}

def convertToNumbers(stringInput):
    newStringArray = []
    for i in stringInput:
        newStringArray.append(str(dictionaryOfValues[i]))
    
    newString = "".join(newStringArray)
    return newString

# Array of numbers, needs to be 0 > 5 > 4 > 3 > 2 > 1
sortedValueString = sorted(convertToNumbers(input), key = lambda x: (6 - int(x)) % 6)

def calculateDistance(old, new):
    if old == new:
        return 6
    return (new - old) % 6

# Same as above but no need to convert char -> value
def calculateTotalDistance(stringInput):
    startingValue = 0
    totalDistance = 0
    for newValue in stringInput:
        newValueInt = int(newValue)
        print(calculateDistance(startingValue, newValueInt))
        totalDistance += calculateDistance(startingValue, newValueInt)
        startingValue = newValueInt
    return totalDistance

print(calculateTotalDistance(sortedValueString))