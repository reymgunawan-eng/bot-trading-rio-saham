"""
scanner/liquidity.py
"""

import pandas as pd

from config.config import (
    AVG_VOLUME_PERIOD,
    MIN_AVG_VOLUME,
    MIN_AVG_VALUE,
)


class Liquidity:

    @staticmethod
    def calculate(df: pd.DataFrame):

        df = df.copy()

        df["VALUE"] = (
            df["Close"] * df["Volume"]
        )

        df["AVG_VALUE"] = (
            df["VALUE"]
            .rolling(AVG_VOLUME_PERIOD)
            .mean()
        )

        return df

    @staticmethod
    def is_liquid(
        df: pd.DataFrame,
        index: int,
    ):

        avg_volume = (
            df.loc[index, "AVG_VOLUME"]
        )

        avg_value = (
            df.loc[index, "AVG_VALUE"]
        )

        if pd.isna(avg_volume):
            return False

        if pd.isna(avg_value):
            return False

        if avg_volume < MIN_AVG_VOLUME:
            return False

        if avg_value < MIN_AVG_VALUE:
            return False

        return True