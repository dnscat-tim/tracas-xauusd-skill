#!/usr/bin/env python3
"""Unduh candle spot XAU/USD Dukascopy (BID) D1 + H1, 5 tahun terakhir.

Sumber: widget API publik Dukascopy (freeserv.dukascopy.com), instrumen
XAU/USD sisi BID. Ini data spot referensi, BUKAN harga broker mana pun;
spread dan eksekusi broker berbeda. Tanpa kunci API, tanpa rahasia.

Pakai:  python3 scripts/fetch_data.py [--years 5] [--out data]
Hasil:  data/xauusd_d1.csv, data/xauusd_h1.csv, data/MANIFEST.json
"""
import argparse
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import pandas as pd

HDRS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0 Safari/537.36",
    "Referer": "https://www.dukascopy.com/",
}
WIDGET_URL = (
    "https://freeserv.dukascopy.com/2.0/index.php?path=chart/json3"
    "&instrument={instrument}&offer_side={side}&interval={interval}"
    "&splits=true&stocks=true&limit={limit}&time_direction=P"
    "&timestamp={ts}&jsonp=_cb"
)


def _page(interval, end_ms, limit=5000, retries=5):
    url = WIDGET_URL.format(instrument=urllib.parse.quote("XAU/USD"), side="B",
                            interval=interval, limit=limit, ts=end_ms)
    req = urllib.request.Request(url, headers=HDRS)
    last = None
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=40) as resp:
                text = resp.read().decode("utf-8", "replace")
            payload = json.loads(text[text.index("(") + 1:text.rindex(")")])
            if not payload:
                return pd.DataFrame()
            arr = np.asarray(payload, dtype=float)
            idx = pd.to_datetime(arr[:, 0].astype(np.int64), unit="ms", utc=True)
            df = pd.DataFrame({"Open": arr[:, 1], "High": arr[:, 2],
                               "Low": arr[:, 3], "Close": arr[:, 4],
                               "Volume": arr[:, 5]}, index=idx)
            return df.sort_index()
        except (urllib.error.URLError, TimeoutError, ConnectionError,
                OSError, ValueError) as e:
            last = e
            time.sleep(2.0 * (attempt + 1))
    raise RuntimeError(f"widget {interval} @{end_ms}: {last}")


def download(interval, start, end):
    start_ms = int(pd.Timestamp(start, tz="UTC").timestamp() * 1000)
    cursor = int(pd.Timestamp(end, tz="UTC").timestamp() * 1000)
    pages = []
    while cursor > start_ms:
        page = _page(interval, cursor)
        if page.empty:
            break
        pages.append(page)
        oldest = int(page.index[0].timestamp() * 1000)
        print(f"  {interval}: {page.index[0]:%Y-%m-%d %H:%M} "
              f"({sum(len(p) for p in pages):,} bar)", flush=True)
        if oldest >= cursor:
            break
        cursor = oldest
        time.sleep(0.3)
    if not pages:
        raise RuntimeError(f"tidak ada data {interval}")
    out = pd.concat(pages)
    out = out[~out.index.duplicated(keep="last")].sort_index()
    return out[(out.index >= pd.Timestamp(start, tz="UTC"))
               & (out.index < pd.Timestamp(end, tz="UTC"))]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--years", type=float, default=5)
    ap.add_argument("--out", default="data")
    args = ap.parse_args()

    end = datetime.now(timezone.utc).date() + timedelta(days=1)
    start = end - timedelta(days=int(365.25 * args.years))
    outdir = Path(args.out)
    outdir.mkdir(parents=True, exist_ok=True)
    manifest = {
        "source": "Dukascopy XAU/USD BID spot, widget API publik "
                  "(freeserv.dukascopy.com)",
        "note": "Data spot referensi, bukan harga broker; spread/eksekusi "
                "broker berbeda. Edukasi, BELUM TERBUKTI, bukan saran transaksi.",
        "fetched_utc": datetime.now(timezone.utc).isoformat(),
        "window": {"start": str(start), "end_exclusive": str(end)},
        "files": {},
    }
    for interval, name in (("1DAY", "xauusd_d1"), ("1HOUR", "xauusd_h1")):
        print(f"Unduh {interval} {start}..{end} ...", flush=True)
        df = download(interval, str(start), str(end))
        path = outdir / f"{name}.csv"
        df.to_csv(path, index_label="time_utc")
        manifest["files"][f"{name}.csv"] = {
            "rows": int(len(df)),
            "first": str(df.index[0]),
            "last": str(df.index[-1]),
            "close_first": float(df["Close"].iloc[0]),
            "close_last": float(df["Close"].iloc[-1]),
            "high_max": float(df["High"].max()),
            "low_min": float(df["Low"].min()),
        }
        print(f"  SIMPAN {path}: {len(df)} bar {df.index[0]} .. {df.index[-1]}")
    (outdir / "MANIFEST.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print("MANIFEST.json tertulis.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
