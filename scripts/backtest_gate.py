#!/usr/bin/env python3
"""Gate validasi strategi XAUUSD TRACAS — pemeriksa, bukan mesin sinyal.

Cermin persis satu rujukan: tracas-swarm-xauusd docs/GATE.md +
swarm/aturan.py. Ubah angka hanya di rujukan itu, lalu samakan sini.

Sebuah strategi hanya boleh disebut lolos bila SEMUA terpenuhi:
  (n OOS >= 231 DAN PF OOS >= 1,2) ATAU (n OOS >= 100 DAN PF OOS >= 1,30)
  DAN t-stat expectancy >= 2
  DAN expectancy > 0 pada biaya 2x
  DAN hasil tetap positif tanpa 10 trade terbaik
Di luar itu vonisnya BELUM TERBUKTI. Gate lama "n>=100 + PF>=1,2 + t>=2"
tidak koheren secara matematis (t pada n=100 hanya ~0,9-1,3 pada PF 1,2),
karena itu ambang di atas yang dipakai.

Pakai: python3 scripts/backtest_gate.py trades.csv
  trades.csv kolom: pnl_r (hasil per trade dalam R, sesudah biaya),
  opsional pnl_r_biaya2x. Hanya trade OUT-OF-SAMPLE yang dimasukkan.
"""
import argparse
import json
import math
import sys

import numpy as np
import pandas as pd


def verdict(pnl_r, pnl_r_2x=None):
    r = np.asarray(pnl_r, dtype=float)
    r = r[~np.isnan(r)]
    n = len(r)
    wins, losses = r[r > 0], r[r < 0]
    pf = float(wins.sum() / -losses.sum()) if len(losses) and losses.sum() != 0 \
        else float("inf")
    exp = float(r.mean()) if n else 0.0
    sd = float(r.std(ddof=1)) if n > 1 else 0.0
    t = exp / (sd / math.sqrt(n)) if n > 1 and sd > 0 else 0.0
    exp2 = float(np.mean(pnl_r_2x)) if pnl_r_2x is not None else None
    without10 = float(np.sort(r)[:-10].sum()) if n > 10 else float(r.sum())
    checks = {
        "sampel_pf": (n >= 231 and pf >= 1.2) or (n >= 100 and pf >= 1.30),
        "t_stat>=2": t >= 2,
        "expectancy_biaya2x>0": (exp2 is not None and exp2 > 0),
        "positif_tanpa_10_terbaik": without10 > 0,
    }
    return {
        "n_oos": n, "profit_factor": round(pf, 3),
        "win_rate_%": round(100 * len(wins) / n, 1) if n else 0,
        "expectancy_R": round(exp, 4), "sd_R": round(sd, 4),
        "t_stat": round(t, 3),
        "expectancy_biaya2x_R": round(exp2, 4) if exp2 is not None else None,
        "total_R_tanpa_10_terbaik": round(without10, 3),
        "cek": checks,
        "vonis": "LOLOS GATE" if all(checks.values()) else "BELUM TERBUKTI",
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv", help="CSV trade OOS dengan kolom pnl_r")
    args = ap.parse_args()
    df = pd.read_csv(args.csv)
    if "pnl_r" not in df.columns:
        print("Kolom pnl_r tidak ditemukan.", file=sys.stderr)
        return 2
    pnl2 = df["pnl_r_biaya2x"].values if "pnl_r_biaya2x" in df.columns else None
    print(json.dumps(verdict(df["pnl_r"].values, pnl2),
                     indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
