# Spike Detection Reading Guide (for Wikipedia Trends)

This doc is a learning path to understand **spike detection** (a.k.a. anomaly detection / outlier detection) in time series.

In this project, a **spike** means:

> A Wikipedia page whose pageviews jump unusually high compared to its normal behavior.

Spike detection will power:
- ground-truth labels (was this day a spike?)
- “top trending pages” lists
- baseline trend forecasting
- evaluation of trend prediction

---

## 0) Core mental model

Spike detection is **local anomaly detection**:
- We compare **today’s value** to the page’s **recent baseline**
- A spike is "surprising" relative to its normal level + variability
- Wikipedia pageviews have:
  - seasonality (weekday/weekend effects)
  - long-tail noise (heavy spikes)
  - non-stationary behavior (baselines change)

**Key idea:**  
Start with simple baseline detectors → upgrade to robust + seasonal detectors.

---

## 1) Beginner: Rolling Z-score spike detection

### What it teaches
- How a Z-score flags points far from the local mean
- How rolling windows help when the data isn’t stationary
- The tradeoff between sensitivity and false positives

### Read
- Statology: *How to Detect Anomalies in Time Series Data in Python*  
   [oai_citation:0‡Statology](https://www.statology.org/how-to-detect-anomalies-in-time-series-data-in-python/?utm_source=chatgpt.com)

### Notes for our project
A rolling z-score detector looks like:

- baseline = rolling mean & std of last W days (excluding today)
- z = (views_today - mean) / std
- spike if z ≥ threshold (e.g., 3.0)

This is fast, simple, and a great first implementation.

---

## 2) Robust detection: Hampel Filter (Median + MAD)

### Why this matters
Wikipedia views are often **not Gaussian**:
- a few huge spikes can wreck the mean/std
- z-score detectors can become unstable

The Hampel filter is robust because it uses:
- rolling median (instead of mean)
- rolling MAD (instead of std)

### Read (high quality)
- SAS Blog: *The Hampel identifier: Robust outlier detection in a time series*  
   [oai_citation:1‡SAS Blogs](https://blogs.sas.com/content/iml/2021/06/01/hampel-filter-robust-outliers.html?utm_source=chatgpt.com)

### Reference background (optional)
- Wikipedia: *Hampel test*  
   [oai_citation:2‡Wikipedia](https://en.wikipedia.org/wiki/Hampel_test?utm_source=chatgpt.com)

### Notes for our project
Hampel is a strong default for “spike flagging” because Wikipedia traffic has heavy tails.

---

## 3) Seasonal spike detection: Twitter’s Seasonal Hybrid ESD (S-H-ESD)

### Why this matters
Wikipedia has strong seasonality:
- weekdays behave differently from weekends
- events cause spikes on top of seasonal patterns

Twitter’s approach does:
1. Decompose time series into trend + seasonality + residual
2. Detect anomalies on the residual (robustly)

This improves spike detection when seasonality would otherwise mask spikes.

### Read / Use
- Twitter’s AnomalyDetection repo (S-H-ESD)  
   [oai_citation:3‡GitHub](https://github.com/twitter/AnomalyDetection?utm_source=chatgpt.com)

(Alternative Python implementation, if you prefer Python codebases)
- Seasonal ESD anomaly detection repo  
   [oai_citation:4‡GitHub](https://github.com/nachonavarro/seasonal-esd-anomaly-detection?utm_source=chatgpt.com)

### Notes for our project
S-H-ESD is a strong model for:
- finding spikes even when weekly patterns exist
- detecting multiple anomalies robustly

Great for “trend detection” baselines.

---

## 4) Spikes vs Changepoints (do not confuse them)

Spikes are usually:
- sharp and short-lived (1–3 days)

Changepoints are:
- a permanent or semi-permanent shift in baseline behavior

Example:
- celebrity death → spike
- new long-term meme popularity → changepoint

### Read
- Prophet docs: Trend Changepoints  
   [oai_citation:5‡facebook.github.io](https://facebook.github.io/prophet/docs/trend_changepoints.html?utm_source=chatgpt.com)

### Notes for our project
You should treat:
- spikes as events to detect and rank
- changepoints as something to model in long-term baselines

---

## 5) Forecast-then-detect (production style)

Instead of using rolling rules, you can:
1. build a forecast model (baseline / ML)
2. compute residuals = actual - predicted
3. flag spikes when residuals are large

This is how many production systems detect anomalies:
- residual is the “surprise”
- prediction intervals define anomaly thresholds

### Why this matters
It connects spike detection directly to forecasting evaluation.

---

## 6) Advanced: Prediction intervals + Conformal detection (optional)

A modern view:

> A point is anomalous if it falls outside a calibrated prediction interval.

This gives:
- confidence-aware anomaly detection
- fewer arbitrary thresholds
- more robust detection under distribution shift

*(This is optional early on, but a strong direction later.)*

---

## Suggested reading order (best ROI)

### Weekend 1 (fast + practical)
1. Rolling z-score tutorial  [oai_citation:6‡Statology](https://www.statology.org/how-to-detect-anomalies-in-time-series-data-in-python/?utm_source=chatgpt.com)  
2. Hampel filter robust detection  [oai_citation:7‡SAS Blogs](https://blogs.sas.com/content/iml/2021/06/01/hampel-filter-robust-outliers.html?utm_source=chatgpt.com)  

### Weekend 2 (perfect for Wikipedia)
3. Twitter S-H-ESD repo  [oai_citation:8‡GitHub](https://github.com/twitter/AnomalyDetection?utm_source=chatgpt.com)  

### Weekend 3 (level-up forecasting mindset)
4. Changepoints in Prophet  [oai_citation:9‡facebook.github.io](https://facebook.github.io/prophet/docs/trend_changepoints.html?utm_source=chatgpt.com)  

---

## What we will implement in this project (recommended)

### Minimal spike detector (Week 2)
✅ Rolling ratio detector:
- spike if `views_today > k * rolling_mean_14`

### Better detector (Week 3+)
✅ Rolling z-score detector (or Hampel filter)

### Best seasonal detector (later)
✅ Seasonal Hybrid ESD (Twitter approach)

---

## Practical tuning guidance

A good spike detector should flag:
- few spike days per page (rare events)
- obvious surges
- not trigger on normal weekend patterns

Start with:
- rolling window W = 14 or 28
- ratio threshold k = 2.0
- z-score threshold = 3.0

Then inspect:
- how many days are flagged?
- are they real spikes?

---

## Notes specific to Wikipedia pageviews

**Best practices**
- Use `agent=user` in the Pageviews API to reduce bot traffic.
- Always compute baselines using past data only (`shift(1)` in rolling calculations).
- Expect:
  - heavy spikes
  - sparse pages
  - occasional missing data

---

## Summary

Spike detection is the foundation of trend prediction:
- start simple (ratio / z-score)
- upgrade to robust (Hampel)
- upgrade to seasonal (S-H-ESD)
- later use forecast residuals + uncertainty

This creates a clean path from beginner → advanced methods without getting stuck early.