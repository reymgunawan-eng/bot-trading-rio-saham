"""
utils/helper.py
"""

from datetime import datetime


def fmt_price(price):

    if price is None:
        return "-"

    return f"{price:,.0f}"


def fmt_percent(value):

    if value is None:
        return "-"

    return f"+{value:.0f}%"


def fmt_date(date):

    if date is None:
        return "-"

    if isinstance(date, str):
        return date

    return date.strftime("%d %b %Y")


def fmt_period(start, end):

    if start is None:
        return "-"

    if end is None:
        return f"{start.strftime('%b %Y')} - Present"

    return (
        f"{start.strftime('%b %Y')} - "
        f"{end.strftime('%b %Y')}"
    )


def breakout_age(candles):

    if candles is None:
        return ""

    if candles == 0:
        return "Today"

    if candles == 1:
        return "Yesterday"

    return f"{candles} candles ago"


def sma_status(price, sma):

    if price > sma:
        return "Above"

    return "Below"