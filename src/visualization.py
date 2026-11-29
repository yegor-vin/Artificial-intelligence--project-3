import os

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle


def averageDistances(pts, labels, centers):
    k = len(centers)
    avg = np.zeros(k)
    for i in range(k):
        members = pts[labels == i]
        if len(members):
            avg[i] = np.linalg.norm(members - centers[i], axis=1).mean()
    return avg


def clusterColors(k):
    if k <= 10:
        return plt.get_cmap("tab10")(np.arange(k))
    if k <= 20:
        order = np.r_[np.arange(0, 20, 2), np.arange(1, 20, 2)]
        return plt.get_cmap("tab20")(order[:k])
    return plt.get_cmap("hsv")(np.linspace(0, 1, k, endpoint=False))


def plotClusters(pts, labels, centers, title="", filename=None, show=False):

    centers = np.asarray(centers, dtype=np.float64)
    k = len(centers)
    avg = averageDistances(pts, labels, centers)
    success = bool(np.all(avg <= 500))
    colors = clusterColors(k)

    fig, ax = plt.subplots(figsize=(10, 10))

    ax.scatter(pts[:, 0], pts[:, 1], c=colors[labels], s=1, linewidths=0)

    for i, (cx, cy) in enumerate(centers):
        ax.scatter(cx, cy, c="black", marker="x", s=80, linewidths=2)
        ax.annotate(str(i), (cx, cy), xytext=(6, 6), textcoords="offset points",
                    fontsize=10, fontweight="bold",
                    bbox=dict(boxstyle="round,pad=0.2", fc="white", alpha=0.7))
        bad = avg[i] > 500
        ax.add_patch(Circle((cx, cy), avg[i], fill=False,
                            edgecolor="red" if bad else "black",
                            linestyle="--" if bad else "-",
                            linewidth=1.5 if bad else 0.8))

    ax.set_xlim(-5000, 5000)
    ax.set_ylim(-5000, 5000)
    ax.set_aspect("equal")
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.grid(True, linewidth=0.3, alpha=0.5)

    status = "SUCCESS" if success else "FAIL"
    ax.set_title(f"{title}\n{status} | k = {k} | max avg distance = {avg.max():.1f}",
                 color="green" if success else "red")

    fig.tight_layout()
    if filename:
        folder = os.path.dirname(filename)
        if folder:
            os.makedirs(folder, exist_ok=True)
        fig.savefig(filename, dpi=150)
    if show:
        plt.show()
    plt.close(fig)

    return success


def plotPoints(pts, initialPoints=None, filename=None, show=False):
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.scatter(pts[:, 0], pts[:, 1], s=1, c="steelblue", linewidths=0)
    if initialPoints is not None:
        ip = np.asarray(initialPoints)
        ax.scatter(ip[:, 0], ip[:, 1], s=40, c="red", marker="o", label=f"starting centers (k = {len(ip)})")
        ax.legend(loc="upper right")
    ax.set_xlim(-5000, 5000)
    ax.set_ylim(-5000, 5000)
    ax.set_aspect("equal")
    ax.set_title(f"Generated points (n = {len(pts)})" + (f" | k = {len(initialPoints)}" if initialPoints is not None else ""))
    ax.grid(True, linewidth=0.3, alpha=0.5)
    fig.tight_layout()
    if filename:
        folder = os.path.dirname(filename)
        if folder:
            os.makedirs(folder, exist_ok=True)
        fig.savefig(filename, dpi=150)
    if show:
        plt.show()
    plt.close(fig)