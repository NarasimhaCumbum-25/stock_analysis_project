def calculate_risk_metrics(df):
    volatility = df['Daily Return'].std()
    average_return = df['Daily Return'].mean()
    sharpe_ratio = average_return / volatility
    return volatility, sharpe_ratio
