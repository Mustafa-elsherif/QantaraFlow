import numpy as np


def cost(q, demand, penalty):
    return np.maximum(q - demand, 0) + penalty * np.maximum(demand - q, 0)


def score(q, y, p):
    return float(cost(q, y, p).sum() + 0.4 * np.abs(np.diff(q)).sum())
