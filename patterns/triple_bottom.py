"""
patterns/triple_bottom.py
"""

from scanner.candidate import Candidate
from scanner.breakout import Breakout
from scanner.pivot import Pivot
from scanner.sma import SMA
from scanner.volume import Volume

from scanner.models import PatternResult

from config.config import (
    TRIPLE_BOTTOM_TOLERANCE,
    MIN_VOLUME_RATIO,
)


class TripleBottom:

    @staticmethod
    def scan(df, symbol, timeframe="Daily"):

        results = []

        pivots = Pivot.build(df)

        candidates = Candidate.lhlhl(pivots)

        for c in candidates:

            low1 = c["points"][0]
            high1 = c["points"][1]
            low2 = c["points"][2]
            high2 = c["points"][3]
            low3 = c["points"][4]

            #
            # Bottom similarity
            #

            p1 = low1["price"]
            p2 = low2["price"]
            p3 = low3["price"]

            if abs(p1 - p2) / p1 > TRIPLE_BOTTOM_TOLERANCE:
                continue

            if abs(p2 - p3) / p2 > TRIPLE_BOTTOM_TOLERANCE:
                continue

            #
            # Neckline
            #

            resistance = max(
                high1["price"],
                high2["price"],
            )

            breakout = Breakout.breakout_index(
                df,
                low3["index"],
                resistance,
            )

            #
            # BREAKOUT
            #

            if breakout is not None:

                if not Volume.is_volume_spike(
                    df,
                    breakout,
                    MIN_VOLUME_RATIO,
                ):
                    continue

                if not SMA.is_above(
                    df,
                    breakout,
                ):
                    continue

                results.append(

                    PatternResult(

                        symbol=symbol,

                        pattern="Triple Bottom",

                        timeframe=timeframe,

                        status="Breakout",

                        pattern_start=low1["date"].strftime("%d %b %Y"),

                        pattern_end=df.loc[
                            breakout,
                            "Date"
                        ].strftime("%d %b %Y"),

                        breakout_date=df.loc[
                            breakout,
                            "Date"
                        ].strftime("%d %b %Y"),

                        breakout_price=float(
                            df.loc[
                                breakout,
                                "Close"
                            ]
                        ),

                        breakout_age=None,

                        resistance=resistance,

                        volume_ratio=Volume.volume_percent(
                            df,
                            breakout,
                        ),

                        sma200=SMA.value(
                            df,
                            breakout,
                        ),

                        close_price=float(
                            df.loc[
                                breakout,
                                "Close"
                            ]
                        ),

                    )

                )

            #
            # FORMING
            #

            else:

                last = len(df) - 1

                if not SMA.is_above(
                    df,
                    last,
                ):
                    continue

                results.append(

                    PatternResult(

                        symbol=symbol,

                        pattern="Triple Bottom",

                        timeframe=timeframe,

                        status="Forming",

                        pattern_start=low1["date"].strftime("%d %b %Y"),

                        pattern_end="Present",

                        resistance=resistance,

                        sma200=SMA.value(
                            df,
                            last,
                        ),

                        close_price=float(
                            df.loc[
                                last,
                                "Close"
                            ]
                        ),

                    )

                )

        return results