# TRACAS XAUUSD Skill — Full Trade Emas 5 Tahun

Skill lengkap mempelajari pergerakan **XAUUSD lima tahun terakhir sampai
sekarang** dari data nyata: candle D1+H1 spot Dukascopy, fundamental FRED
(yield, yield riil, dolar, fed funds), struktur market, zona
fresh/non-fresh/flip, sesi Asia/London/New York, dan gate backtest ketat.

**EDUKASI · BELUM TERBUKTI** — alat baca dan alat uji, bukan sinyal, bukan
saran beli/jual, tanpa janji cuan.

![Chart XAUUSD 5 tahun](contoh/chart-5-tahun.png)

## Temuan 5 tahun (31 Des 2021 – 30 Des 2026)

- $1.829,06 → $3.540,78 (**+93,58%**), puncak $5.596,81 (28 Jan 2026),
  dasar $1.614,71 (28 Sep 2022), drawdown terbesar −35,81%.
- **Zona lebih sering jebol daripada bertahan**: 42 dari 120 kotak D1 yang
  tersentuh bertahan (35,0%). Zona fresh bukan janji pantulan.
- Range harian rata-rata naik ±$22 (2022) → ±$103 (2026): stop harus
  diukur dalam ATR/R, bukan dolar tetap.
- Sesi New York bergerak ±1,5× Asia per jam (range H1 rata-rata $13,85
  vs $8,91).
- Perubahan harian emas berkorelasi negatif dengan yield 10 th (−0,250),
  yield riil (−0,269), dan dolar broad (−0,359): fundamental dan teknikal
  wajib satu bacaan.

Detail: [`docs/HASIL-ANALISIS-5-TAHUN.md`](docs/HASIL-ANALISIS-5-TAHUN.md) ·
Skill: [`SKILL.md`](SKILL.md)

## Pakai

```bash
pip install pandas numpy matplotlib
python3 scripts/fetch_data.py      # unduh candle 5 tahun Dukascopy
python3 scripts/analyze_5y.py      # analisis + fundamental FRED + chart
python3 scripts/backtest_gate.py trades.csv   # pemeriksa gate strategi
python3 -m pytest tests/ -q
```

## Gate backtest (tanpa kompromi)

Strategi hanya lolos bila **semua** terpenuhi pada trade out-of-sample:
(n ≥ 231 dan PF ≥ 1,2) atau (n ≥ 100 dan PF ≥ 1,30); t-stat ≥ 2;
expectancy > 0 pada biaya 2×; tetap positif tanpa 10 trade terbaik.
Di luar itu vonisnya **BELUM TERBUKTI**.

## Contoh

Video contoh bergerak+audio: `contoh/contoh-tracas-xauusd-skill.mp4`
(chart 5 tahun berjalan, zona, sesi, fundamental, gate).

## Lisensi & sumber

Kode MIT. Data candle © Dukascopy, seri fundamental © FRED/Federal Reserve
Bank of St. Louis — salinan riset edukasi dengan atribusi. Data spot
referensi, bukan harga broker mana pun.

Dibuat oleh **TRACAS** — dimastrader.web.id
