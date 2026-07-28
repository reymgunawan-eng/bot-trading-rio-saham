"""
data/loader.py
"""

from pathlib import Path

import pandas as pd

from data.downloader import Downloader


CACHE = Path("cache")


class Loader:

    @staticmethod
    def load(

        symbol,

        timeframe="1d",

    ):

        CACHE.mkdir(exist_ok=True)

        filename = (

            CACHE /

            f"{symbol}_{timeframe}.csv"

        )

        if filename.exists():

            df = pd.read_csv(

                filename,

                parse_dates=["Date"]

            )

            return df

        df = Downloader.download(

            symbol,

            timeframe,

        )

        if df is None:

            return None

        df.to_csv(

            filename,

            index=False,

        )

        return df
    @staticmethod
    def refresh(

        symbol,

        timeframe="1d",

    ):

        df = Downloader.download(

            symbol,

            timeframe,

        )

        if df is None:

            return None

        filename = (

            CACHE /

            f"{symbol}_{timeframe}.csv"

        )

        df.to_csv(

            filename,

            index=False,

        )

        return df