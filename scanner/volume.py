"""
scanner/volume.py
"""

import pandas as pd

from config.config import AVG_VOLUME_PERIOD


class Volume:

    @staticmethod
    def calculate(df: pd.DataFrame):

        df = df.copy()

        df["AVG_VOLUME"] = (
            df["Volume"]
            .rolling(AVG_VOLUME_PERIOD)
            .mean()
        )

        return df

    @staticmethod
    def volume_ratio(df: pd.DataFrame, index: int):

        avg = df.loc[index, "AVG_VOLUME"]

        if pd.isna(avg):
            return None

        if avg == 0:
            return None

        return df.loc[index, "Volume"] / avg

    @staticmethod
    def volume_percent(df: pd.DataFrame, index: int):

        ratio = Volume.volume_ratio(df, index)

        if ratio is None:
            return None

        return (ratio - 1) * 100

    @staticmethod
    def is_volume_spike(
        df: pd.DataFrame,
        index: int,
        min_ratio,
    ):

        ratio = Volume.volume_ratio(df, index)

        if ratio is None:
            return False

        return ratio >= min_ratio

    import pandas as pd


    @staticmethod
    def prepare(df):

        df = df.copy()

        df["AVG_VOLUME"] = (
            df["Volume"]
            .rolling(20)
            .mean()
        )

        return df

    @staticmethod
    def ratio(
        df,
        index,
    ):

        avg = df.iloc[index]["AVG_VOLUME"]

        if pd.isna(avg):

            return 0

        return (
            df.iloc[index]["Volume"] / avg
        )

    @staticmethod
    def spike(
        df,
        index,
        ratio=1.5,
    ):

        return (
            Volume.ratio(
                df,
                index,
            ) >= ratio
        )