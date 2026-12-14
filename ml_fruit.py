import math
train = [
    ((150, 7.0), "apple"),
    ((120, 4.0), "banana"),
    ((140, 4.5), "banana"),
    ((170, 7.5), "apple")
]
def predict(item):
    nearest = min(train, key=lambda example: math.dist(example[0], item))
    return nearest[1]
test = [
    ((160, 7.2), "apple"),
    ((115, 3.9), "banana"),
    ((135, 4.1), "banana")
]
correct = 0
for features, real in test:
    guess = predict(features)
    print("Predicted:", guess, "Actual:", real)
    if guess == real:
        correct += 1
accuracy = correct / len(test) * 100
print("Accuracy:", accuracy, "%")