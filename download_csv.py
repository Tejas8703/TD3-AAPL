import yfinance as yf
import pandas as pd
import sys

def download_data(ticker):
    print(f"Fetching data for {ticker}...")
    stock = yf.Ticker(ticker)
    df = stock.history(period="3y")
    
    if df.empty:
        print(f"No data found for {ticker}")
        return
        
    df.reset_index(inplace=True)
    if "Datetime" in df.columns:
        df.rename(columns={"Datetime": "Date"}, inplace=True)
        
    filename = f"{ticker}_stock_data.csv"
    df.to_csv(filename, index=False)
    print(f"Successfully saved to {filename}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python download_csv.py <TICKER>")
        sys.exit(1)
    
    ticker = sys.argv[1]
    download_data(ticker)
