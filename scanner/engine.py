"""
scanner/engine.py
"""

from data.loader import Loader

from patterns.cup_handle import CupHandle
from patterns.double_bottom import DoubleBottom
from patterns.triple_bottom import TripleBottom


class Engine:

    @staticmethod
    def scan_symbol(

        symbol,

        timeframe="1d"

    ):

        df = Loader.load(

            symbol,

            timeframe,

        )

        if df is None:

            return []

        results = []

        #
        # Cup
        #

        cup = CupHandle.scan(

            df,

            symbol,

        )

        if cup:

            if isinstance(cup, list):

                results.extend(cup)

            else:

                results.append(cup)

        #
        # Double Bottom
        #

        db = DoubleBottom.scan(

            df,

            symbol,

        )

        if db:

            if isinstance(db, list):

                results.extend(db)

            else:

                results.append(db)

        #
        # Triple Bottom
        #

        tb = TripleBottom.scan(

            df,

            symbol,

        )

        if tb:

            if isinstance(tb, list):

                results.extend(tb)

            else:

                results.append(tb)

        return results