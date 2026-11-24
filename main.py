import random


def main():
    initialPoints = []


    for i in range(20):
        newPoint = tuple(random.choices(range(-5000, 5001),k=2))
        while True:
            if newPoint in initialPoints:
                newPoint = tuple(random.choices(range(-5000, 5001), k=2))
            else:
                break
        print(newPoint)
        initialPoints.append(newPoint)


main()