import pandas as pd


class SMA:

    @staticmethod
    def prepare(df):

        df = df.copy()

        df["SMA200"] = (
            df["Close"]
            .rolling(200)
            .mean()
        )

        return df

    @staticmethod
    def above(
        df,
        index,
    ):

        sma = df.iloc[index]["SMA200"]

        if pd.isna(sma):

            return False

        return (
            df.iloc[index]["Close"] > sma
        )