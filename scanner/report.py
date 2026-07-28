"""
scanner/report.py
"""

from utils.helper import (
    fmt_price,
    fmt_date,
    period,
)


class Report:

    @staticmethod
    def breakout(result):

        sma_text = (
            "Above"
            if result.sma_above
            else "Below"
        )

        text = []

        text.append("=========================================================")
        text.append(f"PATTERN SCANNER : {result.symbol}")
        text.append("=========================================================")
        text.append("")
        text.append(f"Timeframe : {result.timeframe}")
        text.append("")
        text.append("[Breakout]")
        text.append("")
        text.append(f"Pattern    : {result.pattern}")
        text.append(
            f"Period     : {period(result.period_start, result.period_end)}"
        )

        breakout = (
            f"{fmt_date(result.breakout_date)} "
            f"@{fmt_price(result.breakout_price)}"
        )

        if result.candles_ago is not None:

            breakout += (
                f" ({breakout_age(result.candles_ago)})"
            )

        text.append(
            f"Breakout   : {breakout}"
        )

        text.append(
            f"Volume     : +{result.volume_percent:.0f}% vs Avg20"
        )

        text.append(
            f"SMA200     : {sma_text}"
        )

        return "\n".join(text)

    @staticmethod
    def forming(result):

        sma_text = (
            "Above"
            if result.sma_above
            else "Below"
        )

        text = []

        text.append("=========================================================")
        text.append(f"PATTERN SCANNER : {result.symbol}")
        text.append("=========================================================")
        text.append("")
        text.append(f"Timeframe : {result.timeframe}")
        text.append("")
        text.append("[Forming]")
        text.append("")
        text.append(f"Pattern    : {result.pattern}")

        text.append(
            f"Period     : {period(result.period_start, result.period_end)}"
        )

        text.append(
            "Breakout   : Waiting"
        )

        text.append(
            f"Resistance : {fmt_price(result.resistance)}"
        )

        text.append(
            f"SMA200     : {sma_text}"
        )

        return "\n".join(text)

    @staticmethod
    def separator():

        return (
            "\n"
            "---------------------------------------------------------"
            "\n"
        )