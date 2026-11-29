# L11 · журнал рев’ю, перенесений із записів учасниці

**G-07/G-19: AI-assisted clarification, 2026-11-29.** Збережено вердикти accepted/rejected і попередні хвилини. Пояснення й дії G-07/G-19 та критерій G-19 уточнені з допомогою ChatGPT/Codex після особистого журналу. Додатковий час уточнення невідомий; його не зараховано як 0 і не додано до 88/27 хв. Початкові формулювання залишаються в коміті `0575a72`.

**Джерело:** `reviewed-round-rewiew.pdf`, наданий учасницею 29.11.2026. SHA-256: `28122eca8510a0df062d3b026838d2419599bcbc1453985cc259e1af9827bca9`.
**Статус:** перенесено 25 заповнених записів; у джерелі рішення ще позначені як чернеткові. Початкові записи перенесено з PDF; подальші AI-уточнення G-07/G-19 позначено окремо. Вердикти й попередні хвилини збережено. Це раунд після попереднього AI-розбору, а не початковий сліпий baseline.

| Підсумок наданих записів | Значення |
| --- | --- |
| Записів | 25 |
| accepted / rejected | 19 / 6 |
| Сумарний час рев’ю, хв | 88 |
| Сумарний час переписування, хв | 27 |
| Походження часу | З наданого журналу учасниці; 88 хв рев’ю також підтверджено в чаті |
| Переписування з кодом у новому PDF | 5 функцій: G-01, G-11, G-16, G-23, G-24 |

## Як перенесено матеріал

ChatGPT/Codex переніс текст із PDF у Markdown, прибрав переноси рядків і невидимі символи PDF. Початковий код G-01…G-25 взято з незмінного generated-файлу. Код переписувань винесено в `tests/participant_rewrites/test_fx_participant_rewrites.py`; у таблицях залишено посилання на функції. У числових порівняннях переписувань додано `rel=0`, щоб допуск був абсолютним `1e-6`.

Джерело не встановлює відсутності AI-допомоги: порожнє поле та «Не зазначено» збережено як відсутність відомостей, а не як підтвердження самостійності. У цій розмові AI рекомендував відбір переписувань, перевіряв код і суми G-11, складав Python-файл та уточнював допуски. Ця допомога зазначена окремо від особистих рішень.

## Уточнення джерела

Нижче наведено технічні примітки та явно позначені AI-уточнення пояснень; це не нові незалежні особисті вердикти.

- G-02: видалення застарілої фрази «Особисто ще не перевірено» підтверджене наданим знімком екрана.
- G-07: умовну фразу замінено конкретним порівнянням із F-08. match перевіряє фрагмент повідомлення, а не обов’язково його початок. Це уточнення за допомогою AI.
- G-19: нерівність визнано допустимою властивістю. Збережений rejected пояснено критерієм «Новизна» щодо F-06. Це уточнення за допомогою AI; попередній запис збережено в Git.
- У підсумку PDF залишилися історичні фрази «Новизну оцінено лише щодо раніше прийнятих G-записів: test_fx_participant_reviewed.py для чернетки не надано» та «Переписані тести ще не написані й не перевірені на оригінальному модулі». Їх збережено тут як текст джерела. У тому самому PDF уже є п’ять переписаних функцій; перевірка на Mac фіксується лише після фактичного запуску.

## Джерела та незмінність

| Джерело | SHA-256 |
| --- | --- |
| [Початковий generated-файл](../../tests/generated/test_fx_generated.py) | `acf525d51184fedf42b5f1f17e096dfec91d8333bc567c190c676706838bc3f2` |
| [Поточний виправлений набір із 8 сценаріїв](../../tests/participant_followup/test_fx_participant_reviewed.py) | `431041a8c80b5221f63fc82ca62f4792f77180924df8f16cb7224de6bd6292ac` |
| [Критерії, зафіксовані до генерації](../../prompts/review-criteria.md) | `d6bcd3845446187d0481bb34bf96d6587a3b3308a75ac045a24ed84b50ab4fd9` |

**Джерело для критерію «Новизна» у цьому новому журналі:** поточний виправлений набір із 8 сценаріїв (`test_fx_participant_reviewed.py`, SHA-256 вище) та раніше прийняті вами generated-функції цього раунду. Код виправлено за допомогою ChatGPT/Codex після попереднього AI-розбору.

**Історичний контекст:** початковий AI-журнал і старий порожній особистий журнал порівнювали з першим AI-набором `tests/manual/test_fx_manual.py`, SHA-256 `522ba7809e4b9ac094a2a66d246ecb383d627cb99c9764f1058b2425149ea055`. Вони залишаються без змін. Старі підсумки 11 прийнято / 14 відхилено не переносяться в цей новий журнал; склад основи порівняння змінився.

## Шість зафіксованих критеріїв

Нижче наведено початковий документ без зміни змісту. Він задає загальні правила, а не відповіді для окремих функцій.

# Критерії рев'ю перед генерацією

Порядок критеріїв зафіксовано до другої генерації. Для кожної функції журнал містить G-ID, accepted/rejected, перший порушений критерій, конкретну причину, дію та окремо фактичні хвилини людського рев'ю і переписування.

| Критерій | Приймаємо | Відхиляємо |
| --- | --- | --- |
| Оракул | Незалежне очікуване число з вимог, записане літералом | Очікуване з результату чи формули модуля, його production-констант або підміненої таблиці тарифів |
| Рівень assertion | Конкретний результат, конкретний тип винятку | Лише тип, ненульовість, додатність або широкий `Exception` |
| Крайовий випадок | Заявлена перевірка межі стоїть рівно на межі відповідного тіру | Назва/коментар заявляє межу, але вхід далеко від неї |
| Незалежність | Кожен тест ізольований і відтворюваний | Залежність від порядку, годинника чи спільного змінного стану |
| Ім'я | Називає правило перевірки | Загальне ім'я без правила |
| Новизна | Новий клас входу або поле результату щодо першого набору й раніше прийнятого | Інше число для вже перевіреного класу входу й того самого результату |

Для винятків і властивостей числовий оракул не застосовується; оцінюємо силу assertion та новизну. Межу перевіряємо лише для тестів, що її заявляють. Якщо є кілька assertion, головним є правило, заявлене в імені функції. Посилання на production-константу для вибору входу саме собою не є порушенням оракула; можливий сліпий кут записуємо окремо. Для властивостей пояснюємо, який дефект вони здатні виявити.

Після генерації критерії не підлаштовуємо під її код. Якщо причина відхилення не вкладається в критерії, зберігаємо її як прогалину рубрики. AI-чернетка рев'ю не замінює виміряного людського рев'ю.

## Спільний контекст generated-файлу

Імпорти та глобальні значення нижче є частиною незмінного generated-файлу. Вони потрібні для читання кожної функції; це не запропонований вердикт.

```python
"""Згенеровані unit-тести для app/engines/fx.py.

Значення політики (курси, тіри, ліміти, комісії) беруться з app.engines.policy
під час виконання, тому тести не залежать від конкретних чисел.
"""
import pytest

from app.engines import fx, policy

CURRENCIES = list(policy.RATES_TO_EUR)
TIERS = list(policy.TIERS)
TIER = TIERS[0]
CUR_A = CURRENCIES[0]
CUR_B = CURRENCIES[1] if len(CURRENCIES) > 1 else CURRENCIES[0]


# ---------- mid_rate ----------
```

### Допоміжні функції generated-файлу

```python
def _over_amount():
    """Сума в CUR_A, що гарантовано перевищує безкоштовний ліміт тіру."""
    total = policy.FX_FREE_MONTHLY_ALLOWANCE_EUR[TIER]
    return (total + 1000.0) / policy.to_eur(1.0, CUR_A)
```

## Особисті рішення

### G-01 · `test_mid_rate_is_ratio_of_eur_rates`

```python
def test_mid_rate_is_ratio_of_eur_rates():
    expected = policy.RATES_TO_EUR[CUR_A] / policy.RATES_TO_EUR[CUR_B]
    assert fx.mid_rate(CUR_A, CUR_B) == pytest.approx(expected)
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `rejected` |
| Критерій | Оракул |
| Причина | Очікуване рахується з production-таблиці RATES_TO_EUR тією ж формулою, що в модулі: тест лише повторює реалізацію, а помилку в таблиці не побачить. Літерала з вимог немає. До того ж CUR_A = EUR (курс 1.0), тож реально працює половина формули. |
| Дія | Відхиляю. Пишу окрему версію з літералом для пари без EUR: mid_rate("GBP", "USD") ≈ 1.271739 (1.17 / 0.92). |
| Фактичний час рев’ю, хвилини | 4 |
| Фактичний час переписування, хвилини | 5 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | R-01: [test_fx_participant_rewrites.py](../../tests/participant_rewrites/test_fx_participant_rewrites.py), `test_mid_rate_gbp_to_usd_matches_tariff_literal` |

### G-02 · `test_mid_rate_same_currency_is_one`

```python
def test_mid_rate_same_currency_is_one():
    assert fx.mid_rate(CUR_A, CUR_A) == pytest.approx(1.0)
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `accepted` |
| Критерій | Порушень не виявлено |
| Причина | 1.0 випливає з вимоги (обмін у ту саму валюту) і записане літералом; клас входу «та сама валюта» новий. Сліпий кут: CUR_A = EUR з курсом 1.0, тому тест пройде й для коду, який ігнорує один із курсів. Надійніше було б взяти GBP. |
| Дія | Залишаю; сліпий кут записано в причині. |
| Фактичний час рев’ю, хвилини | 3 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були |
| Посилання на окремий переписаний тест, якщо є | — |

### G-03 · `test_mid_rate_inverse_pair`

```python
def test_mid_rate_inverse_pair():
    assert fx.mid_rate(CUR_A, CUR_B) * fx.mid_rate(CUR_B, CUR_A) == pytest.approx(1.0)
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `accepted` |
| Критерій | Порушень не виявлено (властивість, оракул не застосовується) |
| Причина | Властивість «A→B × B→A = 1», assertion точний. Ловить несиметричні дефекти, наприклад спред або округлення, вшиті в mid_rate. Не ловить переставлений напрям курсу: добуток і тоді дорівнює 1. |
| Дія | Залишаю. |
| Фактичний час рев’ю, хвилини | 4 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | — |

### G-04 · `test_mid_rate_unknown_from_currency`

```python
def test_mid_rate_unknown_from_currency():
    with pytest.raises(ValueError, match="Unknown currency: XXX"):
        fx.mid_rate("XXX", CUR_A)
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `accepted` |
| Критерій | Порушень не виявлено |
| Причина | Конкретний ValueError і повідомлення з кодом валюти. Новий клас: невідома валюта «звідки» в mid_rate. |
| Дія | Залишаю. |
| Фактичний час рев’ю, хвилини | 4 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | — |

### G-05 · `test_mid_rate_unknown_to_currency`

```python
def test_mid_rate_unknown_to_currency():
    with pytest.raises(ValueError, match="Unknown currency: YYY"):
        fx.mid_rate(CUR_A, "YYY")
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `accepted` |
| Критерій | Порушень не виявлено |
| Причина | Те саме правило, але для другого аргументу: інша позиція, окрема гілка перевірки. Тип і текст з YYY конкретні. |
| Дія | Залишаю. |
| Фактичний час рев’ю, хвилини | 2 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були | Поле в PDF порожнє; відсутність допомоги не підтверджено |
| Посилання на окремий переписаний тест, якщо є | — |

### G-06 · `test_quote_unknown_tier`

```python
def test_quote_unknown_tier():
    with pytest.raises(ValueError, match="Unknown tier"):
        fx.quote(100, CUR_A, CUR_B, "no-such-tier")
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `accepted` |
| Критерій | Порушень не виявлено |
| Причина | Конкретний ValueError з «Unknown tier». Новий клас входу: невідомий тір. |
| Дія | Залишаю. |
| Фактичний час рев’ю, хвилини | 3 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | — |

### G-07 · `test_quote_unknown_currency`

```python
def test_quote_unknown_currency():
    with pytest.raises(ValueError, match="Unknown currency"):
        fx.quote(100, "XXX", CUR_B, TIER)
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `accepted` |
| Критерій | Порушень не виявлено |
| Причина | F-08 перевіряє лише тип ValueError. G-07 додатково перевіряє фрагмент повідомлення «Unknown currency», тому додає нову перевірку результату помилки. Конкретний код валюти в повідомленні тут не перевіряється. Це уточнення трактування новизни результату помилки, а не новий клас вхідної валюти. |
| Дія | Залишено accepted; пояснення уточнено за допомогою AI. |
| Фактичний час рев’ю, хвилини | 3 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були | ChatGPT/Codex: уточнення критерію й пояснення після особистого журналу. Додатковий час уточнення не виміряно; попередні хвилини не змінено. |
| Посилання на окремий переписаний тест, якщо є | — |

### G-08 · `test_quote_within_allowance_has_no_spread`

```python
def test_quote_within_allowance_has_no_spread():
    q = fx.quote(0.01, CUR_A, CUR_B, TIER)
    assert q.allowance_applied is True
    assert q.spread_pct == 0.0
    assert q.spread_amount == 0.0
    assert q.final_amount == pytest.approx(q.gross_amount)
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `accepted` |
| Критерій | Порушень не виявлено |
| Причина | Правило з імені (нуль спреду в межах ліміту) перевірено літералами 0.0; 0.01 гарантовано в ліміті. Останній рядок final ≈ gross порівнює модуль сам із собою й незалежно нічого не доводить. |
| Дія | Залишаю. |
| Фактичний час рев’ю, хвилини | 2 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | — |

### G-09 · `test_quote_fields_are_echoed`

```python
def test_quote_fields_are_echoed():
    q = fx.quote(0.01, CUR_A, CUR_B, TIER, allowance_used_eur=0.0)
    assert (q.from_currency, q.to_currency, q.tier) == (CUR_A, CUR_B, TIER)
    assert q.amount == 0.01
    assert q.mid_rate == pytest.approx(fx.mid_rate(CUR_A, CUR_B))
    assert q.allowance_total_eur == policy.FX_FREE_MONTHLY_ALLOWANCE_EUR[TIER]
    assert q.allowance_used_before_eur == 0.0
    assert q.gross_amount == pytest.approx(0.01 * q.mid_rate)
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `accepted` |
| Критерій | Порушень не виявлено |
| Причина | Правило з імені (поля входу повертаються без змін) перевірено проти моїх вхідних значень: валюти, тір, сума, used = 0.0. Решта рядків самопосилальні: mid_rate порівнюється з fx.mid_rate, allowance_total з production-константою, gross з q.mid_rate. Вони нічого не доводять, але правило з імені не псують. |
| Дія | Залишаю; самопосилальні рядки записано як сліпий кут. |
| Фактичний час рев’ю, хвилини | 4 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | — |

### G-10 · `test_quote_exactly_at_allowance_boundary_is_within`

```python
def test_quote_exactly_at_allowance_boundary_is_within():
    total = policy.FX_FREE_MONTHLY_ALLOWANCE_EUR[TIER]
    amount_eur = 1.0
    amount = amount_eur / policy.to_eur(1.0, CUR_A)  # сума, що дорівнює 1 EUR
    q = fx.quote(amount, CUR_A, CUR_B, TIER, allowance_used_eur=total - amount_eur)
    assert q.allowance_applied is True
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `accepted` |
| Критерій | Порушень не виявлено |
| Причина | Межа справжня: використано 499 EUR + обмін 1 EUR = рівно 500, ліміт tier1. Очікуване True — літерал. Слабко: перевіряється тільки прапорець, а не те, що spread_amount = 0. Друга сторона межі є в G-15. |
| Дія | Залишаю. |
| Фактичний час рев’ю, хвилини | 5 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | — |

### G-11 · `test_quote_over_allowance_charges_tier_spread`

```python
def test_quote_over_allowance_charges_tier_spread():
    amount = _over_amount()
    q = fx.quote(amount, CUR_A, CUR_B, TIER)
    pct = policy.FX_SPREAD_PCT[TIER]
    assert q.allowance_applied is False
    assert q.spread_pct == pct
    assert q.spread_amount == pytest.approx(q.gross_amount * pct / 100.0)
    assert q.final_amount == pytest.approx(q.gross_amount - q.spread_amount)
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `rejected` |
| Критерій | Оракул |
| Причина | Правило з імені (береться спред тіру) перевіряється production-константою FX_SPREAD_PCT і формулою від q.gross_amount з того самого результату. Якщо відсоток у таблиці неправильний або gross порахований з помилкою, тест однаково пройде. |
| Дія | Відхиляю. Окрема версія з літералами: 1500 EUR → USD, tier1, ліміт не використано: spread_pct 1.5, spread_amount ≈ 24.456522, final_amount ≈ 1605.978261. |
| Фактичний час рев’ю, хвилини | 5 |
| Фактичний час переписування, хвилини | 6 |
| Допомога та джерело, якщо були | Не зазначено; у цій розмові — перевірка ChatGPT/Codex, звірка сум і рекомендація rel=0 |
| Посилання на окремий переписаний тест, якщо є | R-02: [test_fx_participant_rewrites.py](../../tests/participant_rewrites/test_fx_participant_rewrites.py), `test_quote_over_allowance_tier1_charges_spread_on_whole_amount` |

### G-12 · `test_quote_spread_override_used_when_over_allowance`

```python
def test_quote_spread_override_used_when_over_allowance():
    q = fx.quote(_over_amount(), CUR_A, CUR_B, TIER, spread_pct_override=2.5)
    assert q.spread_pct == 2.5
    assert q.spread_amount == pytest.approx(q.gross_amount * 0.025)
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `accepted` |
| Критерій | Порушень не виявлено |
| Причина | Правило з імені (override замінює спред тіру) видно з spread_pct == 2.5; 2.5 — вхідне значення тесту, не константа модуля. spread_amount рахується від gross модуля, це слабше місце. Новий клас входу — параметр override. |
| Дія | Залишаю. |
| Фактичний час рев’ю, хвилини | 3 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | — |

### G-13 · `test_quote_spread_override_zero_is_respected`

```python
def test_quote_spread_override_zero_is_respected():
    q = fx.quote(_over_amount(), CUR_A, CUR_B, TIER, spread_pct_override=0.0)
    assert q.spread_pct == 0.0
    assert q.spread_amount == 0.0
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `accepted` |
| Критерій | Порушень не виявлено |
| Причина | Формально те саме поле, що в G-12, з іншим числом, але 0.0 — окремий клас: ловить типовий баг override or tier_pct, коли нуль сприймається як «override немає». Обидва очікування — літерали 0.0. |
| Дія | Залишаю. |
| Фактичний час рев’ю, хвилини | 5 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | — |

### G-14 · `test_quote_spread_override_ignored_within_allowance`

```python
def test_quote_spread_override_ignored_within_allowance():
    q = fx.quote(0.01, CUR_A, CUR_B, TIER, spread_pct_override=5.0)
    assert q.spread_pct == 0.0
    assert q.spread_amount == 0.0
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `accepted` |
| Критерій | Порушень не виявлено |
| Причина | Нова комбінація: override при сумі в межах ліміту. Перевіряє, що ліміт має пріоритет над override; очікування — літерали 0.0. |
| Дія | Залишаю. |
| Фактичний час рев’ю, хвилини | 4 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | — |

### G-15 · `test_quote_prior_usage_pushes_over_allowance`

```python
def test_quote_prior_usage_pushes_over_allowance():
    total = policy.FX_FREE_MONTHLY_ALLOWANCE_EUR[TIER]
    q = fx.quote(1.0, CUR_A, CUR_B, TIER, allowance_used_eur=total)
    assert q.allowance_applied is False
    assert q.allowance_used_before_eur == total
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `accepted` |
| Критерій | Порушень не виявлено |
| Причина | Друга сторона межі з G-10: ліміт уже вичерпано (used = 500), і 1 EUR виходить за нього. Очікуване False — літерал; total із константи використано лише для вибору входу, це дозволено. Суму спреду не перевіряє. |
| Дія | Залишаю. |
| Фактичний час рев’ю, хвилини | 2 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | — |

### G-16 · `test_partial_allowance_charges_only_excess_share`

```python
def test_partial_allowance_charges_only_excess_share():
    total = policy.FX_FREE_MONTHLY_ALLOWANCE_EUR[TIER]
    amount_eur = 100.0
    amount = amount_eur / policy.to_eur(1.0, CUR_A)
    used = total - amount_eur / 2  # половина суми вкладається в ліміт
    q = fx.quote(amount, CUR_A, CUR_B, TIER, allowance_used_eur=used,
                 partial_allowance=True)
    pct = policy.FX_SPREAD_PCT[TIER]
    assert q.allowance_applied is False
    assert q.spread_amount == pytest.approx(q.gross_amount * 0.5 * pct / 100.0)
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `rejected` |
| Критерій | Оракул |
| Причина | Очікуваний спред = gross з результату модуля × 0.5 × production-константа FX_SPREAD_PCT. Вхід вибрано добре (450 + 100 при ліміті 500 → половина в ліміті), але саме число знову виведене з модуля й таблиці. |
| Дія | Відхиляю. Окрема версія: 100 EUR → USD, tier1, used 450, partial_allowance=True → spread_amount ≈ 0.815217 (108.695652 × 0.5 × 1.5 %). |
| Фактичний час рев’ю, хвилини | 4 |
| Фактичний час переписування, хвилини | 5 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | R-05: [test_fx_participant_rewrites.py](../../tests/participant_rewrites/test_fx_participant_rewrites.py), `test_partial_allowance_tier1_charges_spread_only_on_excess_half` |

### G-17 · `test_partial_allowance_with_exhausted_limit_equals_full_spread`

```python
def test_partial_allowance_with_exhausted_limit_equals_full_spread():
    total = policy.FX_FREE_MONTHLY_ALLOWANCE_EUR[TIER]
    amount = _over_amount()
    full = fx.quote(amount, CUR_A, CUR_B, TIER, allowance_used_eur=total)
    part = fx.quote(amount, CUR_A, CUR_B, TIER, allowance_used_eur=total,
                    partial_allowance=True)
    assert part.spread_amount == pytest.approx(full.spread_amount)
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `accepted` |
| Критерій | Порушень не виявлено (властивість, оракул не застосовується) |
| Причина | Властивість: при вичерпаному ліміті часткове списання дорівнює повному; assertion точний. Ловить помилки в залишку ліміту (від'ємний залишок, частка більша за 1 або 0). Не ловить помилку, спільну для обох режимів, наприклад неправильний відсоток. |
| Дія | Залишаю. |
| Фактичний час рев’ю, хвилини | 2 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | — |

### G-18 · `test_partial_allowance_flag_irrelevant_within_allowance`

```python
def test_partial_allowance_flag_irrelevant_within_allowance():
    q = fx.quote(0.01, CUR_A, CUR_B, TIER, partial_allowance=True)
    assert q.allowance_applied is True
    assert q.spread_amount == 0.0
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `accepted` |
| Критерій | Порушень не виявлено |
| Причина | Новий вхід: прапорець partial_allowance у межах ліміту. Ловить, якщо часткова гілка щось списує, коли ліміту вистачає. Очікування — літерали. |
| Дія | Залишаю. |
| Фактичний час рев’ю, хвилини | 3 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | — |

### G-19 · `test_partial_allowance_never_exceeds_full_spread`

```python
def test_partial_allowance_never_exceeds_full_spread():
    amount = _over_amount()
    full = fx.quote(amount, CUR_A, CUR_B, TIER)
    part = fx.quote(amount, CUR_A, CUR_B, TIER, partial_allowance=True)
    assert part.spread_amount <= full.spread_amount + 1e-9
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `rejected` |
| Критерій | Новизна |
| Причина | Клас «EUR→USD, tier1, без попереднього використання ліміту, сума понад ліміт, partial_allowance=True» та поле spread_amount уже перевіряє F-06 незалежним числовим очікуванням. Інша сума й додаткова властивість не додають нового класу входу або поля за цією рубрикою. Нерівність коректна для перевірки властивості й може виявити завищений частковий спред; сама наявність <= не є причиною відхилення. |
| Дія | Залишено rejected без переписування; цей клас уже охоплено F-06. Критерій і пояснення уточнено за допомогою AI. |
| Фактичний час рев’ю, хвилини | 2 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були | ChatGPT/Codex: уточнення критерію й пояснення після особистого журналу. Додатковий час уточнення не виміряно; попередні хвилини не змінено. |
| Посилання на окремий переписаний тест, якщо є | — |

### G-20 · `test_quote_final_plus_spread_equals_gross`

```python
@pytest.mark.parametrize("tier", TIERS)
def test_quote_final_plus_spread_equals_gross(tier):
    total = policy.FX_FREE_MONTHLY_ALLOWANCE_EUR[tier]
    amount = (total + 500.0) / policy.to_eur(1.0, CUR_A)
    q = fx.quote(amount, CUR_A, CUR_B, tier)
    assert q.final_amount + q.spread_amount == pytest.approx(q.gross_amount)
    assert q.spread_pct == policy.FX_SPREAD_PCT[tier]
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `accepted` |
| Критерій | Порушень не виявлено (властивість, оракул не застосовується) |
| Причина | Правило з імені (final + spread = gross) — властивість, assertion точний, тепер для всіх трьох тірів понад ліміт. Ловить подвійне віднімання або різне округлення. Другий рядок (spread_pct = production-константа) самопосилальний і відсотки тірів незалежно не перевіряє. |
| Дія | Залишаю; відсотки тірів без незалежного літерала записано як сліпий кут. |
| Фактичний час рев’ю, хвилини | 5 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | — |

### G-21 · `test_as_dict_rounds_floats_to_six_places`

```python
def test_as_dict_rounds_floats_to_six_places():
    q = fx.FxQuote("A", "B", 1.123456789, 0.123456789, "t", 1.0,
                   10.0, 0.0, False, 1.0000004, 0.0, 1.0)
    d = q.as_dict()
    assert d["amount"] == 1.123457
    assert d["mid_rate"] == 0.123457
    assert d["gross_amount"] == 1.0
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `accepted` |
| Критерій | Порушень не виявлено |
| Причина | Очікування — літерали, і 1.123456789 → 1.123457 відрізняє округлення від відкидання. Новий результат — as_dict. Крихко: FxQuote створюється 12 позиційними аргументами; якщо порядок полів зміниться, тест упаде з незрозумілою причиною. |
| Дія | Залишаю. |
| Фактичний час рев’ю, хвилини | 4 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | — |

### G-22 · `test_as_dict_keeps_non_floats_untouched`

```python
def test_as_dict_keeps_non_floats_untouched():
    q = fx.quote(0.01, CUR_A, CUR_B, TIER)
    d = q.as_dict()
    assert d["from_currency"] == CUR_A
    assert d["tier"] == TIER
    assert d["allowance_applied"] is True
    assert set(d) == set(fx.FxQuote.__dataclass_fields__)
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `accepted` |
| Критерій | Порушень не виявлено |
| Причина | Перевіряє, що as_dict не змінює рядки й bool і не губить ключі; значення — вхідні дані тесту. Ключі звіряються з __dataclass_fields__, тобто модуль із самим собою: якщо поле зникне з dataclass, тест цього не помітить. |
| Дія | Залишаю. |
| Фактичний час рев’ю, хвилини | 4 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | — |

### G-23 · `test_transfer_fee_formula`

```python
@pytest.mark.parametrize("transfer_type", list(policy.TRANSFER_FEES))
def test_transfer_fee_formula(transfer_type):
    flat, pct = policy.TRANSFER_FEES[transfer_type]
    result = fx.transfer_fee(250.0, transfer_type)
    assert result["transfer_type"] == transfer_type
    assert result["amount_eur"] == 250.0
    assert result["flat_fee_eur"] == flat
    assert result["percent_fee"] == pct
    assert result["total_fee_eur"] == round(flat + 250.0 * pct / 100.0, 2)
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `rejected` |
| Критерій | Оракул |
| Причина | flat, pct і total беруться з production-таблиці TRANSFER_FEES і рахуються тією ж формулою, що в коді. Помилку в таблиці тест не побачить. |
| Дія | Відхиляю. Окрема версія: параметризація з літералами для 250 EUR: internal 0.00, sepa 0.35, swift 15.75, card 3.00. |
| Фактичний час рев’ю, хвилини | 4 |
| Фактичний час переписування, хвилини | 8 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | R-03: [test_fx_participant_rewrites.py](../../tests/participant_rewrites/test_fx_participant_rewrites.py), `test_transfer_fee_for_250_eur_matches_tariff` |

### G-24 · `test_transfer_fee_zero_amount_is_flat_only`

```python
def test_transfer_fee_zero_amount_is_flat_only():
    t = next(iter(policy.TRANSFER_FEES))
    flat, _ = policy.TRANSFER_FEES[t]
    assert fx.transfer_fee(0.0, t)["total_fee_eur"] == round(flat, 2)
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `rejected` |
| Критерій | Оракул |
| Причина | Очікуване round(flat, 2) узято з production-таблиці. До того ж next(iter(...)) дає internal, де і flat, і відсоток дорівнюють 0, тож «тільки фіксована частина» тут не перевіряється взагалі: 0 = 0. |
| Дія | Відхиляю. Окрема версія: transfer_fee(0.0, "swift") ["total_fee_eur"] == 15.00 — тип, у якого є обидві частини. |
| Фактичний час рев’ю, хвилини | 4 |
| Фактичний час переписування, хвилини | 3 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | R-04: [test_fx_participant_rewrites.py](../../tests/participant_rewrites/test_fx_participant_rewrites.py), `test_transfer_fee_zero_amount_swift_charges_only_flat_part` |

### G-25 · `test_transfer_fee_unknown_type`

```python
def test_transfer_fee_unknown_type():
    with pytest.raises(ValueError, match="Unknown transfer type"):
        fx.transfer_fee(10.0, "no-such-type")
```

| Поле | Ваш запис |
| --- | --- |
| Вердикт | `accepted` |
| Критерій | Порушень не виявлено |
| Причина | Конкретний ValueError з «Unknown transfer type». Новий клас входу. |
| Дія | Залишаю. |
| Фактичний час рев’ю, хвилини | 3 |
| Фактичний час переписування, хвилини | 0 |
| Допомога та джерело, якщо були | Не зазначено |
| Посилання на окремий переписаний тест, якщо є | — |
