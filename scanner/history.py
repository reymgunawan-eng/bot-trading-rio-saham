from datetime import datetime


class History:

    @staticmethod
    def candles_ago(
        df,
        breakout_index
    ):

        return len(df) - breakout_index - 1

    @staticmethod
    def latest(df):

        return df.iloc[-1].Date