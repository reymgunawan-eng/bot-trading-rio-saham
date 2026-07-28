from dataclasses import dataclass
from datetime import datetime


@dataclass
class PatternResult:

    symbol: str

    pattern: str

    timeframe: str

    status: str
    # breakout / forming

    period_start: datetime

    period_end: datetime

    resistance: float | None

    breakout_date: datetime | None

    breakout_price: float | None

    breakout_index: int | None

    volume_percent: float | None

    sma200: float | None

    sma_above: bool

    candles_ago: int | None