import numpy as np
from scipy import stats

def forecast_prices(df):
    df_clean = df.dropna()

    x = np.arange(len(df_clean))
    y = df_clean['Close'].values

    slope, intercept, _, _, _ = stats.linregress(x, y)

    forecast = intercept + slope * x

    return df_clean.index, forecast
