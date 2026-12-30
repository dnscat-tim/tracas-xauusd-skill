---
name: tracas-xauusd-skill
description: Skill full trade XAUUSD TRACAS — mempelajari pergerakan emas spot 5 tahun terakhir (candle D1+H1 Dukascopy, fundamental FRED), struktur market, zona fresh/non-fresh/flip, sesi Asia/London/New York, fundamental yield-dolar-The Fed, dan gate backtest ketat sebelum strategi apa pun disebut terbukti. Edukasi, BELUM TERBUKTI, bukan saran transaksi, tanpa janji cuan.
---

# TRACAS XAUUSD Skill — Full Trade Emas 5 Tahun

Skill ini mempelajari pergerakan XAUUSD lima tahun terakhir sampai sekarang
dari data nyata, lalu mengubahnya menjadi cara membaca chart yang disiplin:
struktur dulu, zona bernomor, fundamental pendorong, sesi, skenario dengan
invalidasi — dan gate backtest yang menolak hampir semua klaim strategi.

**Label tetap: EDUKASI · BELUM TERBUKTI.** Skill ini alat baca dan alat uji,
bukan mesin sinyal, bukan saran beli/jual, tanpa janji cuan/profit/win rate.

## Data 5 tahun (sumber terverifikasi)

| Data | Sumber | Isi |
|---|---|---|
| Candle D1 + H1 XAU/USD spot BID | Dukascopy widget API publik (`freeserv.dukascopy.com`) | 31 Des 2021 – 30 Des 2026, D1 1.554 bar, H1 29.544 bar |
| Yield Treasury 10 th (DGS10) | FRED, Federal Reserve Bank of St. Louis | harian |
| Yield riil TIPS 10 th (DFII10) | FRED | harian |
| Indeks dolar broad (DTWEXBGS) | FRED | harian |
| Fed funds effective (DFF) | FRED | harian |

- Unduh ulang kapan pun: `python3 scripts/fetch_data.py` (tanpa kunci API).
- Analisis deskriptif: `python3 scripts/analyze_5y.py` →
  `data/ringkasan.json`, `data/zona_d1.csv`, `contoh/chart-5-tahun.png`.
- Batas jujur: data spot referensi Dukascopy, **bukan harga broker**;
  spread, sesi server, dan eksekusi broker berbeda. Volume Dukascopy bukan
  volume pasar terpusat. Lima tahun ini didominasi satu tren naik besar
  lalu koreksi dalam — statistiknya dibentuk rezim itu dan bisa sangat
  berbeda di rezim lain.

## Yang dipelajari dari 5 tahun pergerakan

Angka persis ada di `data/ringkasan.json` dan `docs/HASIL-ANALISIS-5-TAHUN.md`
(dihasilkan skrip dari data, bukan karangan). Kerangka bacanya:

1. **Era besar**: bear & chop 2022 (puncak ±$2.070 → bottom $1.614,71),
   recovery 2023, breakout di atas $2.070 akhir 2023, rally 2024 ke
   ±$2.790, rally vertikal 2025, blow-off ke puncak $5.596,81
   (28 Jan 2026), koreksi 2026 ke kisaran $3.500-an. Arah tren dominan
   mengalahkan level: di tahun tren vertikal, supply hampir tidak berfungsi.
2. **Struktur market**: swing pivot 5 kiri-kanan di D1; fase UP = HH-HL,
   DOWN = LH-LL, selain itu RANGE; BOS searah tren, CHoCH melawan struktur.
   Label fase D1 lag 2–8 minggu — jangan pakai untuk timing; konfirmasi
   pergantian tren di H1.
3. **Zona supply/demand**: kotak dari swing signifikan, level ±0,25×ATR(14).
   Pelajaran terpenting 5 tahun: **kotak lebih sering jebol daripada
   bertahan** pada sentuhan pertama (35,0% pada 155 kotak semua swing; 28,8% pada 74 kotak swing signifikan studi sebelumnya).
   Zona adalah level yang belum teruji, bukan prediksi pantulan.
4. **Zona fresh / non-fresh / flip**: fresh = belum pernah dites sejak
   terbentuk; non-fresh = sudah dites (makin sering dites makin lemah);
   flip = demand jebol menjadi supply (SBR) atau sebaliknya (RBS).
   Selalu sebut jumlah tes dan FVG/imbalance yang belum terisi.
5. **Sesi (WIB)**: Asia 06.00–14.00 cenderung range sempit; London
   14.00–19.30 mulai menggerakkan; New York 19.30–24.00 range terbesar,
   terutama menit rilis data AS. Angka range rata-rata per sesi ada di
   ringkasan — pakai untuk menilai apakah stop realistis, bukan untuk
   meramal arah.
6. **Volatilitas berubah rezim**: ATR D1 dan range harian rata-rata naik
   berkali lipat dari 2022 ke 2026. Stop tetap dalam dolar yang cocok di
   2022 akan jadi noise di 2026. Ukur semua jarak dalam ATR/R.

## Fundamental: yield, dolar, The Fed (wajib satu bacaan)

Analisa teknikal tanpa fundamental adalah bacaan setengah. Setiap analisa
wajib menyebut pendorong terverifikasi dan menghubungkannya ke level:

- **Yield nominal & riil AS naik** → emas (tanpa bunga) makin mahal
  dipegang → pantulan cenderung dijual di retest, demand beruntun rapuh.
  Yield riil turun → reclaim zona jauh lebih masuk akal.
- **Dolar menguat (DXY/broad)** → emas dalam dolar tertekan; dolar melemah
  memberi ruang naik walau yield datar.
- **Jalur The Fed**: odds kenaikan/penurunan bunga (CME FedWatch), risalah
  FOMC, data inflasi (CPI/PCE) dan tenaga kerja menggerakkan yield lebih
  dulu, harga emas mengikuti.
- **Minyak & geopolitik**: minyak naik menghidupkan takut inflasi (efek
  bunga bisa mengalahkan safe haven); krisis akut bisa membalik urutan itu.
- Korelasi 5 tahun emas vs tiap seri FRED dihitung skrip (level dan
  perubahan harian). Korelasi level tinggi dalam tren besar **bukan** bukti
  sebab-akibat harian; korelasi perubahan harian jauh lebih kecil dan
  itulah yang relevan untuk hari berjalan.

Jangan menyebut gerakan hanya "price action" bila pendorong fundamentalnya
diketahui. Bila tidak ditemukan sesudah dicek, katakan apa adanya.

## Cara membaca chart (format tetap)

1. Bias H4, keputusan H1, pemicu M15. Sebut harga spot segar + jam cek WIB.
2. Zona bernomor (#1, #2, …): tipe, rentang, fresh/non-fresh/flip, jumlah
   tes, FVG. Zona sama persis antara gambar dan teks.
3. Pola candle berkode dengan jam dan harga persis; pola tanpa konfirmasi
   close bukan pemicu.
4. Tiga skenario BULL/BASE/BEAR, bobot persen subjektif total 100%, target
   bertahap, **invalidasi tertulis** (level close H1 pembatal tiap skenario).
   BASE adalah skenario, bukan zona.
5. Fundamental pendorong + katalis rilis terdekat (jam WIB) dan bagaimana ia
   mengubah bobot skenario.
6. Fokus tunggu satu: level, pemicu, pembatal, risiko gap. Di tengah zona
   jawabannya TUNGGU.
7. Label EDUKASI · BELUM TERBUKTI, bukan perintah entry, jangan tiru lot
   siapa pun.

## Gate backtest (tanpa kompromi, satu rujukan)

Gate dan aturan swarm hanya dirujuk dari satu sumber kebenaran:
repo **tracas-swarm-xauusd**, berkas `docs/GATE.md` dan
`swarm/aturan.py` (https://github.com/dnscat-tim/tracas-swarm-xauusd).
Skill ini tidak menyalin angkanya sendiri agar tidak bergeser.
Pemeriksa lokal `scripts/backtest_gate.py` adalah cermin persis
rujukan itu dan diuji terhadapnya di `tests/test_gate.py`.

Strategi apa pun dari skill ini **BELUM TERBUKTI** sampai lolos gate
rujukan tersebut; auto trade Paper saja, Live terkunci. Parameter
dikunci sebelum melihat out-of-sample; walk-forward 12 bulan latih
→ 3 bulan uji; Monte Carlo 1.000 reshuffle, laporkan drawdown
persentil-95. Keadaan terakhir 30 Des 2026: swarm gagal gate
(OOS PF 1,105, t 1,43).

Bukti independen yang harus diingat: pengujian ratusan varian strategi emas
intraday (trend, breakout opening-range, mean-reversion RSI, SMC/OB/Fib)
berulang kali gagal gate sesudah biaya. Base rate regulator: mayoritas akun
CFD retail merugi. Klaim vendor tanpa trade log ditolak sebagai bukti.

## Risiko

- Risiko per trade 0,5–2% (umumnya 1%); portfolio heat ≤ 6%; Kelly penuh
  dilarang (maksimal ¼–½ Kelly dan tetap dibatasi 1–2%).
- Akun kecil: stop harus di luar noise sesi berjalan; bila anggaran risiko
  memaksa stop di dalam noise, jawabannya timeframe lebih besar atau tidak
  trade — bukan lot lebih besar.
- Jangan deposit uang pinjaman/rumah tangga untuk mengejar margin call.
- Sinyal demo tidak boleh ditiru lotnya di akun nyata; angka risiko yang
  ditulis harus sama dengan setelan terpasang.

## Berkas repo

- `SKILL.md` — skill ini.
- `README.md` — pintu masuk + contoh.
- `scripts/fetch_data.py` — unduh candle 5 tahun Dukascopy.
- `scripts/analyze_5y.py` — analisis deskriptif + fundamental FRED + chart.
- `scripts/backtest_gate.py` — pemeriksa gate.
- `data/` — candle, seri FRED, `MANIFEST.json`, `ringkasan.json`, `zona_d1.csv`.
- `docs/` — hasil analisis, fundamental, sesi & risiko.
- `contoh/` — chart 5 tahun + video contoh bergerak+audio.
- `tests/` — uji gate.

Lisensi MIT. Data Dukascopy/FRED milik penyedianya masing-masing; repo ini
menyimpan salinan untuk riset edukasi dengan atribusi sumber.
