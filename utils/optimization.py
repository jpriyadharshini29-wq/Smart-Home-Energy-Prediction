def optimize(df):
    best_hour = df.groupby('hour')['energy'].mean().idxmin()
    return f"Use appliances around {best_hour}:00 for lowest consumption"