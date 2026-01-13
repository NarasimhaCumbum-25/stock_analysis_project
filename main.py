from analysis.data_cleaning import load_and_clean_data
from analysis.return_analysis import calculate_daily_returns
from analysis.risk_analysis import calculate_risk_metrics
from analysis.forecasting import forecast_prices
from visualization.plots import plot_stock

df = load_and_clean_data('data/stock_data.csv')
df = calculate_daily_returns(df)

volatility, sharpe_ratio = calculate_risk_metrics(df)
forecast_index, forecast = forecast_prices(df)

print("Volatility:", volatility)
print("Sharpe Ratio:", sharpe_ratio)

plot_stock(df, forecast_index, forecast)