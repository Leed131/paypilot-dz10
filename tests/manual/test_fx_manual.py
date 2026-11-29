"""Ручний baseline L11 (крок 1). Пишіть тести тут, асистента не відкривайте.

Модуль під тестом: app/engines/fx.py — функція fx.quote(...).
Очікувані значення беріть із таблиці тарифів app/engines/policy.py,
а не з виводу самої функції.

    fx.quote(amount, from_currency, to_currency, tier, allowance_used_eur=0.0)
    tier: "tier1" | "tier2" | "tier3"
    повертає FxQuote: spread_pct, allowance_applied, gross_amount,
                      spread_amount, final_amount, ...
"""
import pytest

from app.engines import fx



def test_tier3_exchange_within_5000_eur_allowance_has_no_commission():
    # 500 EUR → USD, tier3, ліміт ще не використаний
    # 500 / 0.92 = 543.4782609 USD
    # 500 EUR < ліміту tier3 (5000 EUR) → комісії немає
    result = fx.quote(500, "EUR", "USD", "tier3", allowance_used_eur=0.0)
    assert result.gross_amount == pytest.approx(543.4782609)
    assert result.spread_amount == 0
    assert result.final_amount == pytest.approx(543.4782609)


def test_tier1_over_allowance_charges_1_5_pct_on_whole_amount():
    # 1000 GBP → EUR, tier1: 1000 × 1.17 = 1170 EUR > ліміту 500 → спред 1.5 % на всю суму
    # spread: 1170 × 1.5 % = 17.55 EUR; final: 1170 − 17.55 = 1152.45 EUR
    result = fx.quote(1000, "GBP", "EUR", "tier1")
    assert result.allowance_applied is False
    assert result.spread_pct == 1.5
    assert result.gross_amount == pytest.approx(1170.00, abs=1e-6)
    assert result.spread_amount == pytest.approx(17.55, abs=1e-6)
    assert result.final_amount == pytest.approx(1152.45, abs=1e-6)


def test_tier2_over_allowance_charges_0_9_pct_on_whole_amount():
    # 2000 EUR → USD, tier2: 2000 EUR > ліміту 1000 → спред 0.9 %
    # gross: 2000 / 0.92 = 2173.913043 USD
    # spread: 2173.913043 × 0.9 % = 19.565217 USD; final: 2154.347826 USD
    result = fx.quote(2000, "EUR", "USD", "tier2")
    assert result.allowance_applied is False
    assert result.spread_pct == 0.9
    assert result.gross_amount == pytest.approx(2173.913043, abs=1e-6)
    assert result.spread_amount == pytest.approx(19.565217, abs=1e-6)
    assert result.final_amount == pytest.approx(2154.347826, abs=1e-6)


def test_tier2_exactly_at_1000_eur_allowance_is_still_free():
    # межа: використано 900 + обмін 100 = рівно 1000 EUR, ліміт tier2 → ще безкоштовно
    # gross: 100 / 1.17 = 85.470085 GBP
    result = fx.quote(100, "EUR", "GBP", "tier2", allowance_used_eur=900.0)
    assert result.allowance_applied is True
    assert result.spread_amount == 0
    assert result.final_amount == pytest.approx(85.470085, abs=1e-6)


def test_tier2_allowance_used_up_next_exchange_is_charged():
    # друга сторона межі: ліміт 1000 EUR уже вичерпано → спред 0.9 % на 100 EUR
    # gross: 100 / 1.17 = 85.470085 GBP
    # spread: 85.470085 × 0.9 % = 0.769231 GBP; final: 84.700855 GBP
    result = fx.quote(100, "EUR", "GBP", "tier2", allowance_used_eur=1000.0)
    assert result.allowance_applied is False
    assert result.spread_amount == pytest.approx(0.769231, abs=1e-6)
    assert result.final_amount == pytest.approx(84.700855, abs=1e-6)


def test_cross_rate_chf_to_pln_goes_through_eur():
    # 1000 CHF → PLN, tier3: 1000 × 1.05 = 1050 EUR < ліміту 5000 → без комісії
    # gross: 1000 × 1.05 / 0.23 = 4565.217391 PLN
    result = fx.quote(1000, "CHF", "PLN", "tier3")
    assert result.allowance_applied is True
    assert result.gross_amount == pytest.approx(4565.217391, abs=1e-6)
    assert result.final_amount == pytest.approx(4565.217391, abs=1e-6)