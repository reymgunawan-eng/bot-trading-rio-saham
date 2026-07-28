"""
scanner/swing.py
"""

import pandas as pd

from config.config import SWING_WINDOW


class Swing:

    @staticmethod
    def calculate(df: pd.DataFrame):

        df = df.copy()

        df["SwingHigh"] = False
        df["SwingLow"] = False

        w = SWING_WINDOW

        for i in range(w, len(df) - w):

            high = df.iloc[i]["High"]

            if high == df.iloc[i-w:i+w+1]["High"].max():
                df.at[i, "SwingHigh"] = True

            low = df.iloc[i]["Low"]

            if low == df.iloc[i-w:i+w+1]["Low"].min():
                df.at[i, "SwingLow"] = True

        return df

    @staticmethod
    def get_highs(df: pd.DataFrame):

        return df[df["SwingHigh"]].copy()

    @staticmethod
    def get_lows(df: pd.DataFrame):

        return df[df["SwingLow"]].copy()