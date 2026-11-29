import numpy as np
from k_means_centroid import kMeansCentroid

def avgDistances(members, center):
    return np.linalg.norm(members - center, axis=1).mean()

def splitInTwo(cluster,iterations):
    center = cluster.mean(axis=0)
    end1 = cluster[np.linalg.norm(cluster - center, axis=1).argmax()]
    end2 = cluster[np.linalg.norm(cluster - end1, axis=1).argmax()]
    new_labels, _ = kMeansCentroid(cluster, 2, np.array([end1, end2], dtype=np.float32), iterations)

    return new_labels

def divisiveClustering(points, k, iterations):
    clusters = [np.arange(len(points))]

    while len(clusters) < k:
        distances = [avgDistances(points[index], points[index].mean(axis=0)) if len(index) > 1 else -1 for index in clusters]
        worst = int(np.argmax(distances))

        if distances[worst] <= 0:
            break

        clusterToSplit = clusters.pop(worst)
        sub_labels = splitInTwo(points[clusterToSplit], iterations)

        clusters.append(clusterToSplit[sub_labels == 0])
        clusters.append(clusterToSplit[sub_labels == 1])

    labels = np.empty(len(points), dtype=np.int32)
    centers = np.empty((len(clusters), 2), dtype=np.float32)

    for label, cluster in enumerate(clusters):
        labels[cluster] = label
        centers[label] = points[cluster].mean(axis=0)


    return labels, centers
