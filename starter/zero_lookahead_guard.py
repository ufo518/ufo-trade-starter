"""
UFO-TRADE Open-Core Starter:
A-Share Price-Limit Rules & Zero-Look-Ahead Guard (Zero External Dependencies)
============================================================================
Demonstrates two foundational engineering invariants of UFO-TRADE:
1. Exact A-share board limit-up / limit-down pricing (half-up to 0.01 RMB).
2. Strict `as_of` truncation and automated zero-look-ahead regression verification.

Disclaimer: Pure software engineering utility for historical data analysis.
Not financial or investment advice.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from typing import Any, Callable, Sequence


@dataclass(frozen=True)
class Bar:
    ts: datetime
    open: float
    high: float
    low: float
    close: float
    volume: float


def detect_ashare_limit_ratio(symbol: str, name: str = "") -> float:
    """Return exact A-share daily price-limit ratio by board and ST status."""
    clean_name = name.upper().replace(" ", "")
    if "ST" in clean_name:
        return 0.05
    code = "".join(ch for ch in symbol if ch.isdigit())
    if code.startswith(("300", "301", "688", "689")):
        return 0.20  # ChiNext / STAR
    if code.startswith(("8", "4", "92")):
        return 0.30  # Beijing Stock Exchange (BSE)
    return 0.10      # Main board (SH 60xxxx / SZ 00xxxx)


def round_fen(price: float) -> float:
    """Round price using A-share standard half-up rule to 2 decimal places (fen)."""
    return float(Decimal(str(price)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def calc_price_limits(pre_close: float, symbol: str, name: str = "") -> tuple[float, float]:
    """Compute exact (limit_up_price, limit_down_price) for A-share equities."""
    ratio = detect_ashare_limit_ratio(symbol, name)
    up = round_fen(pre_close * (1.0 + ratio))
    down = round_fen(pre_close * (1.0 - ratio))
    return up, down


def truncate_as_of(bars: Sequence[Bar], as_of: datetime | None) -> list[Bar]:
    """Physically drop any bar strictly newer than `as_of` to prevent look-ahead bias."""
    if as_of is None:
        return list(bars)
    return [b for b in bars if b.ts <= as_of]


def verify_zero_lookahead(
    bars: Sequence[Bar],
    compute_fn: Callable[[Sequence[Bar], datetime], Any],
    as_of: datetime,
) -> bool:
    """
    Regression check: append extreme synthetic future bars after `as_of`,
    re-run `compute_fn`, and assert the historical output at `as_of` is identical.
    """
    base_result = compute_fn(bars, as_of)
    last = bars[-1]
    poisoned = list(bars) + [
        Bar(
            ts=datetime(as_of.year + 1, 1, 2, 15, 0),
            open=last.close * 3.0,
            high=last.close * 4.0,
            low=last.close * 0.2,
            close=last.close * 3.5,
            volume=last.volume * 50.0,
        )
    ]
    poisoned_result = compute_fn(poisoned, as_of)
    return base_result == poisoned_result


def demo_sma(bars: Sequence[Bar], as_of: datetime, window: int = 5) -> float | None:
    """Example causal SMA indicator obeying `as_of` truncation."""
    valid = truncate_as_of(bars, as_of)
    if len(valid) < window:
        return None
    return round(sum(b.close for b in valid[-window:]) / window, 4)


if __name__ == "__main__":
    for sym, nm, pre in [
        ("600519", "贵州茅台", 1500.00),
        ("300750", "宁德时代", 206.41),
        ("688981", "中芯国际", 88.50),
        ("832566", "梓橦宫", 12.34),
        ("000001", "*ST示例", 5.00),
    ]:
        up, dn = calc_price_limits(pre, sym, nm)
        print(f"{sym} {nm:6s} pre={pre:7.2f} -> 涨停 {up:7.2f} / 跌停 {dn:7.2f}")

    sample = [
        Bar(datetime(2026, 12, d, 15, 0), 10 + d * 0.1, 10.5 + d * 0.1, 9.8 + d * 0.1, 10.2 + d * 0.1, 10000)
        for d in range(1, 10)
    ]
    cutoff = datetime(2026, 12, 6, 15, 0)
    ok = verify_zero_lookahead(sample, lambda bs, t: demo_sma(bs, t, 5), cutoff)
    print(f"Zero-Look-Ahead Guard Passed @ {cutoff.date()}: {ok}")
