from __future__ import annotations

import numpy as np
import pandas as pd

from .core import summarize, train_linear


def main() -> None:
    rng = np.random.default_rng(0)
    n = 200
    x = rng.normal(size=n)
    y = 2.0 * x + 1.0 + rng.normal(scale=0.5, size=n)

    df = pd.DataFrame({"x": x, "y": y})
    print("Summary:")
    print(summarize(df))

    model, r2 = train_linear(x, y)
    print(f"\nFitted slope={model.coef_[0]:.3f} intercept={model.intercept_:.3f} R²={r2:.3f}")


if __name__ == "__main__":
    main()
