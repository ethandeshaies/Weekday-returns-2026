import yfinance as yf
import pandas as pd

# Pull daily S&P 500 data starting late Dec 2025 so Jan 2, 2026 has a prior close
df = yf.download("^GSPC", start="2025-12-30", progress=False)
df["Return"] = df["Close"].pct_change()
df = df.loc["2026-01-01":].copy()
df["Weekday"] = df.index.day_name()

order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

summary = pd.DataFrame({
    "Days": df.groupby("Weekday")["Return"].count(),
    "Compounded (%)": df.groupby("Weekday")["Return"].apply(lambda x: ((1 + x).prod() - 1) * 100),
    "Avg Daily (%)": df.groupby("Weekday")["Return"].mean() * 100,
    "Win Rate (%)": df.groupby("Weekday")["Return"].apply(lambda x: (x > 0).mean() * 100),
}).reindex(order)

print(summary.round(2))

# Verify Mondays vs. Tue-Fri combined
mon = ((1 + df[df["Weekday"] == "Monday"]["Return"]).prod() - 1) * 100
other = ((1 + df[df["Weekday"] != "Monday"]["Return"]).prod() - 1) * 100
print(f"\nMondays: {mon:.2f}% | Tue-Fri Combined: {other:.2f}%")
