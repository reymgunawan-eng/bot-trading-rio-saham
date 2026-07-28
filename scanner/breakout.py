import pandas as pd


class Breakout:

    @staticmethod
    def detect(
        df: pd.DataFrame,
        resistance: float,
        lookback: int = 20
    ):

        if len(df) < lookback + 2:
            return None

        recent = df.tail(lookback)

        for idx, row in recent.iterrows():

            if row.Close <= resistance:
                continue

            prev_close = df.loc[idx - 1, "Close"]

            if prev_close <= resistance:

                return {
                    "date": row.Date,
                    "price": row.Close,
                    "index": idx
                }

        return None