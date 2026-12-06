"""
Does qualifying position predict F1 race results?

For each track, this script measures how strongly starting grid position 
is related to finishing position, using Spearman rank correlation.
  1.0 = starting order matches finishing order perfectly
  0.0 = no relationship
"""

import os

import fastf1
import matplotlib.pyplot as plt
import panda as pd

Years = [2022, 2023, 2024]

os.makedirs("cache", exists_ok=True)
fastf1.Cache.enable_cache("cache")

def load_race(year, round_number):
