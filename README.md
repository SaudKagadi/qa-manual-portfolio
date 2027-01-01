# QA Manual Testing Portfolio

Manual testing and API testing practice work by MD Saud Zubair Kagadi (B.Sc. IT, Mumbai).

I put this repo together so anyone reviewing my QA internship applications can see how I plan tests, write test cases, report bugs, and check APIs, rather than just reading bullet points on a resume.

## Apps tested

1. **Swag Labs** (`https://www.saucedemo.com`) — public demo shopping site used for manual web testing (login, product list, cart, checkout).
2. **Restful Booker** (`https://restful-booker.herokuapp.com`) — public hotel booking API used for Postman and Python `requests` checks.
3. **Station** ([source](https://github.com/SaudKagadi/1-first-year-project/tree/main/station)) — my own weather app. 31 cases run with a Playwright script on a local build with fixed API replies. 6 failed and are logged as BUG-006 to BUG-011.

Every result and every bug in this repo comes from actually running the tests on these apps. Nothing is copied from a template with made-up pass/fail statuses.

## Repository layout

```text
qa-manual-portfolio/
├── test-plan/
│   └── test-plan.md                # Scope, approach, environment, entry/exit criteria, severity/priority
├── test-cases/
│   ├── login-test-cases.md         # 11 login & session security cases (10 Pass, 1 Fail; also .csv)
│   ├── login-test-cases.csv
│   ├── checkout-test-cases.md      # 11 cart, inventory & checkout cases (6 Pass, 5 Fail; also .csv)
│   ├── checkout-test-cases.csv
│   ├── weather-app-test-cases.md   # 31 weather app cases (25 Pass, 6 Fail; also .csv)
│   └── weather-app-test-cases.csv
├── bug-reports/
│   ├── _TEMPLATE.md                # Standard bug report template
│   ├── BUG-001..BUG-005            # 5 real Swag Labs web defects (linked to screenshots)
│   ├── BUG-006..BUG-011            # 6 real defects in my own weather app
│   └── API-001..API-003            # 3 real Restful Booker API defects
├── postman/
│   ├── restful-booker.postman_collection.json  # Postman v2.1 collection (13 requests with pm.test)
│   ├── run_checks.py               # Runs the same API checks using Python requests
│   └── api-run-results.md          # Saved output from live run (23/26 checks passed)
├── screenshots/                    # 12 real Chromium screenshots linked from test cases and bug reports
└── LICENSE                         # MIT
```

## Tools used

- **Manual testing:** Chrome DevTools, written test plans and test cases (Markdown and CSV)
- **API testing:** Postman (v2.1 collection with collection variables and `pm.test` assertions)
- **Browser automation:** Playwright on Chromium (weather app)
- **Scripting:** Python 3 with `requests` (`postman/run_checks.py`) to run the same API checks from the terminal and save the results

To re-run the API checks locally:

```bash
pip install requests
python postman/run_checks.py
```

## How I'd test a login page

When asked this in an interview, I break it down into groups so I do not miss obvious cases:

1. **Positive (happy path):** valid username and password log in and land on the right page.
2. **Negative:** wrong password, unknown username, both fields blank, one field blank, locked or disabled account. Check that the error message is clear and does not expose unnecessary details (like confirming whether an email exists on a real site).
3. **Boundaries and input handling:** case sensitivity in username/password, leading or trailing spaces, very long strings (e.g. 300+ characters) to see if the page breaks or crashes.
4. **UI and usability:** password characters are masked, Tab and Enter keys work, error messages clear or update on retry, layout does not break on mobile.
5. **Basic session security:** opening a logged-in URL directly without logging in redirects to login; pressing the browser Back button after logging out does not show the protected page again.

You can see these exact checks written out in [`test-cases/login-test-cases.md`](test-cases/login-test-cases.md).
