import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from backtest_gate import verdict  # noqa: E402


def test_sampel_kecil_belum_terbukti():
    v = verdict([2.0] * 20 + [-1.0] * 4)
    assert v["vonis"] == "BELUM TERBUKTI"
    assert v["cek"]["sampel_pf"] is False


def test_tanpa_biaya2x_tidak_lolos():
    rng = np.random.default_rng(42)
    r = rng.choice([2.0, -1.0], size=300, p=[0.45, 0.55])
    v = verdict(r)  # tanpa pnl biaya 2x
    assert v["cek"]["expectancy_biaya2x>0"] is False
    assert v["vonis"] == "BELUM TERBUKTI"


def test_edge_kuat_lolos():
    rng = np.random.default_rng(7)
    r = rng.choice([2.0, -1.0], size=400, p=[0.5, 0.5])
    v = verdict(r, r - 0.05)
    assert v["profit_factor"] > 1.3
    assert v["vonis"] == "LOLOS GATE"


def test_rugi_belum_terbukti():
    rng = np.random.default_rng(1)
    r = rng.choice([1.0, -1.0], size=300, p=[0.4, 0.6])
    assert verdict(r, r - 0.05)["vonis"] == "BELUM TERBUKTI"
