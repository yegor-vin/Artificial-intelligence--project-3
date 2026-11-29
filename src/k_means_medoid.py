import numpy as np
from sklearn.metrics import pairwise_distances


def findMedoid(cluster):
    d = pairwise_distances(cluster)
    return cluster[d.sum(axis=1).argmin()]


def kMeansMedoid(pointsArr, k, centers, iterations):

    centers = centers.astype(np.float32)
    labels = None

    for _ in range(iterations):

        d = np.linalg.norm(pointsArr[:, None, :] - centers[None, :, :], axis=2)
        new_labels = d.argmin(axis=1)

        if labels is not None and np.array_equal(labels, new_labels):
            break
        labels = new_labels

        for i in range(k):
            membersInCluster = pointsArr[labels == i]
            if len(membersInCluster):
                centers[i] = findMedoid(membersInCluster)
    return labels, centers


