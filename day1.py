from collections import Counter
import math

with open("day1.txt", 'r') as f:
    numbers = [int(number) for number in f]

## Most common
# Step 1: Get top 3 numbers with frequencies
print(numbers[0])
numberCounter = Counter(numbers)
numberCounterByFrequency = sorted(numberCounter.items(), key = lambda x: x[1], reverse = True)
topThreeNumbersWithFrequencies = numberCounterByFrequency[:3]

# Step 2: Extract numbers and get product
topThreeNumbers = [x[0] for x in topThreeNumbersWithFrequencies]
print(math.prod(topThreeNumbers))

## Least common - copy pasta with reverse = False
print(numbers[0])
numberCounter = Counter(numbers)
numberCounterByFrequency = sorted(numberCounter.items(), key = lambda x: x[1], reverse = False)
topThreeNumbersWithFrequencies = numberCounterByFrequency[:3]

# Step 2: Extract numbers and get product
topThreeNumbers = [x[0] for x in topThreeNumbersWithFrequencies]
print(math.prod(topThreeNumbers))
