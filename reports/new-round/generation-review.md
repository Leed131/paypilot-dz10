# Новий Generation Review Log

Рішення введені учасницею в терміналі. Авторство автоматично не доводиться.
Попереднє знайомство з AI-кодом і пояснення структури тестів у чаті зазначені; AI автоматизував журнал і таймер.
Додаткову допомогу учасниця записує в кожному рішенні. Час переписування вимірюється окремо.

**Джерело:** `tests/generated/test_fx_generated.py`; SHA-256 `c16d65d160ec625c7dae8b904a8b358d12b82796341ab35f763e09370c19433f`.
**Baseline:** `0a5283e21b6e20ca91627522170cf51af9eeed72`. **Статус рев’ю:** `in_progress`.

| Показник | Значення |
| --- | --- |
| Завершених записів | 0 / 23 |
| Хвилини завершених записів | 0.000000 |
| Відомі хвилини незавершених спроб | 0.000000 |
| Відомий підсумок рев’ю, хв | 0.000000 |
| Незавершені спроби з невідомим часом | 0 |

## Контекст з оригінального файла

```python
"""Згенеровані unit-тести для app/engines/fx.py.

Очікувані значення виводяться з app.engines.policy, тож тести
не залежать від конкретних чисел у політиці.
"""
import pytest

from app.engines import fx, policy

CURRENCIES = list(policy.RATES_TO_EUR)
CUR_A = CURRENCIES[0]
CUR_B = CURRENCIES[1] if len(CURRENCIES) > 1 else CURRENCIES[0]
TIER = next(iter(policy.TIERS))
ALLOWANCE = policy.FX_FREE_MONTHLY_ALLOWANCE_EUR[TIER]


def _amount_in(currency: str, eur: float) -> float:
    """Сума у валюті `currency`, що дорівнює `eur` євро."""
    return eur / policy.to_eur(1.0, currency)


# ---------- mid_rate ----------
```

### G-01 · `test_mid_rate_is_ratio_of_eur_rates`

```python
def test_mid_rate_is_ratio_of_eur_rates():
    expected = policy.RATES_TO_EUR[CUR_A] / policy.RATES_TO_EUR[CUR_B]
    assert fx.mid_rate(CUR_A, CUR_B) == pytest.approx(expected)
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-02 · `test_mid_rate_same_currency_is_one`

```python
def test_mid_rate_same_currency_is_one():
    assert fx.mid_rate(CUR_A, CUR_A) == pytest.approx(1.0)
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-03 · `test_mid_rate_inverse_pair`

```python
def test_mid_rate_inverse_pair():
    assert fx.mid_rate(CUR_A, CUR_B) * fx.mid_rate(CUR_B, CUR_A) == pytest.approx(1.0)
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-04 · `test_mid_rate_unknown_from_currency`

```python
def test_mid_rate_unknown_from_currency():
    with pytest.raises(ValueError, match="Unknown currency: XXX"):
        fx.mid_rate("XXX", CUR_A)
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-05 · `test_mid_rate_unknown_to_currency`

```python
def test_mid_rate_unknown_to_currency():
    with pytest.raises(ValueError, match="Unknown currency: YYY"):
        fx.mid_rate(CUR_A, "YYY")
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-06 · `test_quote_unknown_tier`

```python
def test_quote_unknown_tier():
    with pytest.raises(ValueError, match="Unknown tier"):
        fx.quote(100, CUR_A, CUR_B, "no-such-tier")
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-07 · `test_quote_unknown_currency`

```python
def test_quote_unknown_currency():
    with pytest.raises(ValueError, match="Unknown currency"):
        fx.quote(100, "XXX", CUR_B, TIER)
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-08 · `test_quote_within_allowance_has_no_spread`

```python
def test_quote_within_allowance_has_no_spread():
    amount = _amount_in(CUR_A, ALLOWANCE / 2)
    q = fx.quote(amount, CUR_A, CUR_B, TIER)
    assert q.allowance_applied is True
    assert q.spread_pct == 0.0
    assert q.spread_amount == 0.0
    assert q.final_amount == pytest.approx(q.gross_amount)
    assert q.gross_amount == pytest.approx(amount * fx.mid_rate(CUR_A, CUR_B))
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-09 · `test_quote_exactly_at_allowance_boundary_is_within`

```python
def test_quote_exactly_at_allowance_boundary_is_within():
    amount = _amount_in(CUR_A, ALLOWANCE)
    q = fx.quote(amount, CUR_A, CUR_B, TIER)
    # допускаємо похибку float: сума рівно на межі має вважатися в ліміті
    if policy.to_eur(amount, CUR_A) <= ALLOWANCE:
        assert q.allowance_applied is True
        assert q.spread_pct == 0.0
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-10 · `test_quote_zero_amount`

```python
def test_quote_zero_amount():
    q = fx.quote(0, CUR_A, CUR_B, TIER)
    assert q.allowance_applied is True
    assert q.gross_amount == 0
    assert q.final_amount == 0
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-11 · `test_quote_fields_echo_inputs`

```python
def test_quote_fields_echo_inputs():
    q = fx.quote(10, CUR_A, CUR_B, TIER, allowance_used_eur=1.5)
    assert q.from_currency == CUR_A
    assert q.to_currency == CUR_B
    assert q.amount == 10
    assert q.tier == TIER
    assert q.allowance_total_eur == ALLOWANCE
    assert q.allowance_used_before_eur == 1.5
    assert q.mid_rate == pytest.approx(fx.mid_rate(CUR_A, CUR_B))
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-12 · `test_quote_over_allowance_charges_tier_spread`

```python
def test_quote_over_allowance_charges_tier_spread():
    amount = _amount_in(CUR_A, ALLOWANCE * 2 + 100)
    q = fx.quote(amount, CUR_A, CUR_B, TIER)
    assert q.allowance_applied is False
    assert q.spread_pct == policy.FX_SPREAD_PCT[TIER]
    assert q.spread_amount == pytest.approx(q.gross_amount * q.spread_pct / 100)
    assert q.final_amount == pytest.approx(q.gross_amount - q.spread_amount)
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-13 · `test_quote_used_allowance_pushes_over_limit`

```python
def test_quote_used_allowance_pushes_over_limit():
    amount = _amount_in(CUR_A, 10)
    q = fx.quote(amount, CUR_A, CUR_B, TIER, allowance_used_eur=ALLOWANCE)
    assert q.allowance_applied is False
    assert q.spread_pct == policy.FX_SPREAD_PCT[TIER]
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-14 · `test_quote_spread_override_applies_when_over_limit`

```python
def test_quote_spread_override_applies_when_over_limit():
    amount = _amount_in(CUR_A, ALLOWANCE + 100)
    q = fx.quote(amount, CUR_A, CUR_B, TIER, spread_pct_override=2.5)
    assert q.spread_pct == 2.5
    assert q.spread_amount == pytest.approx(q.gross_amount * 0.025)
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-15 · `test_quote_spread_override_ignored_within_limit`

```python
def test_quote_spread_override_ignored_within_limit():
    amount = _amount_in(CUR_A, ALLOWANCE / 2)
    q = fx.quote(amount, CUR_A, CUR_B, TIER, spread_pct_override=5.0)
    assert q.spread_pct == 0.0
    assert q.spread_amount == 0.0
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-16 · `test_quote_spread_override_zero_is_respected`

```python
def test_quote_spread_override_zero_is_respected():
    amount = _amount_in(CUR_A, ALLOWANCE + 100)
    q = fx.quote(amount, CUR_A, CUR_B, TIER, spread_pct_override=0.0)
    assert q.spread_pct == 0.0
    assert q.final_amount == pytest.approx(q.gross_amount)
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-17 · `test_partial_allowance_charges_only_excess`

```python
def test_partial_allowance_charges_only_excess():
    used = ALLOWANCE / 2
    remaining = ALLOWANCE - used
    amount_eur = remaining + 100
    amount = _amount_in(CUR_A, amount_eur)
    q = fx.quote(amount, CUR_A, CUR_B, TIER, allowance_used_eur=used,
                 partial_allowance=True, spread_pct_override=1.0)
    assert q.allowance_applied is False
    real_eur = policy.to_eur(amount, CUR_A)
    share = (real_eur - remaining) / real_eur
    assert q.spread_amount == pytest.approx(q.gross_amount * share * 0.01)
    # частковий спред менший за повний
    full = fx.quote(amount, CUR_A, CUR_B, TIER, allowance_used_eur=used,
                    spread_pct_override=1.0)
    assert q.spread_amount < full.spread_amount
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-18 · `test_partial_allowance_fully_exhausted_equals_full_spread`

```python
def test_partial_allowance_fully_exhausted_equals_full_spread():
    amount = _amount_in(CUR_A, 100)
    kwargs = dict(allowance_used_eur=ALLOWANCE + 50, spread_pct_override=1.0)
    partial = fx.quote(amount, CUR_A, CUR_B, TIER, partial_allowance=True, **kwargs)
    full = fx.quote(amount, CUR_A, CUR_B, TIER, **kwargs)
    assert partial.spread_amount == pytest.approx(full.spread_amount)
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-19 · `test_partial_allowance_flag_irrelevant_within_limit`

```python
def test_partial_allowance_flag_irrelevant_within_limit():
    amount = _amount_in(CUR_A, ALLOWANCE / 4)
    q = fx.quote(amount, CUR_A, CUR_B, TIER, partial_allowance=True)
    assert q.allowance_applied is True
    assert q.spread_amount == 0.0
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-20 · `test_as_dict_rounds_floats_and_keeps_other_types`

```python
def test_as_dict_rounds_floats_and_keeps_other_types():
    q = fx.FxQuote(
        from_currency="A", to_currency="B", amount=1.123456789,
        mid_rate=0.1234567891, tier="t", spread_pct=0.0,
        allowance_total_eur=1.0, allowance_used_before_eur=0.0,
        allowance_applied=True, gross_amount=1.0, spread_amount=0.0,
        final_amount=1.0)
    d = q.as_dict()
    assert d["amount"] == 1.123457
    assert d["mid_rate"] == 0.123457
    assert d["allowance_applied"] is True
    assert d["from_currency"] == "A"
    assert set(d) == set(q.__dataclass_fields__)
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-21 · `test_transfer_fee_unknown_type`

```python
def test_transfer_fee_unknown_type():
    with pytest.raises(ValueError, match="Unknown transfer type"):
        fx.transfer_fee(100, "no-such-type")
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-22 · `test_transfer_fee_formula`

```python
@pytest.mark.parametrize("ttype", list(policy.TRANSFER_FEES))
def test_transfer_fee_formula(ttype):
    flat, pct = policy.TRANSFER_FEES[ttype]
    res = fx.transfer_fee(250.0, ttype)
    assert res["transfer_type"] == ttype
    assert res["amount_eur"] == 250.0
    assert res["flat_fee_eur"] == flat
    assert res["percent_fee"] == pct
    assert res["total_fee_eur"] == round(flat + 250.0 * pct / 100.0, 2)
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

### G-23 · `test_transfer_fee_zero_amount_is_flat_only`

```python
def test_transfer_fee_zero_amount_is_flat_only():
    ttype = next(iter(policy.TRANSFER_FEES))
    flat, _ = policy.TRANSFER_FEES[ttype]
    assert fx.transfer_fee(0, ttype)["total_fee_eur"] == round(flat, 2)
```

| Поле | Запис |
| --- | --- |
| Вердикт | pending |
| Перший порушений критерій | Невиміряно / очікує рішення |
| Причина | Невиміряно / очікує рішення |
| Дія | Невиміряно / очікує рішення |
| Фактичний час рев’ю, хв | Невиміряно / очікує рішення |
| Час переписування, хв | Невиміряно / очікує рішення |
| Статус переписування | not_started |
| Додаткова допомога та джерело | Невиміряно / очікує рішення |
| Посилання на переписаний тест | Невиміряно / очікує рішення |

Спроби: 0; точні UTC-часи й тривалості збережено в `review-state.json`.

