import marimo

__generated_with = "0.17.6"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    import requests
    from datetime import datetime
    import time
    return datetime, pd, requests, time


@app.cell
def _():
    BASE_URL = "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article"
    return (BASE_URL,)


@app.cell
def _(BASE_URL, datetime, pd, requests):
    def fetch_pageviews(
        page_title: str,
        start: str,
        end: str,
        project: str = "en.wikipedia.org",
        access: str = "all-access",
        agent: str = "user",
        granularity: str = "daily"
    ) -> pd.DataFrame:
        article = page_title.replace(" ", "_")

        url = f"{BASE_URL}{project}/{access}/{agent}/{article}/{granularity}/{start}/{end}"
        headers = {'user-agent': 'wikipedia-trend-forecast/0.0.1'}
        print(f"Fetching: {url}")
        r = requests.get(url, headers=headers)

        if r.status_code != 200:
            print(f"Failed for {page_title}: {r.status_code}")
            return pd.DataFrame(columns=["date", "page", "views"])

        data = r.json()
        items = data.get("items", [])

        rows = []
        for it in items:
            ts = it["timestamp"]
            date = datetime.strptime(ts[:8], "%Y%m%d").date()
            rows.append({
                "date": date,
                "page": page_title,
                "views": it["views"]
            })

        return pd.DataFrame(rows)
    return (fetch_pageviews,)


@app.cell
def _(fetch_pageviews, pd, time):
    pages = [
        "Taylor Swift",
        "Elon Musk",
        "Donald Trump",
        "Bitcoin",
        "ChatGPT",
        "OpenAI",
        "Cristiano Ronaldo",
        "Lionel Messi",
        "India",
        "World War II"
    ]

    all_df = []

    for p in pages:
        df = fetch_pageviews(p, start="20250101", end="20260101")
        all_df.append(df)
        time.sleep(0.2)

    data = pd.concat(all_df, ignore_index=True)

    print(data.head())
    print(data.shape)

    data.to_csv("../data/raw/pageviews_week1.csv", index=False)
    return data, pages


@app.cell
def _():
    import matplotlib.pyplot as plt
    return (plt,)


@app.cell
def _(data, pages, plt):
    for dp in pages[:4]:
        subset = data[data["page"] == dp].sort_values("date")
        plt.plot(subset["date"], subset["views"], label=dp)

    plt.title("Wikipedia Daily Pageviews Sample (Sample Pages)")
    plt.xlabel("Date")
    plt.ylabel("Views")
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    return


@app.cell
def _(pd):
    def add_spike_flag(df: pd.DataFrame, window: int = 4, k: float = 2.0) -> pd.DataFrame:
        out = df.sort_values(["page", "date"]).copy()

        baseline = (
            out.groupby("page")["views"]
            .apply(lambda s: s.shift(1).rolling(window=window, min_periods=window).mean())
            .reset_index(level=0, drop=True)
        )
        out[f"baseline_mean_{window}"] = baseline

        out["spike_ratio"] = out["views"] / out[f"baseline_mean_{window}"]
        out["is_spike"] = out["spike_ratio"] > k

        out["is_spike"] = out["is_spike"].fillna(False)

        return out
    return (add_spike_flag,)


@app.cell
def _(add_spike_flag, data):
    data_with_spike_flags = add_spike_flag(data)
    print(data_with_spike_flags.head())
    print(data_with_spike_flags.shape)
    return (data_with_spike_flags,)


@app.cell
def _(pd, plt):
    def plot_views_with_rolling_mean(
        df: pd.DataFrame,
        page: str,
        window: int = 4,
        k: float = 2.0
    ):
        d = df[df["page"] == page].sort_values("date").copy()

        baseline_col = f"baseline_mean_{window}"
        if baseline_col not in d.columns or "is_spike" not in d.columns:
            raise ValueError(
                 f"Missing columns. Run add_spike_flags(df, window={window}, k={k}) first."
            )

        d["spike_threshold"] = k * d[baseline_col]

        plt.figure(figsize=(12, 5))
        plt.plot(d["date"], d["views"], label="Daily views")
        plt.plot(d["date"], d[baseline_col], label=f"{window}D rolling mean (prev days)")
        plt.plot(d["date"], d["spike_threshold"], label=f"Spike threshold (k={k})")

        spikes = d[d["is_spike"]]
        plt.scatter(spikes["date"], spikes["views"], label="Spikes", marker="x")

        plt.title(f"Pageviews + Rolling Mean Baseline — {page}")
        plt.xlabel("Date")
        plt.ylabel("Views")
        plt.legend()
        plt.xticks(rotation=45)
        plt.tight_layout()

        plt.show()
    return (plot_views_with_rolling_mean,)


@app.cell
def _(data_with_spike_flags, plot_views_with_rolling_mean):
    plot_views_with_rolling_mean(data_with_spike_flags, page="Donald Trump")
    return


@app.cell
def _(data_with_spike_flags, plot_views_with_rolling_mean):
    plot_views_with_rolling_mean(data_with_spike_flags, page="Taylor Swift")
    return


@app.cell
def _(data_with_spike_flags, plot_views_with_rolling_mean):
    plot_views_with_rolling_mean(data_with_spike_flags, page="Bitcoin")
    return


@app.cell
def _(data_with_spike_flags, plot_views_with_rolling_mean):
    plot_views_with_rolling_mean(data_with_spike_flags, page="India")
    return


@app.cell
def _(data_with_spike_flags, plot_views_with_rolling_mean):
    plot_views_with_rolling_mean(data_with_spike_flags, page="World War II")
    return


@app.cell
def _(pd):
    def add_zscore_spike_flags(
        df: pd.DataFrame, 
        window: int = 28,
        z_thresh: float = 3.0
    ) -> pd.DataFrame:
        out = df.sort_values(["page", "date"]).copy()

        grp = out.groupby("page")["views"]

        mean = grp.apply(lambda s: s.shift(1).rolling(window, min_periods=window).mean()).reset_index(level=0, drop=True)
        std = grp.apply(lambda s: s.shift(1).rolling(window, min_periods=window).std()).reset_index(level=0, drop=True)

        out[f"mean_{window}"] = mean
        out[f"std_{window}"] = std

        out["zscore"] = (out["views"] - out[f"mean_{window}"]) / out[f"std_{window}"]
        out["is_spike_z"] = out["zscore"] >= z_thresh
        out["is_spike_z"] = out["is_spike_z"].fillna(False)

        return out
    
    return (add_zscore_spike_flags,)


@app.cell
def _(pd, plt):
    def plot_zscore_spikes(
        df: pd.DataFrame,
        page: str,
        window: int = 28,
        z_thresh: float = 3.0
    ):
        """
        Plots:
          - views
          - rolling mean (prev days)
          - upper threshold = mean + z_thresh * std
          - highlights spike points (is_spike_z)
    
        Expects df has columns:
          date, page, views, mean_{window}, std_{window}, zscore, is_spike_z
        """
        d = df[df["page"] == page].sort_values("date").copy()

        mean_col = f"mean_{window}"
        std_col = f"std_{window}"

        required = {"date", "page", "views", mean_col, std_col, "zscore", "is_spike_z"}
        missing = required.difference(d.columns)
        if missing:
            raise ValueError(
                f"Missing columns: {missing}. Run add_zscore_spike_flags(df, window={window}, z_thresh={z_thresh}) first."
            )

        # Ensure datetime for clean plotting
        if not pd.api.types.is_datetime64_any_dtype(d["date"]):
            d["date"] = pd.to_datetime(d["date"])

        d["upper_threshold"] = d[mean_col] + z_thresh * d[std_col]

        plt.figure(figsize=(12, 5))
        plt.plot(d["date"], d["views"], label="Daily views")
        plt.plot(d["date"], d[mean_col], label=f"Rolling mean ({window}D, prev days)")
        plt.plot(d["date"], d["upper_threshold"], label=f"Spike threshold (z ≥ {z_thresh})")

        spikes = d[d["is_spike_z"]]
        plt.scatter(spikes["date"], spikes["views"], label="Spikes", marker="o")

        plt.title(f"Z-score Spike Detection — {page}")
        plt.xlabel("Date")
        plt.ylabel("Views")
        plt.legend()
        plt.xticks(rotation=45)
        plt.tight_layout()

        plt.show()
    return (plot_zscore_spikes,)


@app.cell
def _(add_zscore_spike_flags, data):
    data_with_zscore_spike = add_zscore_spike_flags(data)
    return (data_with_zscore_spike,)


@app.cell
def _(data_with_zscore_spike, plot_zscore_spikes):
    plot_zscore_spikes(data_with_zscore_spike, page="Donald Trump")
    return


@app.cell
def _(data_with_zscore_spike, plot_zscore_spikes):
    plot_zscore_spikes(data_with_zscore_spike, page="Taylor Swift")
    return


@app.cell
def _(data_with_zscore_spike, plot_zscore_spikes):
    plot_zscore_spikes(data_with_zscore_spike, page="Bitcoin")
    return


@app.cell
def _(data_with_zscore_spike, plot_zscore_spikes):
    plot_zscore_spikes(data_with_zscore_spike, page="India")
    return


@app.cell
def _(data_with_zscore_spike, plot_zscore_spikes):
    plot_zscore_spikes(data_with_zscore_spike, page="World War II")
    return


if __name__ == "__main__":
    app.run()
