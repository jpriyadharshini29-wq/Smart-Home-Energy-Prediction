import pandas as pd


def preprocess(file_path):
    # ---------------- LOAD ----------------
    df = pd.read_csv(file_path)

    # ---------------- CLEAN COLUMNS ----------------
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("(", "", regex=False)
        .str.replace(")", "", regex=False)
    )

    # ---------------- RENAME IMPORTANT ----------------
    rename_map = {
        "energy_consumption_kwh": "energy",
        "outdoor_temperature_°c": "temperature",
        "appliance_type": "appliance"
    }

    df = df.rename(columns={k: v for k, v in rename_map.items() if k in df.columns})

    # ---------------- DATE HANDLING ----------------
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # ---------------- TIME HANDLING ----------------
    if "time" in df.columns:
        df["hour"] = pd.to_datetime(df["time"], errors="coerce").dt.hour
    else:
        df["hour"] = 0

    # ---------------- FEATURE EXTRACTION ----------------
    if "date" in df.columns:
        df["month"] = df["date"].dt.month
        df["day"] = df["date"].dt.day
        df["week"] = df["date"].dt.isocalendar().week

    # ---------------- CLEAN DATA ----------------
    df = df.dropna(subset=["energy"])
    df = df.fillna(method="ffill")

    # ---------------- TYPE FIX ----------------
    numeric_cols = ["energy", "temperature", "hour", "month", "household_size"]

    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna()

    return df