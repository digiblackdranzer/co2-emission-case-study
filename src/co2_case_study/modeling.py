"""A reproducible held-out regression baseline."""

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder

from .data import TARGET

NUMERIC_FEATURES = [
    "Engine Size(L)", "Cylinders", "Fuel Consumption Comb (L/100 km)"
]
CATEGORICAL_FEATURES = ["Vehicle Class", "Transmission", "Fuel Type"]


def train_and_evaluate(frame, random_state: int = 42) -> dict[str, float]:
    """Fit the baseline and return metrics on rows excluded from training."""
    features = frame[NUMERIC_FEATURES + CATEGORICAL_FEATURES]
    target = frame[TARGET]
    x_train, x_test, y_train, y_test = train_test_split(
        features, target, test_size=0.2, random_state=random_state
    )
    transform = ColumnTransformer([
        ("categorical", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES),
        ("numeric", "passthrough", NUMERIC_FEATURES),
    ])
    model = make_pipeline(
        transform,
        RandomForestRegressor(n_estimators=250, min_samples_leaf=2,
                              random_state=random_state, n_jobs=-1),
    )
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    return {
        "mae_g_km": float(mean_absolute_error(y_test, predictions)),
        "r2": float(r2_score(y_test, predictions)),
        "test_rows": int(len(y_test)),
    }
