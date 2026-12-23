from .dataset import load
import pandas as pd


def audit():
    d = load()
    report = {
        "rows": len(d),
        "columns": list(d),
        "summary": d.describe().round(4).to_dict(),
    }

    assert (
        list(pd.period_range("2014-01", "2025-12", freq="M").astype(str))
        == d.month.tolist()
    )
    report["annual_vessels"] = d.groupby(d.month.str[:4]).vessels.sum().to_dict()

    return report
