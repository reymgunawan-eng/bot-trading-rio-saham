from data.loader import Loader

from scanner.sma import SMA
from scanner.volume import Volume
from scanner.swing import Swing

df = Loader.load("ANTM.JK")

df = SMA.calculate(df)

df = Volume.calculate(df)

df = Swing.calculate(df)

print(df.tail())

print()

print(Swing.get_lows(df).tail())

print()

print(Swing.get_highs(df).tail())