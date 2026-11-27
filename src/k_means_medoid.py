import numpy as np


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
                totalDists = np.empty(len(membersInCluster), dtype=np.float32)
                for start in range(0, len(membersInCluster), 1000):
                    block = membersInCluster[start: start + 1000]
                    distances = np.linalg.norm(block[:,None,:] - membersInCluster[None, :, :], axis=2)
                    totalDists[start: start + 1000] = distances.sum(axis=1)
                centers[i] = membersInCluster[totalDists.argmin(axis=0)]
    return labels, centers


