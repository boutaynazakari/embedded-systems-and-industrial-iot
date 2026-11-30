"""Tendances mensuelles + prévision de la consommation des auxiliaires."""
import sys
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split


def load(path):
    df = pd.read_csv(path, parse_dates=["date"]).dropna().sort_values("date")
    df["mois"] = df["date"].dt.month
    df["jour_semaine"] = df["date"].dt.dayofweek
    return df


def monthly_trend(df):
    m = df.set_index("date")[["production_mwh", "auxiliaires_mwh"]].resample("MS").sum()
    m["ratio_aux"] = m["auxiliaires_mwh"] / m["production_mwh"]
    return m


def forecast(df):
    X = df[["production_mwh", "mois", "jour_semaine"]]
    y = df["auxiliaires_mwh"]
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, shuffle=False)
    model = RandomForestRegressor(n_estimators=200, random_state=42).fit(Xtr, ytr)
    print(f"MAE : {mean_absolute_error(yte, model.predict(Xte)):.2f} MWh")
    return model


if __name__ == "__main__":
    df = load(sys.argv[1])
    trend = monthly_trend(df)
    print(trend)
    trend[["production_mwh", "auxiliaires_mwh"]].plot()
    plt.savefig("docs/tendances.png", dpi=150)
    forecast(df)
