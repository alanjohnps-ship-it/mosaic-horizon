import pandas as pd
import numpy as np

class TrendScorer:
    def __init__(self, short_window=7, long_window=30):
        self.short_window = short_window
        self.long_window = long_window

    def calculate_trend_score(self, df, value_column='search_volume'):
        if len(df) < self.long_window:
            return {"error": "Insufficient data baseline"}

        # Calculates Moving Averages (These are now visualized in app.py!)
        df['short_ma'] = df[value_column].rolling(window=self.short_window).mean()
        df['long_ma'] = df[value_column].rolling(window=self.long_window).mean()
        df['volatility'] = df[value_column].rolling(window=self.long_window).std()

        latest = df.iloc[-1]
        mu_recent = latest['short_ma']
        mu_baseline = latest['long_ma']
        sigma_baseline = latest['volatility']
        
        epsilon = 1e-5 
        base_score = (mu_recent - mu_baseline) / (sigma_baseline + epsilon)
        
        recent_slope = np.polyfit(range(self.short_window), df[value_column].tail(self.short_window), 1)[0]
        momentum_multiplier = 1.2 if recent_slope > 0 else 0.8
        
        normalized_score = min(max(base_score * momentum_multiplier * 25, 0), 100) 

        if normalized_score > 75 and sigma_baseline < (mu_baseline * 0.5):
            classification = "🚀 Strong Trend (High Conviction)"
        elif normalized_score > 75 and sigma_baseline >= (mu_baseline * 0.5):
            classification = "⚠️ High Volatility (Potential Fad)"
        elif 40 < normalized_score <= 75:
            classification = "📈 Emerging Signal"
        else:
            classification = "📉 Flat / Declining"

        return {
            "score": round(normalized_score, 2),
            "classification": classification,
            "velocity": round(recent_slope, 2),
            "volatility_index": round(sigma_baseline, 2)
        }