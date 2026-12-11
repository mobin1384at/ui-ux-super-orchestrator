# Locale and device behavior

## Persian-first example

Use `lang="fa" dir="rtl"` on a Persian document. Keep source order meaningful. Prefer logical CSS edges and alignment. Wrap an untrusted mixed-direction value in `bdi dir="auto"`. Set known technical strings, IDs and code entry to LTR. Mirror back and forward navigation with care. A check, clock or logo keeps its conventional orientation. Test real Persian glyphs with fonts offline. Begin around 16px with generous leading near 1.8. Check vowel marks, wrapping and line length. Avoid negative tracking on connected scripts.

| Intent | Persian UI example | Boundary |
| --- | --- | --- |
| Enter | ورود به جلسه | Show the selected session and the actual code source. |
| Expired | این کد منقضی شده. کد تازه را از روی تابلو وارد کنید. | Only if a board actually supplies a fresh code. |
| Self-assess | بلدم · دوباره مرور کنم | Keep the check and repeat symbol attached to their labels. |
| Failed save | پاسخ ارسال نشد. دوباره تلاش کنید. | Avoid asserting persistence without proof. |
| Completion | آزمون ثبت شد | Show a receipt if issued. Distinguish later result release. |

Preserve currency, thousands separators, precision, calendars and timezone policy. A toman value must never silently become a rial value. Keep identifiers as strings. Normalize search keys on both sides while retaining original display values. Test `پزشکي` against `پزشکی`. Handle IME composition and repeated typing without losing focus. Do not rewrite names or credentials globally.

For a six-digit entry contract use one labeled text input with numeric input mode, and appropriate autofill semantics where permitted. Preserve leading zeros. If punctuation is accepted, validate the normalized length after paste. Avoid premature truncation by maxlength or parseInt. Restrict normalization to the field's actual contract. A possible parser for this example is

```js
function parseEntry(raw) {
  const normalized = raw.replace(/[۰-۹٠-٩]/gu, d => String(d.charCodeAt(0) & 15))
    .replace(/[ \u200f-]/gu, "");
  return /^[0-9]{6}$/u.test(normalized) ? normalized : null;
}
```

Test blank, 5/7 digits, alphabetic intrusion, expired and wrong values, leading zero, Latin, Persian, Arabic-Indic, mixed input, space, hyphen and directional marks. Use real paste and keyboard tests separately. The server decides validity. Never expose a real access code in private UI hints, logs or fixtures.

## Phones, WebViews and other locales

- Inspect the smallest supported height as well as width. Keep essential context beside the action after opening a keyboard. Test scroll reachability, safe area, sticky overlap, rotation and zoom. Use dynamic viewport units with a fallback. Do not lock user zoom. Reflow labels before shrinking taps.
- In embedded apps, verify the actual host Back, theme, close and safe-area APIs from the installed SDK. Provide web fallbacks. Avoid two competing primary bars. Never trust user identity or payment success from presentation state.
- Exercise English and another long translation when supported. Test CJK wrapping, bidirectional punctuation, currency, decimal, date and plural conventions where applicable. Preserve source line breaks only when meaningful.
- In dashboards and productivity tools preserve density for frequent tasks. Keep meaningful comparisons aligned, allow labeled table scrolling where necessary and expose exceptions with direct actions. On phones return from detail to the same item.
