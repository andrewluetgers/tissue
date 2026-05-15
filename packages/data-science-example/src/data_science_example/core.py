from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression


def summarize(df: pd.DataFrame) -> pd.DataFrame:
    return df.describe()


def train_linear(
    x: np.ndarray, y: np.ndarray
) -> tuple[LinearRegression, float]:
    x = np.asarray(x).reshape(-1, 1) if x.ndim == 1 else np.asarray(x)
    model = LinearRegression().fit(x, y)
    score = float(model.score(x, y))
    return model, score
