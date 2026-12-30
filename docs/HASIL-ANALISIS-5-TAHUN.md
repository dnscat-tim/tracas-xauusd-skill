# Hasil Analisis XAUUSD 5 Tahun Terakhir

**EDUKASI · BELUM TERBUKTI** — deskriptif dari data, bukan sinyal, bukan
backtest strategi, bukan saran transaksi.

Sumber: candle spot XAU/USD BID Dukascopy (widget API publik), 31 Des 2021 –
29 Des 2026 (D1 1.554 bar), H1 29.544 bar sampai 30 Des 2026 02.00 UTC.
Fundamental: FRED (Federal Reserve Bank of St. Louis). Semua angka dihasilkan
`scripts/analyze_5y.py` dan tersimpan di `data/ringkasan.json`.

## Gambaran besar

- Close awal **$1.829,06** → close terakhir **$3.540,78** (**+93,58%**).
- Puncak **$5.596,81** (28 Jan 2026); dasar **$1.614,71** (28 Sep 2022).
- Drawdown terbesar dari puncak berjalan **−35,81%** (puncak 28 Jan 2026 →
  lembah 20 Nov 2026).
- Volatilitas harian (SD return D1) **1,116%**; ATR(14) D1 terakhir **$75,44**.

## Per tahun

| Tahun | Return | High | Low | ATR rata-rata | Range harian rata-rata |
|---|---|---|---|---|---|
| 2022 | −0,28% | 2.070,36 | 1.614,71 | 22,28 | 22,33 |
| 2023 | +12,91% | 2.145,14 | 1.804,59 | 20,82 | 20,86 |
| 2024 | +27,23% | 2.790,01 | 1.984,09 | 28,51 | 28,53 |
| 2025 | +64,51% | 4.549,72 | 2.614,36 | 51,70 | 53,33 |
| 2026 | −18,11% | 5.596,81 | 3.426,41 | 103,89 | 102,63 |

Pelajaran: range harian rata-rata naik dari ±$22 (2022) menjadi ±$103 (2026).
Stop tetap dalam dolar tidak bisa dipakai lintas rezim; ukur dalam ATR/R.

## Zona supply/demand D1

Metode: swing pivot 5, kotak level ±0,25×ATR(14), sentuhan pertama dinilai
5 bar ke depan (jebol = close menembus sisi jauh; bertahan = pantulan
≥1×ATR). 155 kotak semua swing ter-dedup:

- Tersentuh 120, **bertahan 42 (35,0%)**, jebol 73, netral 5,
  belum tersentuh 35.
- Studi swing signifikan sebelumnya (74 kotak): bertahan 28,8%.

Kesimpulan jujur: **zona lebih sering jebol daripada bertahan.** Zona fresh
adalah level belum teruji, bukan janji pantulan. Tanpa konfirmasi close dan
fundamental searah, bertaruh pantulan melawan angka ini.

## Sesi (H1, WIB)

| Sesi | Bar | Range rata-rata | Gerak absolut rata-rata |
|---|---|---|---|
| Asia 06.00–14.00 | 10.315 | $8,91 | $4,45 |
| London 14.00–19.30 | 7.733 | $9,44 | $4,55 |
| New York 19.30–24.00 | 5.155 | $13,85 | $6,71 |
| Dini hari 00.00–06.00 | 6.341 | $7,97 | $3,86 |

New York bergerak ±1,5× Asia per jam. Menit rilis data AS adalah bagian
paling berbahaya dari sesi itu: jangan entry di spike menit pertama.

## Fundamental (FRED) vs emas

| Seri | Awal | Akhir | Korelasi level | Korelasi perubahan harian |
|---|---|---|---|---|
| DGS10 yield 10 th | 1,52% (31 Des 2021) | 5,04% (28 Des 2026) | +0,522 | **−0,250** |
| DFII10 yield riil | −1,04% | 2,87% | +0,506 | **−0,269** |
| DTWEXBGS dolar broad | 115,41 | 125,37 | −0,120 | **−0,359** |
| DFF fed funds | 0,07% | 4,14% | +0,056 | −0,022 |

Baca dengan benar: korelasi **level** positif untuk yield karena emas dan
yield sama-sama naik dalam tren besar 5 tahun — itu bukan hubungan harian.
Korelasi **perubahan harian** negatif untuk yield, yield riil, dan dolar:
pada hari yield/dolar naik, emas cenderung turun, dan sebaliknya. Itulah
jalur fundamental yang dipakai membaca kenapa zona jebol atau bertahan.

## Batas

Data spot referensi, bukan harga broker. Satu rezim tren besar mendominasi
sampel. Statistik deskriptif bukan win rate strategi: tidak ada entry, SL,
TP, biaya, atau sizing di pengukuran ini. Strategi apa pun tetap
**BELUM TERBUKTI** sampai lolos gate di `SKILL.md`.
