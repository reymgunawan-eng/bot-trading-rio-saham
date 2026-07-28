"""
data/downloader.py
"""

import yfinance as yf
import pandas as pd


class Downloader:

    @staticmethod
    def download(
        symbol,
        timeframe="1d",
        period="max",
    ):

        df = yf.download(

            tickers=symbol,

            interval=timeframe,

            period=period,

            progress=False,

            auto_adjust=False,

        )

        if df.empty:

            return None

        #
        # MultiIndex -> Single Index
        #

        if isinstance(df.columns, pd.MultiIndex):

            df.columns = df.columns.get_level_values(0)

        df = df.reset_index()

        return df