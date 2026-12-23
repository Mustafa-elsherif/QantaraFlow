import pandas as pd
import numpy as np


def features(d):
    dates = pd.to_datetime(d.month)
    y = d.vessels
    x = pd.DataFrame({str(lag): y.shift(lag) for lag in [1, 2, 3, 6, 12]})
    x["previous_size"] = d.net_thousand.shift() / y.shift()
    x["days"] = dates.dt.days_in_month
    x["sin"] = np.sin(2 * np.pi * dates.dt.month / 12)
    x["cos"] = np.cos(2 * np.pi * dates.dt.month / 12)
    return x.iloc[12:], y.iloc[12:], dates.dt.year.iloc[12:]
