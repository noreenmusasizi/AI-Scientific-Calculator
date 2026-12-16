import numpy as np
from collections import Counter


def calculate_mean(data):
    return float(np.mean(data))


def calculate_median(data):
    return float(np.median(data))


def calculate_mode(data):
    counts = Counter(data)
    highest_frequency = max(counts.values())

    return [
        value
        for value, count in counts.items()
        if count == highest_frequency
    ]


def calculate_variance(data):
    return float(np.var(data))


def calculate_standard_deviation(data):
    return float(np.std(data))


def calculate_range(data):
    return float(np.max(data) - np.min(data))
