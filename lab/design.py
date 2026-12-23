import numpy as np
from .loss import cost


def optimize(history, p, ramp, levels=np.arange(600, 3001, 50)):
    demand = history[:, :, None]
    stage = cost(levels, demand, p).mean(0)
    gap = abs(levels[:, None] - levels)
    fee = np.where(gap <= ramp, 0.4 * gap, np.inf)
    value = stage[0]
    links = []
    for row in stage[1:]:
        paths = value[:, None] + fee
        links.append(paths.argmin(0))
        value = paths.min(0) + row
    path = [value.argmin()]
    for link in links[::-1]:
        path.append(link[path[-1]])
    return levels[path[::-1]]
