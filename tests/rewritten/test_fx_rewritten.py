"""Five rewritten functions transcribed from the participant's updated PDF.

Sources: G-01, G-11, G-16, G-23 and G-24 in reviewed-round-rewiew.pdf.
ChatGPT/Codex assembled this Python file, checked the numerical expectations,
and added rel=0 to make the stated absolute tolerance explicit.
Reported participant writing times are recorded separately in the review log.
"""

import pytest

from app.engines import fx


# R-01, from G-01.
def test_mid_rate_gbp_to_usd_matches_tariff_literal():
    assert fx.mid_rate("GBP", "USD") == pytest.approx(
        1.271739, rel=0, abs=1e-6
    )


# R-02, from G-11.
def test_quote_over_allowance_tier1_charges_spread_on_whole_amount():
    q = fx.quote(1500.0, "EUR", "USD", "tier1")
    assert q.allowance_applied is False
    assert q.spread_pct == 1.5
    assert q.gross_amount == pytest.approx(1630.434783, rel=0, abs=1e-6)
    assert q.spread_amount == pytest.approx(24.456522, rel=0, abs=1e-6)
    assert q.final_amount == pytest.approx(1605.978261, rel=0, abs=1e-6)


# R-03, from G-23. Parametrization is one function and four cases.
@pytest.mark.parametrize(
    "transfer_type, flat, pct, total",
    [
        ("internal", 0.0, 0.0, 0.00),
        ("sepa", 0.35, 0.0, 0.35),
        ("swift", 15.0, 0.3, 15.75),
        ("card", 0.0, 1.2, 3.00),
    ],
)
def test_transfer_fee_for_250_eur_matches_tariff(transfer_type, flat, pct, total):
    result = fx.transfer_fee(250.0, transfer_type)
    assert result["transfer_type"] == transfer_type
    assert result["amount_eur"] == 250.0
    assert result["flat_fee_eur"] == flat
    assert result["percent_fee"] == pct
    assert result["total_fee_eur"] == total


# R-04, from G-24.
def test_transfer_fee_zero_amount_swift_charges_only_flat_part():
    result = fx.transfer_fee(0.0, "swift")
    assert result["total_fee_eur"] == 15.00


# R-05, from G-16, added in the participant's latest PDF.
def test_partial_allowance_tier1_charges_spread_only_on_excess_half():
    q = fx.quote(
        100.0, "EUR", "USD", "tier1",
        allowance_used_eur=450.0, partial_allowance=True,
    )
    assert q.allowance_applied is False
    assert q.gross_amount == pytest.approx(108.695652, rel=0, abs=1e-6)
    assert q.spread_amount == pytest.approx(0.815217, rel=0, abs=1e-6)
