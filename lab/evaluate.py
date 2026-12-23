from .features import features
from .estimators import candidates
import pandas as pd
import numpy as np


def predict(d):
    x, y, years = features(d)
    folds = []
    for yr in range(2022, 2026):
        train, test = years < yr, years == yr
        fold = pd.DataFrame(dict(actual=y[test], persistence=x.iloc[:, 0][test]))
        fold["seasonal"] = x["12"][test]
        fold["period"] = d.loc[fold.index, "month"]
        for name, model in candidates().items():
            model.fit(x[train], y[train])
            fold[name] = model.predict(x[test]).clip(min=0)
        folds.append(fold)
    return pd.concat(folds)


def scores(frame):
    out = {}
    for name in frame.select_dtypes("number").columns.drop("actual"):
        e = frame[name] - frame.actual
        out[name] = {
            "MAE": abs(e).mean(),
            "RMSE": np.sqrt((e**2).mean()),
            "bias": e.mean(),
            "p90": abs(e).quantile(0.9),
        }
    return pd.DataFrame(out).T.round(4)
