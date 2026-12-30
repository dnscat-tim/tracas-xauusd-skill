#!/usr/bin/env python3
"""Video contoh bergerak: chart XAUUSD 5 tahun digambar bertahap +
panel temuan, dimux dengan contoh/narasi-contoh.mp3 (satu suara)."""
import subprocess
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
d1 = pd.read_csv(ROOT / "data/xauusd_d1.csv", parse_dates=["time_utc"],
                 index_col="time_utc")
audio = ROOT / "contoh/narasi-contoh.mp3"
dur = float(subprocess.check_output(
    ["ffprobe", "-v", "error", "-show_entries", "format=duration",
     "-of", "csv=p=0", str(audio)]))
fps, frames = 24, int(dur * 24)

panels = [
    (0.00, "TRACAS XAUUSD SKILL\nFull Trade Emas 5 Tahun"),
    (0.18, "$1.829 → $3.541  (+93,58%)\nPuncak $5.596,81 · Dasar $1.614,71"),
    (0.42, "ZONA LEBIH SERING JEBOL\nBertahan hanya 35,0% sentuhan pertama"),
    (0.62, "SESI NEW YORK ±1,5× ASIA\nRange H1 $13,85 vs $8,91"),
    (0.78, "YIELD & DOLAR NAIK → EMAS TURUN\nKorelasi harian −0,25 s.d. −0,36"),
    (0.90, "GATE: ≥100 TRADE OOS · PF · t ≥ 2\nEDUKASI · BELUM TERBUKTI"),
]

tmp = ROOT / "contoh" / "_frames"
tmp.mkdir(exist_ok=True)
for f in range(frames):
    p = f / max(frames - 1, 1)
    n = max(2, int(len(d1) * min(p * 1.15, 1.0)))
    fig, ax = plt.subplots(figsize=(12.8, 7.2), dpi=100)
    fig.patch.set_facecolor("#0a0a0a"); ax.set_facecolor("#0a0a0a")
    ax.plot(d1.index[:n], d1["Close"].iloc[:n], color="#d4af37", lw=1.6)
    ax.fill_between(d1.index[:n], d1["Close"].iloc[:n], alpha=0.15,
                    color="#d4af37")
    ax.set_xlim(d1.index[0], d1.index[-1])
    ax.set_ylim(1400, 6000)
    ax.tick_params(colors="#cccccc")
    for s in ax.spines.values():
        s.set_color("#444444")
    ax.grid(alpha=0.15, color="#888888")
    text = [t for start, t in panels if p >= start][-1]
    ax.set_title(text, color="#f5e6b8", fontsize=20, fontweight="bold",
                 pad=16)
    fig.text(0.5, 0.02, "TRACAS · dimastrader.web.id · EDUKASI · BELUM TERBUKTI",
             ha="center", color="#d4af37", fontsize=12)
    fig.tight_layout(rect=[0, 0.05, 1, 0.96])
    fig.savefig(tmp / f"{f:04d}.png", facecolor=fig.get_facecolor())
    plt.close(fig)

out = ROOT / "contoh/contoh-tracas-xauusd-skill.mp4"
subprocess.run(["ffmpeg", "-y", "-framerate", str(fps), "-i",
                str(tmp / "%04d.png"), "-i", str(audio),
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(fps),
                "-c:a", "aac", "-shortest", str(out)],
               check=True, capture_output=True)
for f in tmp.glob("*.png"):
    f.unlink()
tmp.rmdir()
print(out, f"{dur:.1f}s")
