"""Prévision de la consommation journalière des auxiliaires : comparaison de modèles."""
import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.model_selection import TimeSeriesSplit, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from data import FEATURES, TARGET


def split_chronological(df, test_frac=0.2):
    cut = df.date.sort_values().iloc[int(len(df) * (1 - test_frac))]
    return df[df.date < cut], df[df.date >= cut]


def metrics(y, p):
    mape = np.mean(np.abs((y - p) / np.clip(y, 0.5, None))) * 100
    return {"MAE (MWh)": mean_absolute_error(y, p), "RMSE (MWh)": mean_squared_error(y, p) ** 0.5,
            "MAPE (%)": mape}


def models():
    return {
        "Persistance (J-1)": None,
        "Régression Ridge": make_pipeline(StandardScaler(), Ridge(alpha=1.0)),
        "Random Forest": RandomForestRegressor(n_estimators=300, min_samples_leaf=2, random_state=42, n_jobs=-1),
        "Gradient Boosting": GradientBoostingRegressor(random_state=42),
    }


def compare(train, test):
    rows, preds = [], {}
    for name, model in models().items():
        if model is None:
            p = test["aux_lag1"].values
        else:
            model.fit(train[FEATURES], train[TARGET])
            p = model.predict(test[FEATURES])
            cv = -cross_val_score(model, train[FEATURES], train[TARGET], cv=TimeSeriesSplit(5),
                                  scoring="neg_mean_absolute_error").mean()
        m = metrics(test[TARGET].values, p)
        m["MAE validation croisée temporelle (MWh)"] = cv if model is not None else np.nan
        rows.append({"Modèle": name, **m})
        preds[name] = p
    return pd.DataFrame(rows).set_index("Modèle"), preds
