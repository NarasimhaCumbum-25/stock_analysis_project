def calculate_daily_returns(df):
    df['Daily Return'] = df['Close'].pct_change()
    return df
