# BUG-005: Login takes ~5.3 seconds for performance_glitch_user

| Field | Value |
|---|---|
| **Bug ID** | BUG-005 |
| **Title** | Login is ~5 seconds slower for `performance_glitch_user` (5.29 s vs 0.49 s baseline) |
| **Reported by** | MD Saud Zubair Kagadi |
| **Date** | 14 December 2026 |
| **Environment** | Windows 11, Chromium, https://www.saucedemo.com |
| **Severity** | Medium |
| **Priority** | P2 |
| **Related test case** | TC-L11 |
| **Status** | Open |

## Preconditions
Swag Labs login page (`https://www.saucedemo.com`) is open.

## Steps to reproduce
1. Enter username `performance_glitch_user` and password `secret_sauce`.
2. Click **Login** and measure the time until `/inventory.html` finishes loading.
3. Compare against logging in as `standard_user` on the same machine and network.

## Expected result
Login completes in under ~1–2 seconds, comparable to `standard_user` (`0.49 s` / `494 ms`).

## Actual result
Clicking **Login** freezes/waits for `5.29 s` (`5285 ms`) before `/inventory.html` loads — `+4.79 s` slower than `standard_user`, with no loading spinner or feedback shown to the user.

## Screenshot
![Login delay observed for performance_glitch_user](../screenshots/bug-performance-glitch-login.png)

## Notes
- Login does eventually succeed, so severity is Medium rather than High/Critical, but a 5-second unresponsive button makes users think the click did not register and click Login repeatedly.
