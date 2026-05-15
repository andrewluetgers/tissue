import numpy as np
import pandas as pd

from data_science_example import summarize, train_linear


def test_summarize_returns_describe():
    df = pd.DataFrame({"x": [1, 2, 3, 4]})
    out = summarize(df)
    assert "mean" in out.index
    assert out.loc["mean", "x"] == 2.5


def test_train_linear_recovers_slope():
    rng = np.random.default_rng(0)
    x = rng.normal(size=500)
    y = 3.0 * x + 1.0
    model, r2 = train_linear(x, y)
    assert abs(model.coef_[0] - 3.0) < 1e-6
    assert r2 > 0.999
