import numpy as np

def selectCenters(points, k, minDistance=500, maxAttempts=50000):
    rng = np.random.default_rng()
    centers = []

    attempts = 0
    while len(centers) < k:
        attempts += 1
        if attempts > maxAttempts:
            raise ValueError(f"Could not find {k} centers at least {minDistance} apart")

        candidate = points[rng.integers(len(points))]

        if all(np.linalg.norm(candidate - c) >= minDistance for c in centers):
            centers.append(candidate)

    return np.array(centers, dtype=np.float32)
