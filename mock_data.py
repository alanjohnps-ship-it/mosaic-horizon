import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from scoring_engine import TrendScorer

# 1. Generate 60 days of mock time-series data
dates = [datetime.today() - timedelta(days=x) for x in range(60)]
dates.reverse()

# Let's simulate a steady, growing trend (Low volatility, high slope)
sea_moss_volume = np.linspace(10, 100, 60) + np.random.normal(0, 5, 60)

# Let's simulate a viral fad - sudden massive spike, then flat
fad_volume = np.full(60, 20.0)
fad_volume[45:50] = [150, 300, 250, 100, 40] 

df_trend = pd.DataFrame({'date': dates, 'search_volume': sea_moss_volume})
df_fad = pd.DataFrame({'date': dates, 'search_volume': fad_volume})

# 2. Run the Engine
scorer = TrendScorer()

print("--- Testing True Trend (e.g., Sea Moss) ---")
print(scorer.calculate_trend_score(df_trend))

print("\n--- Testing Viral Fad ---")
print(scorer.calculate_trend_score(df_fad))