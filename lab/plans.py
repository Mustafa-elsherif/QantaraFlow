from .design import optimize
from .loss import score
import numpy as np


def plans(d):
    for i, year in enumerate([2025, 2024, 2023, 2022]):
        values = d.vessels.values.reshape(-1, 12)
        t = year - 2014
        y = values[t]
        for j, p in enumerate([2, 4, 8]):
            for k, ramp in enumerate([50, 150, 400]):
                for l, lookback in enumerate([3, 1, 5]):
                    history = values[t - lookback : t]
                    q = optimize(history, p, ramp)
                    fixed = optimize(history, p, 0)
                    rows = [
                        [str(m + 1), a, b, c, max(0, a - b)]
                        for m, (a, b, c) in enumerate(zip(y, q, fixed))
                    ]
                    yield (
                        [i, j, k, l],
                        dict(
                            kpi=[
                                sum(y),
                                sum(q),
                                round(score(q, y, p)),
                                round(score(fixed, y, p)),
                            ],
                            rows=rows,
                            plot=[r[:3] for r in rows],
                            details={
                                "shortfall": np.maximum(y - q, 0).sum(),
                                "fixed": fixed[0],
                            },
                        ),
                    )
