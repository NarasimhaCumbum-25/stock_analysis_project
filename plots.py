import matplotlib.pyplot as plt

def plot_stock(df, forecast_index, forecast):
    plt.figure(figsize=(10, 5))

    plt.plot(df.index, df['Close'], label='Actual Price')
    plt.plot(forecast_index, forecast, linestyle='--', label='Forecast')

    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.title('Stock Price Analysis & Forecast')
    plt.legend()
    plt.grid(True)
    plt.show()
