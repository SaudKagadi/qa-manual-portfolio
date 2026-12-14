# Test Plan: Swag Labs (saucedemo.com) and Restful Booker API

| | |
|---|---|
| **Author** | MD Saud Zubair Kagadi |
| **Version** | 1.0 |
| **Date** | 14 December 2026 |
| **Apps under test** | Swag Labs web app: https://www.saucedemo.com <br> Restful Booker API: https://restful-booker.herokuapp.com |

## 1. Purpose

Both apps are public practice apps made for testers. I use them to practise the full manual testing cycle: plan, write test cases, run them, and report bugs. The API part is checked with Postman and with a small Python script.

## 2. Scope

### In scope

**Swag Labs (web)**
- Login: valid login, locked-out user, wrong or empty input, case sensitivity, leading space boundary, password masking, login response time
- Basic session security: opening `/inventory.html` directly while logged out, pressing browser Back after logout
- Products page: adding and removing items, cart badge count, product images, product sorting dropdown
- Cart and checkout: required-field validation on Checkout Step One, order totals math on Step Two, order completion (`standard_user`, `problem_user`, `error_user`)

**Restful Booker (API)**
- Health check, token creation, and the booking CRUD endpoints (create, read, update, partial update, delete)
- Negative cases: no token, wrong password, booking id that does not exist, missing fields

### Out of scope
- The "About" / social links and Reset App State menu action
- Full load/stress testing (only single-user login delay for `performance_glitch_user` was timed)
- Accessibility audit, mobile apps, and cross-browser testing beyond the one browser listed below
- Real payment: Swag Labs has no payment step
- Deep security testing (SQL injection, XSS, penetration testing)

## 3. Objectives

- Check that a user can log in, add items, and place an order without errors.
- Check that wrong or missing input is rejected with a clear message.
- Check that inner pages cannot be reached without logging in.
- Check that each API endpoint returns the right status code and data.
- Find and report defects with clear steps so a developer can reproduce them.

## 4. Test approach

All web testing is manual, done by following written test cases. The API is tested with a Postman collection (with `pm.test` checks), and the same calls are repeated with Python `requests` so the results can be saved to a file.

| Type | What it means here | Example |
|---|---|---|
| Functional (positive) | The normal "happy path" works | Valid login, full checkout |
| Negative | Wrong input is handled properly | Wrong password, empty postal code |
| Boundary | Values at or past the edge | Leading space in username, empty fields |
| UI | What the user sees is correct | Password masked, correct product images, badge count |
| Basic security | Pages are protected by login | Direct URL to `/inventory.html`, Back after logout, PUT without token |
| API | Status codes and response body | `GET /booking/:id` returns 200 and the right data |

**Test design techniques used:** equivalence partitioning (valid user / invalid user / locked user), boundary value analysis (empty and very long input), and error guessing (empty cart, symbols in postal code).

## 5. Test environment

| Item | Value |
|---|---|
| OS | Windows 11 |
| Browser | Chromium |
| Test users | `standard_user`, `locked_out_user`, `problem_user`, `error_user`, `performance_glitch_user` (password `secret_sauce`, listed on the login page) |
| API tools | Postman (collection v2.1), Python 3.13 with `requests` |
| Test date | 14 December 2026 |

## 6. Entry criteria
- Both apps are reachable over the internet.
- Test users and password are available.
- Test cases are written and reviewed.

## 7. Exit criteria
- Every planned test case has been run and marked Pass or Fail.
- Every failed case has a bug report with steps and a screenshot (or the API response).
- No test case is left blocked without a written reason.

## 8. Risks

| Risk | Impact | What I do about it |
|---|---|---|
| Practice sites can change or go down without notice | Results may not match later | Record the test date and keep screenshots / saved API output |
| Restful Booker data is shared and reset regularly | Booking ids can vanish | Each run creates its own booking and uses that id |
| Some bugs are planted on purpose for specific users | Same step passes for one user and fails for another | Always write the user name in the test data |
| Only one browser and one OS tested | Browser-specific bugs could be missed | Listed in "Out of scope" |

## 9. Deliverables
- This test plan
- Test cases: [login](../test-cases/login-test-cases.md), [checkout](../test-cases/checkout-test-cases.md) (also as `.csv`)
- Bug reports in [`bug-reports/`](../bug-reports/)
- Postman collection and API run results in [`postman/`](../postman/)
- Screenshots in [`screenshots/`](../screenshots/)

## 10. Defect severity and priority

**Severity** = how badly the bug hurts the product.

| Severity | Meaning | Example |
|---|---|---|
| Critical | App crashes, data loss, or the main flow is fully blocked with no workaround | Nobody can log in |
| High | A main feature is broken or gives wrong results | Order total is calculated wrong |
| Medium | A feature works but not correctly; a workaround exists | Wrong error message, validation missing |
| Low | Cosmetic or minor issue | Typo, misaligned button, wrong status code with correct body |

**Priority** = how soon it should be fixed.

| Priority | Meaning |
|---|---|
| P1 (High) | Fix before the next release |
| P2 (Medium) | Fix in the normal course of work |
| P3 (Low) | Fix when time allows |

Severity and priority are not always the same. A spelling mistake in the company name on the login page is low severity but high priority, because every user sees it.
