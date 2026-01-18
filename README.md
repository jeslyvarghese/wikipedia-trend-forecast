# Study Plan — Wikipedia Trend Prediction (Option A)

This repo is a long-term forecasting project to predict **Wikipedia trends** (pages that will spike in views) with small, frequent deliverables.  
Time commitment: **~3 hours every weekend**.

---

## Goal (12 weeks)

By the end of Week 12, this project should have:

- ✅ A reproducible data pipeline that pulls Wikipedia pageviews
- ✅ A baseline trend prediction model + evaluation
- ✅ A public-facing output (dashboard or GitHub Pages)
- ✅ Weekly ranking metrics (Precision@K / Recall@K)
- ✅ Automated weekly updates (optional via GitHub Actions)

---

## Tools & Stack

**Core**
- Python
- Jupyter / Colab
- GitHub (public repo)

**Output**
- Streamlit dashboard *(recommended)* OR GitHub Pages / Markdown tables

**Automation (later)**
- GitHub Actions scheduled workflow

---

## Weekly Plan (3 hours/week)

### Week 1 — Data pipeline + exploration
**Deliverable:** Notebook that downloads Wikipedia pageviews for 10 pages, saves them locally, and plots them.

**Tasks**
- Choose scope: English Wikipedia + daily granularity
- Pull daily pageviews for 10 pages (e.g., "Taylor Swift", "Bitcoin", etc.)
- Plot time series and sanity-check spikes and patterns
- Save dataset to `data/raw/`

**Output**
- `notebooks/01_pageviews_explorer.ipynb`
- `data/raw/pageviews_week1.csv` (or parquet)
- At least 1 plot in `outputs/figures/` + screenshot in README

---

### Week 2 — Define a trend score
**Deliverable:** Function that scores “how trending” a page is on a specific date.

**Tasks**
- Implement 2–3 trend score formulas:
  - ratio to 7-day average
  - z-score vs last 14 days
  - surprise = actual − baseline
- Choose one as the main trend score
- Rank pages on a past date using trend score

**Output**
- Trend scoring function in `src/wiki_trends/`
- Example output table: top trending pages on a chosen date

---

### Week 3 — Baseline trend predictor (momentum)
**Deliverable:** First “forecast” system with historical backtest on a small page set.

**Tasks**
- Create simple momentum features:
  - views(t) vs views(t−1)
  - 3-day slope
- Predict trend score at `t+1` using data up to `t`
- Backtest over last ~30 days on sample pages

**Output**
- Baseline model code + results summary

---

### Week 4 — Expand page universe (500–5000 pages)
**Deliverable:** Predictions for a larger set of pages.

**Tasks**
- Decide a page universe:
  - Wikipedia Top Pages list *(easiest)*, or
  - Curated categories (sports, politics, music)
- Pull/store pageviews for the universe
- Generate "tomorrow’s top 50 predicted trending pages"

**Output**
- `outputs/predictions/YYYY-MM-DD_top50.csv`

---

### Week 5 — Publish a simple public output
**Deliverable:** A public-facing page that shows predictions.

**Options**
- Streamlit app
- GitHub Pages
- README auto-updated with a table

**Output**
- Public URL or GitHub page that shows "tomorrow’s predicted top 50"

---

### Week 6 — Add evaluation metrics (ranking quality)
**Deliverable:** Weekly evaluation report.

**Tasks**
- Implement ranking metrics:
  - Precision@50
  - Recall@50
- Compare to baseline strategies:
  - random ranking
  - “today’s top pages == tomorrow’s”

**Output**
- `outputs/reports/weekly_report_YYYY-MM-DD.md`

---

### Week 7 — Robustness and data quality improvements
**Deliverable:** Pipeline that doesn’t break on missing data or title issues.

**Tasks**
- Handle missing pageview points gracefully
- Normalize page titles (spaces/underscores)
- Cache results to avoid repeated downloads

**Output**
- More stable pipeline + notes in README

---

### Week 8 — Add a stronger ML model (LightGBM / XGBoost)
**Deliverable:** Baseline vs ML comparison.

**Tasks**
- Build feature set:
  - lag1, lag7
  - rolling mean/std (7, 14 days)
  - growth ratios
  - weekday effects
- Train ML model to predict next-day trend score or views
- Compare ranking metrics vs baseline

**Output**
- Model v1 results showing improvement

---

### Week 9 — Topic clustering (make it “product-like”)
**Deliverable:** Group predicted trends into topics.

**Tasks**
- Pull page summaries (Wikipedia API)
- Create embeddings (TF-IDF or sentence embeddings)
- Cluster the top predictions into 5–10 groups

**Output**
- Dashboard shows predicted trends grouped by topic

---

### Week 10 — Related pages forecasting
**Deliverable:** Add “related pages likely to trend” for each prediction.

**Tasks**
- Use Wikipedia links as a simple graph signal
- Show 3–5 related pages for each trending prediction

**Output**
- More engaging UI / richer report

---

### Week 11 — Confidence / uncertainty scoring
**Deliverable:** Each prediction has a confidence label (High/Medium/Low).

**Tasks**
- Add confidence via:
  - ensemble model agreement OR
  - variance-based heuristics
- Display uncertainty/confidence next to predictions

**Output**
- Predictions now include confidence level

---

### Week 12 — Automate weekly updates
**Deliverable:** Scheduled run that updates predictions and reports automatically.

**Tasks**
- Add GitHub Actions workflow:
  - pull latest data
  - generate top predictions
  - publish updated report/JSON/table
- Save weekly archives

**Output**
- The system updates without manual intervention

---

## After Week 12: Sustainable 1–2 year roadmap (still ~3 hours/week)

Choose one “big upgrade” every month:
- Multi-language Wikipedia (e.g., Swedish + English)
- Hourly forecasts (harder, very cool)
- Trend cascade visualizations (graphs/networks)
- Event explanations (link to news headlines via RSS)
- Drift monitoring (“model accuracy dropping this month”)
- Public API endpoint + integrations (Discord bot, RSS feed)
- Newsletter: “Top 10 predicted trends tomorrow”

---

## Weekly routine (after automation)

A sustainable 3-hour routine once the pipeline is live:

1. **1 hour:** review predictions vs actual trends  
2. **1 hour:** improve one small thing  
3. **1 hour:** publish update (report/dashboard + push code)

---

## Definition of Done (for this plan)
This project is successful when it has:
- ✅ A public forecast output (weekly or daily)
- ✅ A repeatable evaluation loop
- ✅ Historical archive of predictions
- ✅ Clear improvement milestones over time
- ✅ A portfolio-ready forecasting product

---