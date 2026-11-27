import random
import numpy as np
from k_means_centroid import kMeansCentroid
from visualization import plotPoints, plotClusters
from select_centers import selectCenters
from k_means_medoid import kMeansMedoid


def main():
    points = []

    for i in range(20):
        newPoint = tuple(random.choices(range(-5000, 5001),k=2))
        while True:
            if newPoint in points:
                newPoint = tuple(random.choices(range(-5000, 5001), k=2))
            else:
                break
        points.append(newPoint)

    initialPoints = [point for point in points]

    for i in range(40000):
        randPointIndex = random.randint(0, len(points) - 1)
        x, y = points[randPointIndex]
        x_offset = random.randint(-100, 100)
        y_offset = random.randint(-100, 100)

        if not -5000 <= x + x_offset <= 5000:
            x_offset_floor = max(-100, -5000 - x)
            x_offset_ceil = min(100, 5000 - x)
            x_offset = random.randint(x_offset_floor, x_offset_ceil)

        if not -5000 <= y + y_offset <= 5000:
            y_offset_floor = max(-100, -5000 - y)
            y_offset_ceil = min(100, 5000 - y)
            y_offset = random.randint(y_offset_floor, y_offset_ceil)

        points.append((x + x_offset, y + y_offset))

    npPoints = np.array(points, dtype=np.int32)

    testingK = [10, 15, 20, 25, 30]

    for k in testingK:
        centers = selectCenters(npPoints, k)

        plotPoints(npPoints, initialPoints, f"../results/points-{k}")

        labelsCentroid, centersCentroid =  kMeansCentroid(npPoints, k, centers, 1000)

        success = plotClusters(npPoints, labelsCentroid, centersCentroid, "k-means (centroid)", f"../results/suclusters-centroid--{k}")

        labelsMedoid, centersMedoid =  kMeansMedoid(npPoints, k, centers, 1000)

        success = plotClusters(npPoints, labelsMedoid, centersMedoid, "k-means (medoid)", f"../results/suclusters-medoid--{k}")







main()