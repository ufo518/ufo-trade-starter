from __future__ import annotations

from datetime import datetime
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from starter.zero_lookahead_guard import (
    Bar,
    calc_price_limits,
    demo_sma,
    verify_zero_lookahead,
)


def test_ashare_price_limit_rules() -> None:
    assert calc_price_limits(10.00, "600000", "浦发银行") == (11.00, 9.00)
    assert calc_price_limits(206.41, "300750", "宁德时代") == (247.69, 165.13)
    assert calc_price_limits(100.00, "688981", "中芯国际") == (120.00, 80.00)
    assert calc_price_limits(10.00, "832566", "北证示例") == (13.00, 7.00)
    assert calc_price_limits(10.00, "000001", "*ST风险") == (10.50, 9.50)


def test_zero_lookahead_guard_passes_for_causal_indicator() -> None:
    bars = [
        Bar(datetime(2026, 12, d, 15, 0), 10 + d, 11 + d, 9 + d, 10.5 + d, 1000)
        for d in range(1, 10)
    ]
    cutoff = datetime(2026, 12, 6, 15, 0)
    assert verify_zero_lookahead(bars, lambda bs, t: demo_sma(bs, t, 5), cutoff) is True


def test_zero_lookahead_guard_catches_leaky_indicator() -> None:
    bars = [
        Bar(datetime(2026, 12, d, 15, 0), 10 + d, 11 + d, 9 + d, 10.5 + d, 1000)
        for d in range(1, 10)
    ]
    cutoff = datetime(2026, 12, 6, 15, 0)
    # Intentionally leaky function that uses bars[-1] ignoring `as_of`
    assert verify_zero_lookahead(bars, lambda bs, _t: bs[-1].close, cutoff) is False
