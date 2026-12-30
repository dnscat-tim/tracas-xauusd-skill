#!/usr/bin/env python3
"""Analisis deskriptif XAUUSD 5 tahun: struktur, zona, sesi, fundamental.

Semua angka deskriptif dari data di data/ (Dukascopy spot BID + FRED).
Ini BUKAN backtest strategi dan BUKAN sinyal: tidak ada entry/SL/TP/biaya.
Label: EDUKASI · BELUM TERBUKTI.

Pakai: python3 scripts/analyze_5y.py   (tulis docs/HASIL-ANALISIS-5-TAHUN.md
       + data/ringkasan.json + contoh/chart-5-tahun.png)
"""
import json
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

FRED = {
    "DGS10": "Yield Treasury AS 10 tahun (%)",
    "DFII10": "Yield riil TIPS 10 tahun (%)",
    "DTWEXBGS": "Indeks dolar AS broad (Jan 2006=100)",
    "DFF": "Fed funds effective rate (%)",
}


def fetch_fred(series, start="2021-12-31", end="2026-12-31"):
    url = (f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}"
           f"&cosd={start}&coed={end}")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        df = pd.read_csv(r)
    df.columns = ["date", series]
    df["date"] = pd.to_datetime(df["date"])
    df[series] = pd.to_numeric(df[series], errors="coerce")
    return df.dropna().set_index("date")[series]


def atr(df, n=14):
    tr = pd.concat([df["High"] - df["Low"],
                    (df["High"] - df["Close"].shift()).abs(),
                    (df["Low"] - df["Close"].shift()).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / n, adjust=False).mean()


def pivots(df, k=5):
    h, l = df["High"].values, df["Low"].values
    ph, pl = [], []
    for i in range(k, len(df) - k):
        if h[i] == h[i - k:i + k + 1].max() and (h[i - k:i] < h[i]).all():
            ph.append(i)
        if l[i] == l[i - k:i + k + 1].min() and (l[i - k:i] > l[i]).all():
            pl.append(i)
    return ph, pl


def boxes(df):
    """Kotak supply/demand dari swing signifikan (metode struktur-market):
    level swing ± 0,25xATR(14), sentuhan pertama dinilai 5 bar ke depan."""
    a = atr(df)
    ph, pl = pivots(df)
    swings = sorted([(i, "SUPPLY", df["High"].iloc[i]) for i in ph] +
                    [(i, "DEMAND", df["Low"].iloc[i]) for i in pl])
    # dedup swing se-sisi berdekatan (<0,5 ATR), simpan yang lebih ekstrem
    kept = []
    for i, side, lvl in swings:
        if kept and kept[-1][1] == side and abs(lvl - kept[-1][2]) < 0.5 * a.iloc[i]:
            prev = kept[-1]
            more = lvl > prev[2] if side == "SUPPLY" else lvl < prev[2]
            if more:
                kept[-1] = (i, side, lvl)
            continue
        kept.append((i, side, lvl))
    out = []
    for i, side, lvl in kept:
        confirm = i + 5
        if confirm >= len(df):
            continue
        half = 0.25 * a.iloc[confirm]
        top, bot = lvl + half, lvl - half
        status, touch = "BELUM TERSENTUH", None
        for j in range(confirm + 1, len(df)):
            hit = df["High"].iloc[j] >= bot if side == "SUPPLY" \
                else df["Low"].iloc[j] <= top
            if not hit:
                continue
            touch = j
            window = df.iloc[j:j + 6]
            if side == "SUPPLY":
                broke = (window["Close"] > top).any()
                bounce = df["High"].iloc[j] - window["Low"].iloc[1:].min() \
                    if len(window) > 1 else 0
            else:
                broke = (window["Close"] < bot).any()
                bounce = window["High"].iloc[1:].max() - df["Low"].iloc[j] \
                    if len(window) > 1 else 0
            if broke:
                status = "JEBOL"
            elif bounce >= a.iloc[j]:
                status = "BERTAHAN"
            else:
                status = "SENTUH-NETRAL"
            break
        out.append({"side": side, "level": round(float(lvl), 2),
                    "formed": str(df.index[confirm].date()),
                    "status": status,
                    "touch": str(df.index[touch].date()) if touch else None})
    return out


def main():
    d1 = pd.read_csv(DATA / "xauusd_d1.csv", parse_dates=["time_utc"],
                     index_col="time_utc")
    h1 = pd.read_csv(DATA / "xauusd_h1.csv", parse_dates=["time_utc"],
                     index_col="time_utc")
    d1.index = pd.DatetimeIndex(d1.index).tz_convert("UTC")
    h1.index = pd.DatetimeIndex(h1.index).tz_convert("UTC")
    a = atr(d1)
    ret = d1["Close"].pct_change()

    yearly = []
    for y, g in d1.groupby(d1.index.year):
        yearly.append({
            "tahun": int(y), "bar": len(g),
            "open": round(float(g["Open"].iloc[0]), 2),
            "close": round(float(g["Close"].iloc[-1]), 2),
            "return_%": round(float(g["Close"].iloc[-1] / g["Open"].iloc[0] - 1) * 100, 2),
            "high": round(float(g["High"].max()), 2),
            "low": round(float(g["Low"].min()), 2),
            "atr_rata2": round(float(a.loc[g.index].mean()), 2),
            "range_harian_rata2": round(float((g["High"] - g["Low"]).mean()), 2),
        })

    # drawdown terbesar dari puncak berjalan
    peak = d1["Close"].cummax()
    dd = d1["Close"] / peak - 1
    dd_min_i = dd.idxmin()
    dd_peak_i = d1["Close"].loc[:dd_min_i].idxmax()

    bx = boxes(d1)
    touched = [b for b in bx if b["status"] != "BELUM TERSENTUH"]
    held = [b for b in bx if b["status"] == "BERTAHAN"]

    # sesi H1 dalam WIB (UTC+7): Asia 06-14, London 14-19.30, New York 19.30-24
    wib = h1.copy()
    wib.index = wib.index.tz_convert("Asia/Jakarta")
    hour = wib.index.hour + wib.index.minute / 60
    wib["range"] = wib["High"] - wib["Low"]
    wib["absret"] = (wib["Close"] - wib["Open"]).abs()
    sessions = {}
    for name, mask in [("Asia 06.00-14.00", (hour >= 6) & (hour < 14)),
                       ("London 14.00-19.30", (hour >= 14) & (hour < 19.5)),
                       ("New York 19.30-24.00", hour >= 19.5),
                       ("Dini hari 00.00-06.00", hour < 6)]:
        g = wib[mask]
        sessions[name] = {"bar": len(g),
                          "range_rata2_usd": round(float(g["range"].mean()), 2),
                          "gerak_abs_rata2_usd": round(float(g["absret"].mean()), 2)}

    # fundamental FRED + korelasi perubahan harian / level
    fund, fund_rows = {}, []
    gold_d = d1["Close"].copy()
    gold_d.index = gold_d.index.tz_localize(None).normalize()
    for series, label in FRED.items():
        local = DATA / f"fred_{series.lower()}.csv"
        try:
            if local.exists() and local.stat().st_size > 1000:
                raw = pd.read_csv(local)
                raw.columns = ["date", series]
                raw["date"] = pd.to_datetime(raw["date"])
                raw[series] = pd.to_numeric(raw[series], errors="coerce")
                s = raw.dropna().set_index("date")[series]
            else:
                s = fetch_fred(series)
                s.to_csv(local, index_label="date")
        except Exception as e:  # jujur bila gagal, jangan mengarang
            fund_rows.append({"seri": series, "label": label, "error": str(e)})
            continue
        joined = pd.concat([gold_d.rename("gold"), s.rename(series)],
                           axis=1).dropna()
        # emas & indeks dolar: perubahan %; yield/bunga: perubahan poin
        # (pct_change pada yield negatif menghasilkan NaN)
        chg = pd.DataFrame({"gold": joined["gold"].pct_change(),
                            series: joined[series].pct_change()
                            if series == "DTWEXBGS" else joined[series].diff()
                            }).dropna()
        fund[series] = s
        fund_rows.append({
            "seri": series, "label": label,
            "awal": f"{s.index[0].date()} = {s.iloc[0]:.2f}",
            "akhir": f"{s.index[-1].date()} = {s.iloc[-1]:.2f}",
            "min": round(float(s.min()), 2), "max": round(float(s.max()), 2),
            "korelasi_level": round(float(joined["gold"].corr(joined[series])), 3),
            "korelasi_perubahan_harian": round(
                float(chg["gold"].corr(chg[series])), 3),
            "n_hari_sama": int(len(joined)),
        })

    summary = {
        "label": "EDUKASI · BELUM TERBUKTI — deskriptif, bukan sinyal/backtest",
        "d1": {"bar": len(d1), "first": str(d1.index[0].date()),
               "last": str(d1.index[-1].date()),
               "close_first": float(d1["Close"].iloc[0]),
               "close_last": float(d1["Close"].iloc[-1]),
               "return_total_%": round(float(
                   d1["Close"].iloc[-1] / d1["Close"].iloc[0] - 1) * 100, 2),
               "high_max": float(d1["High"].max()),
               "high_date": str(d1["High"].idxmax().date()),
               "low_min": float(d1["Low"].min()),
               "low_date": str(d1["Low"].idxmin().date()),
               "volatilitas_harian_%": round(float(ret.std() * 100), 3),
               "atr14_terakhir": round(float(a.iloc[-1]), 2),
               "drawdown_terbesar_%": round(float(dd.min() * 100), 2),
               "dd_puncak": str(dd_peak_i.date()),
               "dd_lembah": str(dd_min_i.date())},
        "h1_bar": len(h1),
        "per_tahun": yearly,
        "kotak_zona": {"total": len(bx), "tersentuh": len(touched),
                       "bertahan": len(held),
                       "tingkat_bertahan_%": round(
                           100 * len(held) / len(touched), 1) if touched else None,
                       "jebol": sum(b["status"] == "JEBOL" for b in bx),
                       "netral": sum(b["status"] == "SENTUH-NETRAL" for b in bx),
                       "belum_tersentuh": sum(
                           b["status"] == "BELUM TERSENTUH" for b in bx)},
        "sesi_wib": sessions,
        "fundamental_fred": fund_rows,
    }
    (DATA / "ringkasan.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n")
    pd.DataFrame(bx).to_csv(DATA / "zona_d1.csv", index=False)

    # chart 5 tahun hitam-emas
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(14, 6), dpi=150)
    fig.patch.set_facecolor("#0a0a0a"); ax.set_facecolor("#0a0a0a")
    ax.plot(d1.index, d1["Close"], color="#d4af37", lw=1.4)
    ax.fill_between(d1.index, d1["Close"], alpha=0.15, color="#d4af37")
    for lvl, c in [(summary["d1"]["high_max"], "#e74c3c"),
                   (summary["d1"]["low_min"], "#2ecc71")]:
        ax.axhline(lvl, color=c, ls="--", lw=0.9, alpha=0.8)
        ax.text(d1.index[10], lvl * 1.02, f"{lvl:,.0f}", color=c, fontsize=10)
    ax.set_title("XAUUSD Spot D1 — 5 Tahun Terakhir (Dukascopy BID)\n"
                 "EDUKASI · BELUM TERBUKTI", color="#f5e6b8", fontsize=14)
    ax.tick_params(colors="#cccccc")
    for s in ax.spines.values():
        s.set_color("#444444")
    ax.grid(alpha=0.15, color="#888888")
    fig.tight_layout()
    (ROOT / "contoh").mkdir(exist_ok=True)
    fig.savefig(ROOT / "contoh" / "chart-5-tahun.png",
                facecolor=fig.get_facecolor())
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
