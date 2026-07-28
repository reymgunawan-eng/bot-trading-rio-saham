"""
scanner/pivot.py

Build ordered pivot list
"""
from scanner.pivot_filter import PivotFilter
import pandas as pd


class Pivot:

    @staticmethod
    def build(df: pd.DataFrame):

        pivots = []

        for i in range(len(df)):

            if df.loc[i, "SwingHigh"]:

                pivots.append(
                    {
                        "index": i,
                        "date": df.loc[i, "Date"],
                        "type": "HIGH",
                        "price": float(df.loc[i, "High"]),
                    }
                )

            if df.loc[i, "SwingLow"]:

                pivots.append(
                    {
                        "index": i,
                        "date": df.loc[i, "Date"],
                        "type": "LOW",
                        "price": float(df.loc[i, "Low"]),
                    }
                )

        pivots.sort(
            key=lambda x: x["index"]
        )

        return PivotFilter.compress(pivots)

    @staticmethod
    def highs(pivots):

        return [
            p
            for p in pivots
            if p["type"] == "HIGH"
        ]

    @staticmethod
    def lows(pivots):

        return [
            p
            for p in pivots
            if p["type"] == "LOW"
        ]

    @staticmethod
    def between(
        pivots,
        start_index,
        end_index,
    ):

        return [
            p
            for p in pivots
            if start_index <= p["index"] <= end_index
        ]