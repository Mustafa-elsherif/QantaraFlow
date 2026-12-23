from . import DATA
from hashlib import sha256
import pandas as pd


def load():
    p = DATA / "canal.csv"
    if (
        sha256(p.read_bytes()).hexdigest()
        != "89c046aa785ff4f280b5693d2cd48f088c205f1681dd69866a058da239c030c4"
    ):
        raise ValueError("Unexpected dataset version")
    d = pd.read_csv(p)
    if d.isna().any().any() or d.duplicated(["month"]).any():
        raise ValueError("Missing cells or duplicate keys")
    return d
