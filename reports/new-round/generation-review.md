# Generation Review Log

Учасниця повідомила, що вже відповіла на ці тести та повторно перевірила відповіді. Журнал зібрано з її збережених записів і наступних уточнень. ChatGPT/Codex зіставив номери, оновив пояснення для нового коду та оформив записи; допомогу AI зазначено.

Записів: **23/23**; accepted: **18**; rejected: **5**. Два рішення (G-09, G-10) прямо надані в поточному обговоренні; 21 вердикт перенесено з попередніх відповідей за вказівкою учасниці.

Час нинішньої звірки не повідомлено. Історичні 88 хв рев’ю і 27 хв переписування залишено в попередньому журналі; їх не видано за нове вимірювання. Через цю прогалину повна нова людська ціна і виконання вимоги щодо виміряних хвилин не підтверджені.

| ID | Функція | Вердикт | Критерій | Причина | Дія | Нове рев’ю, хв | Нове переписування, хв |
| --- | --- | --- | --- | --- | --- | --- | --- |
| G-01 | `test_mid_rate_is_ratio_of_eur_rates` | rejected | Оракул | Очікуване рахується з production-таблиці RATES_TO_EUR тією ж формулою, що в модулі: тест повторює реалізацію і не виявить помилку в самій таблиці. Незалежного літерала немає. CUR_A=EUR з курсом 1.0 додатково звужує перевірку формули. | Відхиляю; повторно використовую R-01 з незалежним літералом для GBP→USD. | не повідомлено | не повідомлено |
| G-02 | `test_mid_rate_same_currency_is_one` | accepted | Порушень не виявлено | Очікуване 1.0 для обміну валюти на себе записано літералом; цього класу немає у поточному baseline. Сліпий кут: CUR_A=EUR із курсом 1.0, тому перевірка може пропустити ігнорування одного з курсів. | Залишаю; сліпий кут зазначено.  | не повідомлено | 0 |
| G-03 | `test_mid_rate_inverse_pair` | accepted | Порушень не виявлено (властивість, числовий оракул не застосовується) | Властивість A→B × B→A = 1 перевірена точним assertion. Вона може виявити несиметричні дефекти, зокрема доданий спред чи округлення лише в одному напрямку. Переставлений напрям курсу добуток не виявить. У поточному baseline прямої перевірки цієї властивості немає. | Залишаю. | не повідомлено | 0 |
| G-04 | `test_mid_rate_unknown_from_currency` | accepted | Порушень не виявлено | Конкретний ValueError і текст помилки з кодом XXX для невідомої вихідної валюти mid_rate. У поточному baseline такого класу входу немає. | Залишаю. | не повідомлено | 0 |
| G-05 | `test_mid_rate_unknown_to_currency` | accepted | Порушень не виявлено | Конкретний ValueError і текст з YYY перевіряють невідому цільову валюту: іншу позицію аргументу та перевірку, яку не замінює G-04. | Залишаю. | не повідомлено | 0 |
| G-06 | `test_quote_unknown_tier` | accepted | Порушень не виявлено | Конкретний ValueError із фрагментом Unknown tier для невідомого тіру quote; цей клас входу не перевіряють шість baseline-функцій. | Залишаю. | не повідомлено | 0 |
| G-07 | `test_quote_unknown_currency` | accepted | Порушень не виявлено | Конкретний ValueError із фрагментом Unknown currency перевіряє відхилення невідомої валюти саме публічним quote. Поточний baseline не містить цього негативного сценарію. На відміну від G-04, викликається quote; конкретний код валюти в повідомленні не перевірено. Старе посилання F-08 належало іншому baseline і тут не використовується. | Залишаю. | не повідомлено | 0 |
| G-08 | `test_quote_within_allowance_has_no_spread` | accepted | Порушень не виявлено | Головне правило нульового спреду в межах ліміту перевірено незалежними літералами 0.0. З M-01 є перекриття за spread_amount=0, але G-08 додатково прямо перевіряє поле spread_pct=0.0 для обміну в межах ліміту; такої перевірки поля у baseline немає. Заміна тіру сама собою не є обґрунтуванням новизни. final≈gross і gross≈amount×fx.mid_rate самопосилальні та не доводять правильного незалежного числового результату. | Залишаю; перекриття і самопосилальні перевірки зазначено як сліпі кути. | не повідомлено | 0 |
| G-09 | `test_quote_exactly_at_allowance_boundary_is_within` | accepted | Порушень не виявлено | Сума рівно на межі (500 EUR) без попереднього використання і сума, яка доходить до межі разом із уже використаним лімітом (900+100), — різні стани входу. Учасниця вважає їх окремими класами, тому «Новизну» не порушено. Очікування True та 0.0 конкретні, межа справжня. Прогалина рубрики: обидва assert усередині if; за хибної умови тест може пройти без перевірок. Зараз CUR_A=EUR, умова істинна. Обидва наведені сценарії зараз проходять ті самі гілки; відмінність стосується стану входу, а не твердження про різні фактичні гілки. | Залишаю без зміни generated-коду; if зазначено як прогалину рубрики. | не повідомлено | 0 |
| G-10 | `test_quote_zero_amount` | accepted | Порушень не виявлено | Нульова сума є окремим класом входу, якого немає у поточному baseline. Очікування allowance_applied=True, gross_amount=0 і final_amount=0 — конкретні літерали. Це технічне пояснення сформульовано за допомогою AI; учасниця прямо підтвердила accepted і рішення не переписувати. | Залишаю без змін, не переписую. | не повідомлено | 0 |
| G-11 | `test_quote_fields_echo_inputs` | accepted | Порушень не виявлено | Правило повернення вхідних полів перевірено проти даних тесту: from_currency, to_currency, amount=10, tier і allowance_used_before_eur=1.5. Baseline не перевіряє ці віддзеркалені поля, тому вони додають новизну. Порівняння allowance_total_eur з ALLOWANCE і mid_rate з fx.mid_rate самопосилальні; вони не є незалежними очікуваннями, але не скасовують головні перевірки вхідних полів. | Залишаю; самопосилальні додаткові перевірки зазначено як сліпий кут. | не повідомлено | 0 |
| G-12 | `test_quote_over_allowance_charges_tier_spread` | rejected | Оракул | Головне правило спреду тіру перевіряється production-константою FX_SPREAD_PCT[TIER], а суми обчислено з q.gross_amount та інших полів того самого результату. Помилку тарифу в таблиці тест не побачить. За порядком рубрики першим лишається «Оракул», навіть коли сценарій перекривається з M-02. | Відхиляю без нового переписування: незалежну перевірку tier1 понад ліміт уже містить M-02. Попереднє R-02 збережено в tests/rewritten як історично повторно використаний матеріал. | не повідомлено | 0 |
| G-13 | `test_quote_used_allowance_pushes_over_limit` | accepted | Порушень не виявлено; неоднозначність трактування новизни зазначено окремо | Повністю використаний ліміт і наступний позитивний обмін перевіряються головним незалежним літералом allowance_applied=False. Посилання на ALLOWANCE вибирає вхід; додаткова звірка spread_pct з policy є слабшим місцем. Збережено попередній accepted за вказівкою учасниці повторно використати її вже перевірені відповіді. Застереження щодо новизни: M-05 уже перевіряє вичерпаний ліміт, позитивний наступний обмін і те саме поле False на tier2; сама заміна тіру не доводить нового класу. Тому трактування новизни лишається спірним; AI не підмінив її попередній вердикт новим rejected. | Залишаю за попереднім рішенням учасниці; перекриття з M-05 зафіксовано прозоро, без нового переписування. | не повідомлено | 0 |
| G-14 | `test_quote_spread_override_applies_when_over_limit` | accepted | Порушень не виявлено | Головне правило override перевірене spread_pct=2.5: це вхідне значення тесту, а не production-константа. Baseline не передає override. Додатковий spread_amount обчислено від q.gross_amount, тому незалежно правильність суми він не доводить. | Залишаю; залежну додаткову числову перевірку зазначено як сліпий кут. | не повідомлено | 0 |
| G-15 | `test_quote_spread_override_ignored_within_limit` | accepted | Порушень не виявлено | Нова комбінація — ненульовий override при сумі в межах ліміту. Незалежні очікування spread_pct=0.0 і spread_amount=0.0 перевіряють пріоритет безкоштовного ліміту над override. | Залишаю. | не повідомлено | 0 |
| G-16 | `test_quote_spread_override_zero_is_respected` | accepted | Порушень не виявлено | Нульовий override — окремий клас: spread_pct=0.0 ловить типову помилку override or tier_pct, коли нуль трактують як відсутнє значення. Незалежний нульовий літерал тут один; другий assertion final≈gross є додатковою властивістю, а не другим очікуванням 0.0. | Залишаю. | не повідомлено | 0 |
| G-17 | `test_partial_allowance_charges_only_excess` | rejected | Оракул | Відсоток override=1.0 тепер задано літералом, але головний очікуваний spread усе одно рахується з q.gross_amount і частки, обчисленої через policy.to_eur. Для поточного tier1 used=250, remaining=250, amount_eur=350. Очікування повторює числову логіку модуля замість незалежного готового числа. Додаткова нерівність partial.spread_amount<full.spread_amount є коректною властивістю, але не виправляє оракул головної числової перевірки. Старе пояснення про FX_SPREAD_PCT і половину не переноситься. | Відхиляю; повторно використовую R-05 як споріднену незалежну перевірку правила часткового спреду. Вона має інші параметри: used=450, amount=100 і default 1.5%; не називаю її точною копією поточного сценарію override=1.0. | не повідомлено | не повідомлено |
| G-18 | `test_partial_allowance_fully_exhausted_equals_full_spread` | accepted | Порушень не виявлено (властивість, числовий оракул не застосовується) | При allowance_used_eur=ALLOWANCE+50 залишок ліміту від’ємний до обмеження нулем. Властивість partial.spread_amount≈full.spread_amount перевіряє, що після вичерпання ліміту частковий режим не завищує списання через від’ємний залишок. Це сильніше за вхід рівно на ліміті. Сліпий кут: обидва режими можуть мати спільну помилку. | Залишаю; спільний дефект двох режимів зазначено як сліпий кут. | не повідомлено | 0 |
| G-19 | `test_partial_allowance_flag_irrelevant_within_limit` | accepted | Порушень не виявлено | Новий щодо baseline і звичайного режиму прапорець partial_allowance=True за достатнього ліміту. Незалежні True та 0.0 перевіряють, що часткова гілка не списує спред усередині ліміту. | Залишаю. | не повідомлено | 0 |
| G-20 | `test_as_dict_rounds_floats_and_keeps_other_types` | accepted | Порушень не виявлено | Тест поєднує два попередні записи: літерали 1.123456789→1.123457 і 0.1234567891→0.123457 відрізняють округлення від відкидання; рядок і bool зберігаються. Аргументи FxQuote тепер іменовані, тому старе зауваження про 12 позиційних аргументів прибрано. Сліпий кут: набір ключів звіряється з __dataclass_fields__, і спільне видалення поля така самопосилальна перевірка може не виявити. | Залишаю; об’єднаний запис покриває округлення й типи, самопосилальні ключі зазначено як сліпий кут. | не повідомлено | 0 |
| G-21 | `test_transfer_fee_unknown_type` | accepted | Порушень не виявлено | Конкретний ValueError з повідомленням Unknown transfer type для невідомого типу переказу. У поточному baseline transfer_fee не перевіряється; це новий негативний клас. | Залишаю. | не повідомлено | 0 |
| G-22 | `test_transfer_fee_formula` | rejected | Оракул | flat, pct та очікуваний total беруться з production-таблиці TRANSFER_FEES і повторюють формулу модуля. Тарифну помилку в самій таблиці тест не виявить. Параметризація дає чотири випадки, але один запис журналу. | Відхиляю; повторно використовую R-03 із незалежними літералами для чотирьох типів переказу. | не повідомлено | не повідомлено |
| G-23 | `test_transfer_fee_zero_amount_is_flat_only` | rejected | Оракул | Очікуване round(flat,2) узято з production-таблиці. next(iter(...)) на поточних даних дає internal, де fixed і percent дорівнюють 0; такий вхід не відрізняє лише фіксовану частину від відсутньої комісії. | Відхиляю; повторно використовую R-04: нульова сума swift дає незалежний літерал 15.00, де тариф має обидві частини. | не повідомлено | не повідомлено |

## Код і походження кожного запису

### G-01 · `test_mid_rate_is_ratio_of_eur_rates`

```python
def test_mid_rate_is_ratio_of_eur_rates():
    expected = policy.RATES_TO_EUR[CUR_A] / policy.RATES_TO_EUR[CUR_B]
    assert fx.mid_rate(CUR_A, CUR_B) == pytest.approx(expected)
```

**Вердикт:** rejected

**Критерій:** Оракул

**Причина:** Очікуване рахується з production-таблиці RATES_TO_EUR тією ж формулою, що в модулі: тест повторює реалізацію і не виявить помилку в самій таблиці. Незалежного літерала немає. CUR_A=EUR з курсом 1.0 додатково звужує перевірку формули.

**Дія:** Відхиляю; повторно використовую R-01 з незалежним літералом для GBP→USD.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-01", "verdict": "rejected", "criterion": "Оракул", "review_minutes": 4, "rewrite_minutes": 5, "time_policy": "Historical only; not current review or rewrite effort."}]

### G-02 · `test_mid_rate_same_currency_is_one`

```python
def test_mid_rate_same_currency_is_one():
    assert fx.mid_rate(CUR_A, CUR_A) == pytest.approx(1.0)
```

**Вердикт:** accepted

**Критерій:** Порушень не виявлено

**Причина:** Очікуване 1.0 для обміну валюти на себе записано літералом; цього класу немає у поточному baseline. Сліпий кут: CUR_A=EUR із курсом 1.0, тому перевірка може пропустити ігнорування одного з курсів.

**Дія:** Залишаю; сліпий кут зазначено. 

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-02", "verdict": "accepted", "criterion": "Порушень не виявлено", "review_minutes": 3, "rewrite_minutes": 0, "time_policy": "Historical only; not current review or rewrite effort."}]

### G-03 · `test_mid_rate_inverse_pair`

```python
def test_mid_rate_inverse_pair():
    assert fx.mid_rate(CUR_A, CUR_B) * fx.mid_rate(CUR_B, CUR_A) == pytest.approx(1.0)
```

**Вердикт:** accepted

**Критерій:** Порушень не виявлено (властивість, числовий оракул не застосовується)

**Причина:** Властивість A→B × B→A = 1 перевірена точним assertion. Вона може виявити несиметричні дефекти, зокрема доданий спред чи округлення лише в одному напрямку. Переставлений напрям курсу добуток не виявить. У поточному baseline прямої перевірки цієї властивості немає.

**Дія:** Залишаю.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-03", "verdict": "accepted", "criterion": "Порушень не виявлено (властивість, оракул не застосовується)", "review_minutes": 4, "rewrite_minutes": 0, "time_policy": "Historical only; not current review or rewrite effort."}]

### G-04 · `test_mid_rate_unknown_from_currency`

```python
def test_mid_rate_unknown_from_currency():
    with pytest.raises(ValueError, match="Unknown currency: XXX"):
        fx.mid_rate("XXX", CUR_A)
```

**Вердикт:** accepted

**Критерій:** Порушень не виявлено

**Причина:** Конкретний ValueError і текст помилки з кодом XXX для невідомої вихідної валюти mid_rate. У поточному baseline такого класу входу немає.

**Дія:** Залишаю.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-04", "verdict": "accepted", "criterion": "Порушень не виявлено", "review_minutes": 4, "rewrite_minutes": 0, "time_policy": "Historical only; not current review or rewrite effort."}]

### G-05 · `test_mid_rate_unknown_to_currency`

```python
def test_mid_rate_unknown_to_currency():
    with pytest.raises(ValueError, match="Unknown currency: YYY"):
        fx.mid_rate(CUR_A, "YYY")
```

**Вердикт:** accepted

**Критерій:** Порушень не виявлено

**Причина:** Конкретний ValueError і текст з YYY перевіряють невідому цільову валюту: іншу позицію аргументу та перевірку, яку не замінює G-04.

**Дія:** Залишаю.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-05", "verdict": "accepted", "criterion": "Порушень не виявлено", "review_minutes": 2, "rewrite_minutes": 0, "time_policy": "Historical only; not current review or rewrite effort."}]

### G-06 · `test_quote_unknown_tier`

```python
def test_quote_unknown_tier():
    with pytest.raises(ValueError, match="Unknown tier"):
        fx.quote(100, CUR_A, CUR_B, "no-such-tier")
```

**Вердикт:** accepted

**Критерій:** Порушень не виявлено

**Причина:** Конкретний ValueError із фрагментом Unknown tier для невідомого тіру quote; цей клас входу не перевіряють шість baseline-функцій.

**Дія:** Залишаю.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-06", "verdict": "accepted", "criterion": "Порушень не виявлено", "review_minutes": 3, "rewrite_minutes": 0, "time_policy": "Historical only; not current review or rewrite effort."}]

### G-07 · `test_quote_unknown_currency`

```python
def test_quote_unknown_currency():
    with pytest.raises(ValueError, match="Unknown currency"):
        fx.quote(100, "XXX", CUR_B, TIER)
```

**Вердикт:** accepted

**Критерій:** Порушень не виявлено

**Причина:** Конкретний ValueError із фрагментом Unknown currency перевіряє відхилення невідомої валюти саме публічним quote. Поточний baseline не містить цього негативного сценарію. На відміну від G-04, викликається quote; конкретний код валюти в повідомленні не перевірено. Старе посилання F-08 належало іншому baseline і тут не використовується.

**Дія:** Залишаю.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-07", "verdict": "accepted", "criterion": "Порушень не виявлено", "review_minutes": 3, "rewrite_minutes": 0, "time_policy": "Historical only; not current review or rewrite effort."}]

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

**Вердикт:** accepted

**Критерій:** Порушень не виявлено

**Причина:** Головне правило нульового спреду в межах ліміту перевірено незалежними літералами 0.0. З M-01 є перекриття за spread_amount=0, але G-08 додатково прямо перевіряє поле spread_pct=0.0 для обміну в межах ліміту; такої перевірки поля у baseline немає. Заміна тіру сама собою не є обґрунтуванням новизни. final≈gross і gross≈amount×fx.mid_rate самопосилальні та не доводять правильного незалежного числового результату.

**Дія:** Залишаю; перекриття і самопосилальні перевірки зазначено як сліпі кути.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-08", "verdict": "accepted", "criterion": "Порушень не виявлено", "review_minutes": 2, "rewrite_minutes": 0, "time_policy": "Historical only; not current review or rewrite effort."}]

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

**Вердикт:** accepted

**Критерій:** Порушень не виявлено

**Причина:** Сума рівно на межі (500 EUR) без попереднього використання і сума, яка доходить до межі разом із уже використаним лімітом (900+100), — різні стани входу. Учасниця вважає їх окремими класами, тому «Новизну» не порушено. Очікування True та 0.0 конкретні, межа справжня. Прогалина рубрики: обидва assert усередині if; за хибної умови тест може пройти без перевірок. Зараз CUR_A=EUR, умова істинна. Обидва наведені сценарії зараз проходять ті самі гілки; відмінність стосується стану входу, а не твердження про різні фактичні гілки.

**Дія:** Залишаю без зміни generated-коду; if зазначено як прогалину рубрики.

**Походження рішення:** explicit_current

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-10", "verdict": "accepted", "criterion": "Порушень не виявлено", "review_minutes": 5, "rewrite_minutes": 0, "time_policy": "Historical only; not current review or rewrite effort."}]

### G-10 · `test_quote_zero_amount`

```python
def test_quote_zero_amount():
    q = fx.quote(0, CUR_A, CUR_B, TIER)
    assert q.allowance_applied is True
    assert q.gross_amount == 0
    assert q.final_amount == 0
```

**Вердикт:** accepted

**Критерій:** Порушень не виявлено

**Причина:** Нульова сума є окремим класом входу, якого немає у поточному baseline. Очікування allowance_applied=True, gross_amount=0 і final_amount=0 — конкретні літерали. Це технічне пояснення сформульовано за допомогою AI; учасниця прямо підтвердила accepted і рішення не переписувати.

**Дія:** Залишаю без змін, не переписую.

**Походження рішення:** explicit_current

**Час нової звірки:** не повідомлено.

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

**Вердикт:** accepted

**Критерій:** Порушень не виявлено

**Причина:** Правило повернення вхідних полів перевірено проти даних тесту: from_currency, to_currency, amount=10, tier і allowance_used_before_eur=1.5. Baseline не перевіряє ці віддзеркалені поля, тому вони додають новизну. Порівняння allowance_total_eur з ALLOWANCE і mid_rate з fx.mid_rate самопосилальні; вони не є незалежними очікуваннями, але не скасовують головні перевірки вхідних полів.

**Дія:** Залишаю; самопосилальні додаткові перевірки зазначено як сліпий кут.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-09", "verdict": "accepted", "criterion": "Порушень не виявлено", "review_minutes": 4, "rewrite_minutes": 0, "time_policy": "Historical only; not current review or rewrite effort."}]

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

**Вердикт:** rejected

**Критерій:** Оракул

**Причина:** Головне правило спреду тіру перевіряється production-константою FX_SPREAD_PCT[TIER], а суми обчислено з q.gross_amount та інших полів того самого результату. Помилку тарифу в таблиці тест не побачить. За порядком рубрики першим лишається «Оракул», навіть коли сценарій перекривається з M-02.

**Дія:** Відхиляю без нового переписування: незалежну перевірку tier1 понад ліміт уже містить M-02. Попереднє R-02 збережено в tests/rewritten як історично повторно використаний матеріал.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-11", "verdict": "rejected", "criterion": "Оракул", "review_minutes": 5, "rewrite_minutes": 6, "time_policy": "Historical only; not current review or rewrite effort."}]

### G-13 · `test_quote_used_allowance_pushes_over_limit`

```python
def test_quote_used_allowance_pushes_over_limit():
    amount = _amount_in(CUR_A, 10)
    q = fx.quote(amount, CUR_A, CUR_B, TIER, allowance_used_eur=ALLOWANCE)
    assert q.allowance_applied is False
    assert q.spread_pct == policy.FX_SPREAD_PCT[TIER]
```

**Вердикт:** accepted

**Критерій:** Порушень не виявлено; неоднозначність трактування новизни зазначено окремо

**Причина:** Повністю використаний ліміт і наступний позитивний обмін перевіряються головним незалежним літералом allowance_applied=False. Посилання на ALLOWANCE вибирає вхід; додаткова звірка spread_pct з policy є слабшим місцем. Збережено попередній accepted за вказівкою учасниці повторно використати її вже перевірені відповіді. Застереження щодо новизни: M-05 уже перевіряє вичерпаний ліміт, позитивний наступний обмін і те саме поле False на tier2; сама заміна тіру не доводить нового класу. Тому трактування новизни лишається спірним; AI не підмінив її попередній вердикт новим rejected.

**Дія:** Залишаю за попереднім рішенням учасниці; перекриття з M-05 зафіксовано прозоро, без нового переписування.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-15", "verdict": "accepted", "criterion": "Порушень не виявлено", "review_minutes": 2, "rewrite_minutes": 0, "time_policy": "Historical only; not current review or rewrite effort."}]

### G-14 · `test_quote_spread_override_applies_when_over_limit`

```python
def test_quote_spread_override_applies_when_over_limit():
    amount = _amount_in(CUR_A, ALLOWANCE + 100)
    q = fx.quote(amount, CUR_A, CUR_B, TIER, spread_pct_override=2.5)
    assert q.spread_pct == 2.5
    assert q.spread_amount == pytest.approx(q.gross_amount * 0.025)
```

**Вердикт:** accepted

**Критерій:** Порушень не виявлено

**Причина:** Головне правило override перевірене spread_pct=2.5: це вхідне значення тесту, а не production-константа. Baseline не передає override. Додатковий spread_amount обчислено від q.gross_amount, тому незалежно правильність суми він не доводить.

**Дія:** Залишаю; залежну додаткову числову перевірку зазначено як сліпий кут.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-12", "verdict": "accepted", "criterion": "Порушень не виявлено", "review_minutes": 3, "rewrite_minutes": 0, "time_policy": "Historical only; not current review or rewrite effort."}]

### G-15 · `test_quote_spread_override_ignored_within_limit`

```python
def test_quote_spread_override_ignored_within_limit():
    amount = _amount_in(CUR_A, ALLOWANCE / 2)
    q = fx.quote(amount, CUR_A, CUR_B, TIER, spread_pct_override=5.0)
    assert q.spread_pct == 0.0
    assert q.spread_amount == 0.0
```

**Вердикт:** accepted

**Критерій:** Порушень не виявлено

**Причина:** Нова комбінація — ненульовий override при сумі в межах ліміту. Незалежні очікування spread_pct=0.0 і spread_amount=0.0 перевіряють пріоритет безкоштовного ліміту над override.

**Дія:** Залишаю.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-14", "verdict": "accepted", "criterion": "Порушень не виявлено", "review_minutes": 4, "rewrite_minutes": 0, "time_policy": "Historical only; not current review or rewrite effort."}]

### G-16 · `test_quote_spread_override_zero_is_respected`

```python
def test_quote_spread_override_zero_is_respected():
    amount = _amount_in(CUR_A, ALLOWANCE + 100)
    q = fx.quote(amount, CUR_A, CUR_B, TIER, spread_pct_override=0.0)
    assert q.spread_pct == 0.0
    assert q.final_amount == pytest.approx(q.gross_amount)
```

**Вердикт:** accepted

**Критерій:** Порушень не виявлено

**Причина:** Нульовий override — окремий клас: spread_pct=0.0 ловить типову помилку override or tier_pct, коли нуль трактують як відсутнє значення. Незалежний нульовий літерал тут один; другий assertion final≈gross є додатковою властивістю, а не другим очікуванням 0.0.

**Дія:** Залишаю.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-13", "verdict": "accepted", "criterion": "Порушень не виявлено", "review_minutes": 5, "rewrite_minutes": 0, "time_policy": "Historical only; not current review or rewrite effort."}]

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

**Вердикт:** rejected

**Критерій:** Оракул

**Причина:** Відсоток override=1.0 тепер задано літералом, але головний очікуваний spread усе одно рахується з q.gross_amount і частки, обчисленої через policy.to_eur. Для поточного tier1 used=250, remaining=250, amount_eur=350. Очікування повторює числову логіку модуля замість незалежного готового числа. Додаткова нерівність partial.spread_amount<full.spread_amount є коректною властивістю, але не виправляє оракул головної числової перевірки. Старе пояснення про FX_SPREAD_PCT і половину не переноситься.

**Дія:** Відхиляю; повторно використовую R-05 як споріднену незалежну перевірку правила часткового спреду. Вона має інші параметри: used=450, amount=100 і default 1.5%; не називаю її точною копією поточного сценарію override=1.0.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-16", "verdict": "rejected", "criterion": "Оракул", "review_minutes": 4, "rewrite_minutes": 5, "time_policy": "Historical only; not current review or rewrite effort."}, {"id": "G-19", "verdict": "rejected", "criterion": "Новизна", "review_minutes": 2, "rewrite_minutes": 0, "time_policy": "Historical only; not current review or rewrite effort."}]

### G-18 · `test_partial_allowance_fully_exhausted_equals_full_spread`

```python
def test_partial_allowance_fully_exhausted_equals_full_spread():
    amount = _amount_in(CUR_A, 100)
    kwargs = dict(allowance_used_eur=ALLOWANCE + 50, spread_pct_override=1.0)
    partial = fx.quote(amount, CUR_A, CUR_B, TIER, partial_allowance=True, **kwargs)
    full = fx.quote(amount, CUR_A, CUR_B, TIER, **kwargs)
    assert partial.spread_amount == pytest.approx(full.spread_amount)
```

**Вердикт:** accepted

**Критерій:** Порушень не виявлено (властивість, числовий оракул не застосовується)

**Причина:** При allowance_used_eur=ALLOWANCE+50 залишок ліміту від’ємний до обмеження нулем. Властивість partial.spread_amount≈full.spread_amount перевіряє, що після вичерпання ліміту частковий режим не завищує списання через від’ємний залишок. Це сильніше за вхід рівно на ліміті. Сліпий кут: обидва режими можуть мати спільну помилку.

**Дія:** Залишаю; спільний дефект двох режимів зазначено як сліпий кут.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-17", "verdict": "accepted", "criterion": "Порушень не виявлено (властивість, оракул не застосовується)", "review_minutes": 2, "rewrite_minutes": 0, "time_policy": "Historical only; not current review or rewrite effort."}]

### G-19 · `test_partial_allowance_flag_irrelevant_within_limit`

```python
def test_partial_allowance_flag_irrelevant_within_limit():
    amount = _amount_in(CUR_A, ALLOWANCE / 4)
    q = fx.quote(amount, CUR_A, CUR_B, TIER, partial_allowance=True)
    assert q.allowance_applied is True
    assert q.spread_amount == 0.0
```

**Вердикт:** accepted

**Критерій:** Порушень не виявлено

**Причина:** Новий щодо baseline і звичайного режиму прапорець partial_allowance=True за достатнього ліміту. Незалежні True та 0.0 перевіряють, що часткова гілка не списує спред усередині ліміту.

**Дія:** Залишаю.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-18", "verdict": "accepted", "criterion": "Порушень не виявлено", "review_minutes": 3, "rewrite_minutes": 0, "time_policy": "Historical only; not current review or rewrite effort."}]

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

**Вердикт:** accepted

**Критерій:** Порушень не виявлено

**Причина:** Тест поєднує два попередні записи: літерали 1.123456789→1.123457 і 0.1234567891→0.123457 відрізняють округлення від відкидання; рядок і bool зберігаються. Аргументи FxQuote тепер іменовані, тому старе зауваження про 12 позиційних аргументів прибрано. Сліпий кут: набір ключів звіряється з __dataclass_fields__, і спільне видалення поля така самопосилальна перевірка може не виявити.

**Дія:** Залишаю; об’єднаний запис покриває округлення й типи, самопосилальні ключі зазначено як сліпий кут.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-21", "verdict": "accepted", "criterion": "Порушень не виявлено", "review_minutes": 4, "rewrite_minutes": 0, "time_policy": "Historical only; not current review or rewrite effort."}, {"id": "G-22", "verdict": "accepted", "criterion": "Порушень не виявлено", "review_minutes": 4, "rewrite_minutes": 0, "time_policy": "Historical only; not current review or rewrite effort."}]

### G-21 · `test_transfer_fee_unknown_type`

```python
def test_transfer_fee_unknown_type():
    with pytest.raises(ValueError, match="Unknown transfer type"):
        fx.transfer_fee(100, "no-such-type")
```

**Вердикт:** accepted

**Критерій:** Порушень не виявлено

**Причина:** Конкретний ValueError з повідомленням Unknown transfer type для невідомого типу переказу. У поточному baseline transfer_fee не перевіряється; це новий негативний клас.

**Дія:** Залишаю.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-25", "verdict": "accepted", "criterion": "Порушень не виявлено", "review_minutes": 3, "rewrite_minutes": 0, "time_policy": "Historical only; not current review or rewrite effort."}]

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

**Вердикт:** rejected

**Критерій:** Оракул

**Причина:** flat, pct та очікуваний total беруться з production-таблиці TRANSFER_FEES і повторюють формулу модуля. Тарифну помилку в самій таблиці тест не виявить. Параметризація дає чотири випадки, але один запис журналу.

**Дія:** Відхиляю; повторно використовую R-03 із незалежними літералами для чотирьох типів переказу.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-23", "verdict": "rejected", "criterion": "Оракул", "review_minutes": 4, "rewrite_minutes": 8, "time_policy": "Historical only; not current review or rewrite effort."}]

### G-23 · `test_transfer_fee_zero_amount_is_flat_only`

```python
def test_transfer_fee_zero_amount_is_flat_only():
    ttype = next(iter(policy.TRANSFER_FEES))
    flat, _ = policy.TRANSFER_FEES[ttype]
    assert fx.transfer_fee(0, ttype)["total_fee_eur"] == round(flat, 2)
```

**Вердикт:** rejected

**Критерій:** Оракул

**Причина:** Очікуване round(flat,2) узято з production-таблиці. next(iter(...)) на поточних даних дає internal, де fixed і percent дорівнюють 0; такий вхід не відрізняє лише фіксовану частину від відсутньої комісії.

**Дія:** Відхиляю; повторно використовую R-04: нульова сума swift дає незалежний літерал 15.00, де тариф має обидві частини.

**Походження рішення:** historical_reused

**Час нової звірки:** не повідомлено.

**Історичне джерело:** [{"id": "G-24", "verdict": "rejected", "criterion": "Оракул", "review_minutes": 4, "rewrite_minutes": 3, "time_policy": "Historical only; not current review or rewrite effort."}]
