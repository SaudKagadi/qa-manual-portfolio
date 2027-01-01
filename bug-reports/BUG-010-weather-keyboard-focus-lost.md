# BUG-010: Keyboard focus is lost after Remove, Back to now and Open radar

| Field | Value |
|---|---|
| **Bug ID** | BUG-010 |
| **Title** | Keyboard focus is lost after Remove, Back to now and Open radar |
| **Reported by** | MD Saud Zubair Kagadi |
| **Date** | 1 January 2027 |
| **Environment** | Linux, Chromium 159, Station production build on localhost, API replies mocked |
| **Severity** | Low |
| **Priority** | P3 |
| **Related test case** | [TC-W23](../test-cases/weather-app-test-cases.md) |
| **Status** | Open |

## Preconditions
Mumbai is open and saved. Only the keyboard is used.

## Steps to reproduce
1. Open **Saved places**, Tab to **Remove** and press **Enter**.
2. In the Console, check `document.activeElement`.
3. Repeat with **Back to now** (after moving the 48-hour strip) and with **Open radar**.

## Expected result
Focus moves to a sensible element nearby, such as the list, the strip or the map.

## Actual result
The button disappears and `document.activeElement` is `<body>` all three times.

## Notes
- No screenshot, because nothing changes visually except the missing focus outline.
- In Chromium the next Tab press still goes to a nearby element, so keyboard users can carry on. That is why it is Low. A screen reader may lose its position, but I have not tested one.
