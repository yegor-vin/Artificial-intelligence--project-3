# Assignment 3b – Clustering

The program clusters 40 020 points in a 2D space and compares three algorithms:

- **k-means with centroids**: the center is the mean of the cluster's points
- **k-means with medoids**: the center is the cluster point with the smallest sum of distances to the others
- **divisive clustering with centroids**: one cluster is split repeatedly with 2-means until there are k clusters

A clustering is **successful** if no cluster has an average distance of its points from its center greater than 500.

## Requirements

- Python 3.12 or newer
- numpy ≥ 2.5.5, matplotlib ≥ 3.11.2, scikit-learn ≥ 1.9.1 (listed in `pyproject.toml`)

## How to run

### Option 1: with uv (recommended)

The project includes `pyproject.toml` and `uv.lock`, so [uv](https://docs.astral.sh/uv/) installs the exact versions used.

```bash
cd Project-3
uv sync               # creates .venv and installs the dependencies
uv run src/main.py    # runs the experiment
```

### Option 2: with pip

```bash
cd Project-3
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install "numpy>=2.5.5" "matplotlib>=3.11.2" "scikit-learn>=1.9.1"
python src/main.py
```

Run `src/main.py` as a script, as shown, and not with `python -m`. The modules import each other directly (`from k_means_centroid import ...`), which works because Python adds the script's folder `src/` to the import path.

### Option 3: in PyCharm

Open the `Project-3` folder, choose the interpreter from `.venv`, and run `src/main.py`.

## What the program does

1. Generates the data: 20 unique random points in [−5000, 5000] × [−5000, 5000], then 40 000 points, each one offset by −100 to +100 in X and Y from a randomly chosen existing point. Near the border the offset interval is reduced so every point stays in the space.
2. Runs the experiment **3 times** on this dataset. In each run, for every k in **10, 15, 20, 25, 30**, it:
   - picks k random starting centers at least 500 apart (shared by both k-means versions),
   - runs k-means with centroids, k-means with medoids and divisive clustering,
   - saves a plot of each result and checks whether it is successful.
3. Prints how many of the 45 clusterings were successful and how many were not.

The data is generated without a fixed random seed, so every execution gives different data and results. One execution took about 46 s on the author's computer, including plotting. Most of the clustering time goes to the medoid version.

## Output

Plots are saved to the `results/` folder, which is created automatically. Files from a previous execution with the same names are overwritten.

```
results/
├── points-<k>--<run>.png                                 data with the k starting centers
├── k_means_centroid/clusters-centroid--<k>--<run>.png
├── k_means_medoid/clusters-medoid--<k>--<run>.png
└── divisive_clustering/divisive-clustering--<k>--<run>.png
```

In each clustering plot:

- every cluster has its own color,
- a black **×** with a number marks each cluster's center,
- a circle around each center has a radius equal to the cluster's average distance from its center; a **red dashed** circle means that cluster is over 500,
- the title shows **SUCCESS** or **FAIL**, k, and the largest average distance.

Console output:

```
Found <n> successful clusterers (average distance from points to center is less than 500)
<45 - n> unsuccessful clusterers (average distance from points to center is greater than 500)
```

## Project structure

```
Project-3/
├── pyproject.toml            project metadata and dependencies
├── uv.lock                   exact dependency versions for uv
├── README.md
├── results/                  generated plots
└── src/
    ├── main.py               data generation and the experiment loop
    ├── select_centers.py     random starting centers with a minimum distance
    ├── k_means_centroid.py   k-means with centroids
    ├── k_means_medoid.py     k-means with medoids (findMedoid)
    ├── divisive_clustering.py divisive clustering built on 2-means
    └── visualization.py      plots, average distance per cluster, success check
```

## Changing the experiment

All settings are in `src/main.py`:

| What | Where |
| --- | --- |
| Values of k | `testingK = [10, 15, 20, 25, 30]` |
| Number of runs | `for i in range(3):` (also update the count `len(testingK) * 3 * 3` in the last `print`) |
| Maximum k-means iterations | the last argument `1000` of `kMeansCentroid`, `kMeansMedoid` and `divisiveClustering` |
| Reproducible results | add `random.seed(<number>)` at the start of `main()`, and pass a seed to `np.random.default_rng(<number>)` in `src/select_centers.py` |

The minimum distance between starting centers is the `minDistance` parameter of `selectCenters` in `src/select_centers.py` (default 500). The success limit of 500 is written in `plotClusters` in `src/visualization.py`.

## Notes

- **Memory:** the medoid is computed from the full distance matrix of a cluster, which needs O(m²) memory for a cluster of m points. For a cluster of 9 000 points that matrix alone is 9 000² × 8 B ≈ 650 MB, so small k (few, large clusters) needs the most memory.
- **Documentation:** the algorithms, experiment setup, results and conclusions are described in the project documentation.
