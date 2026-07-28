"""
patterns/cup_handle.py

Part 1
Helper functions
"""

from scanner.breakout import Breakout
from scanner.candidate import Candidate
from scanner.pivot import Pivot
from scanner.sma import SMA
from scanner.volume import Volume

from scanner.models import PatternResult

from config.config import *

class CupHandle:

    @staticmethod
    def rim_difference(left_rim, right_rim):

        return abs(
            left_rim["price"] - right_rim["price"]
        ) / left_rim["price"]

    @staticmethod
    def cup_depth(left_rim, bottom):

        return (
            left_rim["price"] - bottom["price"]
        ) / left_rim["price"]

    @staticmethod
    def cup_width(left_rim, right_rim):

        return (
            right_rim["index"] - left_rim["index"]
        )

    @staticmethod
    def handle_depth(right_rim, handle_low):

        return (
            right_rim["price"] - handle_low["price"]
        ) / right_rim["price"]

    @staticmethod
    def handle_width(right_rim, handle_low):

        return (
            handle_low["index"] - right_rim["index"]
        )

    @staticmethod
    def validate_cup(
        left_rim,
        bottom,
        right_rim,
    ):

        #
        # Rim Similarity
        #

        rim = CupHandle.rim_difference(
            left_rim,
            right_rim,
        )

        if rim > MAX_RIM_DIFFERENCE:

            return False

        #
        # Cup Depth
        #

        depth = CupHandle.cup_depth(
            left_rim,
            bottom,
        )

        if depth < MIN_CUP_DEPTH:

            return False

        if depth > MAX_CUP_DEPTH:

            return False

        #
        # Cup Width
        #

        width = CupHandle.cup_width(
            left_rim,
            right_rim,
        )

        if width < MIN_CUP_LENGTH:

            return False

        if width > MAX_CUP_LENGTH:

            return False

        return True

    @staticmethod
    def validate_handle(
        right_rim,
        handle_low,
    ):

        depth = CupHandle.handle_depth(
            right_rim,
            handle_low,
        )

        if depth < MIN_HANDLE_RETRACE:

            return False

        if depth > MAX_HANDLE_DEPTH:

            return False

        width = CupHandle.handle_width(
            right_rim,
            handle_low,
        )

        if width < MIN_HANDLE_LENGTH:

            return False

        if width > MAX_HANDLE_LENGTH:

            return False

        return True

    @staticmethod
    def find_handle(
        pivots,
        right_rim_index,
    ):

        lows = [

            p

            for p in pivots

            if (
                p["type"] == "LOW"
                and
                p["index"] > right_rim_index
            )

        ]

        if len(lows) == 0:

            return None

        return lows[0]

    @staticmethod
    def classify(
        cup_depth,
        handle_depth,
    ):

        #
        # Classic
        #

        if (
            cup_depth <= 0.35
            and
            handle_depth <= 0.10
        ):

            return "Cup & Handle"

        #
        # Deep Cup
        #

        if cup_depth > 0.35:

            return "Atypical Cup & Handle"

        return "Cup & Handle"

    @staticmethod
    def scan(df, symbol, timeframe="Daily"):

        results = []

        pivots = Pivot.build(df)

        candidates = Candidate.hlhlh(pivots)

        for c in candidates:

            left_rim = c["points"][0]
            bottom = c["points"][1]
            right_rim = c["points"][2]
            handle_low = c["points"][3]
            handle_high = c["points"][4]

            #
            # Validate Cup
            #

            if not CupHandle.validate_cup(
                left_rim,
                bottom,
                right_rim,
            ):
                continue

            #
            # Validate Handle
            #

            if not CupHandle.validate_handle(
                right_rim,
                handle_low,
            ):
                continue

            #
            # Pattern Name
            #

            pattern_name = CupHandle.classify(

                CupHandle.cup_depth(
                    left_rim,
                    bottom,
                ),

                CupHandle.handle_depth(
                    right_rim,
                    handle_low,
                ),

            )

            resistance = max(
                left_rim["price"],
                right_rim["price"],
            )

            breakout = Breakout.breakout_index(

                df,

                handle_low["index"],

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

                        pattern=pattern_name,

                        timeframe=timeframe,

                        status="Breakout",

                        pattern_start=left_rim["date"].strftime("%d %b %Y"),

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

                        pattern=pattern_name,

                        timeframe=timeframe,

                        status="Forming",

                        pattern_start=left_rim["date"].strftime("%d %b %Y"),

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