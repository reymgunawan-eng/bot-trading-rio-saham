"""
config/config.py

Global configuration for Stock Pattern Scanner.
Semua parameter utama disimpan di sini.
"""

from pathlib import Path

# =========================================================
# PROJECT
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

CACHE_DIR = PROJECT_ROOT / "cache"

SYMBOL_FILE = PROJECT_ROOT / "symbols.csv"

# =========================================================
# DATA
# =========================================================

# Yahoo Finance
DEFAULT_PERIOD = "10y"

DEFAULT_INTERVAL = "1d"

AUTO_ADJUST = False

# =========================================================
# INDICATORS
# =========================================================

SMA_PERIOD = 200

AVG_VOLUME_PERIOD = 20

# =========================================================
# SWING DETECTION
# =========================================================

# Jumlah candle kiri dan kanan
SWING_WINDOW = 5

# =========================================================
# CUP & HANDLE
# =========================================================

# Minimal panjang cup
MIN_CUP_LENGTH = 30

# Maksimal panjang cup
MAX_CUP_LENGTH = 250

# Kedalaman cup (%)
MIN_CUP_DEPTH = 0.12
MAX_CUP_DEPTH = 0.60

# Selisih rim kiri-kanan
MAX_RIM_DIFFERENCE = 0.08

# Handle

MIN_HANDLE_LENGTH = 5

MAX_HANDLE_LENGTH = 40

MAX_HANDLE_DEPTH = 0.15

# =========================================================
# DOUBLE BOTTOM
# =========================================================

DOUBLE_BOTTOM_TOLERANCE = 0.05

MIN_BOTTOM_DISTANCE = 10

MAX_BOTTOM_DISTANCE = 180

# =========================================================
# TRIPLE BOTTOM
# =========================================================

TRIPLE_BOTTOM_TOLERANCE = 0.05

# =========================================================
# BREAKOUT
# =========================================================

# Close harus berada sekian % di atas resistance
BREAKOUT_BUFFER = 0.005

# =========================================================
# VOLUME
# =========================================================

# Minimal volume breakout dibanding rata-rata 20 hari

MIN_VOLUME_RATIO = 1.50

# 1.50 = 150%
# 2.00 = 200%

# =========================================================
# REPORT
# =========================================================

DATE_FORMAT = "%d %b %Y"

PRICE_DECIMAL = 2

# =========================================================
# DISCORD
# =========================================================

MAX_RESULT_PER_SCAN = 30

# =========================================================
# PATTERN
# =========================================================

MIN_PATTERN_CANDLES = 25

MAX_PATTERN_CANDLES = 300

# =========================================================
# LIQUIDITY
# =========================================================

MIN_AVG_VOLUME = 5_000_000

MIN_AVG_VALUE = 5_000_000_000