import math
import numpy as np



def kMeansCentroid(pointsArr, k, centers):

    labels = np.empty(len(pointsArr), dtype=np.int32)

    for i, center in enumerate(centers):
        print(i)
        index = np.where(pointsArr == center)
        labels[index] = i


    for i, point in enumerate(pointsArr):
        if point in centers:
            continue


        distances = {math.sqrt((point[0] - center[0])**2 + (point[1] + center[1])**2): i for i, center in enumerate(centers)}
        nearestCenter = min(distances)
        labels[i] = distances[nearestCenter]










