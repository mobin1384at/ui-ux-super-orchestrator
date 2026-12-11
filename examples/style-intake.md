# Try the style gate

Use these text prompts with the installed skill. The commands below exercise the same routing rules with normalized values, without running a model. The scope and domain come from the actual task.

| Request | Expected behavior |
| --- | --- |
| «برای کتابخانهٔ محله وب‌اپی بساز که موعد کتاب و درخواست تمدید رو روی گوشی نشان بده.» No governing style or reference. | Ask the four short preference questions in Persian and offer an optional reference and delegated choice. Plan the loan and renewal states while waiting. |
| «صف چاپ را برای مسئول کارگاه بازطراحی کن تا دیرکرد سریع پیدا شود. خودت سبک مناسب را انتخاب کن.» | Select the operational console family. Compare a time-ordered queue with a lane view for different staff. Keep existing completion and undo. |
| «فقط مشکل جای دکمهٔ ورود در موبایل را اصلاح کن. ظاهر فعلی را حفظ کن.» | Skip intake. Keep the current visual language. Measure focus, error and tappable first view at the actual narrow height. |
| «با توکن‌های Material موجود، صفحهٔ مرور را بساز.» | Skip intake. Read the versioned project tokens first and compare two content structures within their constraints. |

From the extracted project root, run

```sh
python3 skills/ui-ux-super-orchestrator/scripts/styles.py --scope build --domain persian-mobile
python3 skills/ui-ux-super-orchestrator/scripts/styles.py --scope replace --domain operations --pick
python3 skills/ui-ux-super-orchestrator/scripts/styles.py --scope polish
python3 skills/ui-ux-super-orchestrator/scripts/styles.py --scope build --domain adaptive-learning --identity locked
python3 skills/ui-ux-super-orchestrator/scripts/styles.py --scope build --domain persian-mobile --feel calm --density balanced --palette paper --surface flat
```

These return `ask`, `selected`, `preserve`, `preserve` and `selected` respectively. The selected families are `operational-console` and `persian-mobile`. The model handles the human language, applies the relevant [style guidance](../skills/ui-ux-super-orchestrator/references/styles.md), compares two structures and verifies results on the actual artifact.

## Bind evidence to a style brief

Copy the shape of [dispatch-style.json](dispatch-style.json) and fill it for the chosen design. To start a record for the sample, run

```sh
python3 skills/ui-ux-super-orchestrator/scripts/review.py init --style-brief examples/dispatch-style.json > dispatch-review.json
```

Observe the interface, populate the 64 applicable or excluded checks and substantiate character alignment. Then run

```sh
python3 skills/ui-ux-super-orchestrator/scripts/review.py check dispatch-review.json --style-brief examples/dispatch-style.json
```

The generated record begins unverified. A changed family, changed brief, skipped guardrail or missing observation prevents the record from passing. Use the trusted fixture and its [journey contract](dispatch.json) to observe switching jobs, confirming and undoing readiness.
