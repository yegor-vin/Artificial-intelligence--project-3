import math
import numpy as np



def kMeansCentroid(pointsArr, k, centers, iterations):

    centers = centers.astype(np.float32)
    labels = None

    for _ in range(iterations):

        d = np.linalg.norm(pointsArr[:, None, :] - centers[None, :, :], axis=2)
        new_labels = d.argmin(axis=1)

        if labels is not None and np.array_equal(labels, new_labels):
            print("------")
            break
        labels = new_labels

        for i in range(k):
            membersInCluster = pointsArr[labels == i]

            if len(membersInCluster):
                centers[i] = membersInCluster.mean(axis=0)

    return labels, centers









