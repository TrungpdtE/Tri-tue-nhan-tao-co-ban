"""Small ML algorithms from scratch: k-NN, linear regression, K-Means."""

import math
import random


def euclidean(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def knn_predict(data, point, k=3):
    neighbors = sorted(data, key=lambda item: euclidean(item[0], point))[:k]
    votes = {}
    for _, label in neighbors:
        votes[label] = votes.get(label, 0) + 1
    return max(votes, key=votes.get)


def linear_regression_fit(points):
    n = len(points)
    sum_x = sum(x for x, _ in points)
    sum_y = sum(y for _, y in points)
    sum_xx = sum(x * x for x, _ in points)
    sum_xy = sum(x * y for x, y in points)
    slope = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x * sum_x)
    intercept = (sum_y - slope * sum_x) / n
    return slope, intercept


def k_means(points, k=2, iterations=10):
    centers = random.sample(points, k)
    for _ in range(iterations):
        clusters = {i: [] for i in range(k)}
        for point in points:
            index = min(range(k), key=lambda i: euclidean(point, centers[i]))
            clusters[index].append(point)
        for i in range(k):
            if clusters[i]:
                centers[i] = tuple(sum(p[d] for p in clusters[i]) / len(clusters[i]) for d in range(len(points[0])))
    return centers, clusters


if __name__ == "__main__":
    training = [((1, 1), "A"), ((1, 2), "A"), ((5, 5), "B"), ((6, 5), "B")]
    print("k-NN:", knn_predict(training, (2, 2), k=3))

    line_points = [(1, 2), (2, 4), (3, 5), (4, 8)]
    print("Linear regression y = ax + b:", linear_regression_fit(line_points))

    random.seed(2)
    points = [(1, 1), (1, 2), (5, 5), (6, 5), (5, 6)]
    print("K-Means:", k_means(points, k=2))
